"""Ajuste fino (fine-tuning) de un transformer en español. Pensado para Google Colab con GPU T4.

Uso:
    python -m detector.finetune --modelo beto --epocas 4 --semillas 42 7 123

Guarda en results/predicciones/ las predicciones sobre test de cada semilla, y el
mejor modelo en models/<nombre>/ (listo para subir a Hugging Face Hub).
"""
from __future__ import annotations

import argparse
import time

import numpy as np
import pandas as pd

from .config import MODELOS, MODELOS_HF, PREDICCIONES
from .datos import cargar_todo
from .evaluacion import metricas


def _dataset(df: pd.DataFrame, tokenizador, max_len: int):
    from datasets import Dataset

    ds = Dataset.from_pandas(df[["texto", "etiqueta"]].rename(columns={"etiqueta": "labels"}))
    return ds.map(lambda b: tokenizador(b["texto"], truncation=True, max_length=max_len),
                  batched=True, remove_columns=["texto"])


def entrenar(nombre: str = "beto", epocas: int = 4, lr: float = 2e-5, lote: int = 16,
             max_len: int = 512, semilla: int = 42, guardar: bool = True) -> pd.DataFrame:
    import torch
    from sklearn.metrics import f1_score
    from transformers import (AutoModelForSequenceClassification, AutoTokenizer,
                              DataCollatorWithPadding, Trainer, TrainingArguments, set_seed)

    set_seed(semilla)
    id_hf = MODELOS_HF.get(nombre, nombre)
    datos = cargar_todo()
    tok = AutoTokenizer.from_pretrained(id_hf)
    ds = {p: _dataset(df, tok, max_len) for p, df in datos.items()}

    modelo = AutoModelForSequenceClassification.from_pretrained(
        id_hf, num_labels=2, id2label={0: "verdadera", 1: "falsa"}, label2id={"verdadera": 0, "falsa": 1},
    )

    def calcular(eval_pred):
        logits, etiquetas = eval_pred
        return {"f1_macro": f1_score(etiquetas, logits.argmax(-1), average="macro")}

    salida = MODELOS / f"{nombre}_s{semilla}"
    args = TrainingArguments(
        output_dir=str(salida / "checkpoints"),
        num_train_epochs=epocas,
        learning_rate=lr,
        per_device_train_batch_size=lote,
        per_device_eval_batch_size=32,
        gradient_accumulation_steps=max(1, 16 // lote),
        weight_decay=0.01,
        warmup_ratio=0.1,
        eval_strategy="epoch",
        save_strategy="epoch",
        save_total_limit=1,
        load_best_model_at_end=True,
        metric_for_best_model="f1_macro",
        fp16=torch.cuda.is_available(),
        logging_steps=10,
        report_to="none",
        seed=semilla,
    )
    trainer = Trainer(
        model=modelo, args=args, train_dataset=ds["train"], eval_dataset=ds["validacion"],
        processing_class=tok, data_collator=DataCollatorWithPadding(tok), compute_metrics=calcular,
    )
    trainer.train()

    inicio = time.perf_counter()
    logits = trainer.predict(ds["test"]).predictions
    ms = 1000 * (time.perf_counter() - inicio) / len(ds["test"])
    prob = torch.softmax(torch.tensor(logits), dim=-1)[:, 1].numpy()

    pred = pd.DataFrame({"prob_falsa": prob, "prediccion": (prob >= 0.5).astype(int), "ms_por_noticia": ms})
    PREDICCIONES.mkdir(parents=True, exist_ok=True)
    pred.to_csv(PREDICCIONES / f"{nombre}_s{semilla}.csv", index=False)
    print(nombre, semilla, metricas(datos["test"]["etiqueta"], pred["prediccion"], pred["prob_falsa"]))

    if guardar:
        trainer.save_model(str(salida))
        tok.save_pretrained(str(salida))
    return pred


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--modelo", default="beto", help="beto, roberta_bne o un id de Hugging Face")
    p.add_argument("--epocas", type=int, default=4)
    p.add_argument("--lr", type=float, default=2e-5)
    p.add_argument("--lote", type=int, default=16)
    p.add_argument("--max_len", type=int, default=512)
    p.add_argument("--semillas", type=int, nargs="+", default=[42])
    a = p.parse_args()

    f1s = []
    datos_test = cargar_todo()["test"]
    for s in a.semillas:
        pred = entrenar(a.modelo, a.epocas, a.lr, a.lote, a.max_len, s)
        f1s.append(metricas(datos_test["etiqueta"], pred["prediccion"])["f1_macro"])
    print(f"\nF1 macro en test con {len(f1s)} semillas: media {np.mean(f1s):.3f} ± {np.std(f1s):.3f}")


if __name__ == "__main__":
    main()
