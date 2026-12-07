"""Métricas, intervalos de confianza, pruebas de significancia y tabla de costos."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score

from .config import SEMILLA


def metricas(y, pred, prob=None) -> dict:
    y, pred = np.asarray(y), np.asarray(pred)
    validas = pred >= 0  # -1 = el LLM no dio una respuesta interpretable
    res = {
        "n": int(len(y)),
        "sin_respuesta": int((~validas).sum()),
        "accuracy": accuracy_score(y[validas], pred[validas]),
        "f1_macro": f1_score(y[validas], pred[validas], average="macro"),
        "precision_falsa": precision_score(y[validas], pred[validas], zero_division=0),
        "recall_falsa": recall_score(y[validas], pred[validas], zero_division=0),
    }
    if prob is not None and len(np.unique(y)) == 2:
        res["auc"] = roc_auc_score(y, prob)
    return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in res.items()}


def intervalo_bootstrap(y, pred, metrica=lambda a, b: f1_score(a, b, average="macro"),
                        n: int = 2000, alfa: float = 0.05, semilla: int = SEMILLA) -> tuple[float, float]:
    """IC del 95 % por bootstrap: con ~500 noticias, 2 puntos de diferencia pueden ser ruido."""
    rng = np.random.default_rng(semilla)
    y, pred = np.asarray(y), np.asarray(pred)
    valores = []
    for _ in range(n):
        idx = rng.integers(0, len(y), len(y))
        valores.append(metrica(y[idx], pred[idx]))
    return float(np.quantile(valores, alfa / 2)), float(np.quantile(valores, 1 - alfa / 2))


def mcnemar(y, pred_a, pred_b) -> dict:
    """¿Los dos modelos se equivocan en noticias distintas de forma significativa? (prueba exacta)"""
    y, a, b = map(np.asarray, (y, pred_a, pred_b))
    a_bien, b_bien = a == y, b == y
    solo_a = int(np.sum(a_bien & ~b_bien))
    solo_b = int(np.sum(~a_bien & b_bien))
    total = solo_a + solo_b
    p = binomtest(solo_a, total, 0.5).pvalue if total else 1.0
    return {"solo_a_acierta": solo_a, "solo_b_acierta": solo_b, "p_valor": round(float(p), 4)}


def tabla_comparativa(y, resultados: dict[str, pd.DataFrame], costo_1000: dict[str, float] | None = None) -> pd.DataFrame:
    """Una fila por modelo: calidad, IC, velocidad y costo por cada 1.000 noticias (USD)."""
    filas = []
    for nombre, df in resultados.items():
        m = metricas(y, df["prediccion"], df.get("prob_falsa"))
        bajo, alto = intervalo_bootstrap(y, df["prediccion"].clip(lower=0))
        m.update({
            "modelo": nombre,
            "f1_ic95": f"[{bajo:.3f}, {alto:.3f}]",
            "ms_por_noticia": round(float(df["ms_por_noticia"].mean()), 1),
            "usd_por_1000": (costo_1000 or {}).get(nombre),
        })
        filas.append(m)
    cols = ["modelo", "f1_macro", "f1_ic95", "accuracy", "auc", "precision_falsa",
            "recall_falsa", "sin_respuesta", "ms_por_noticia", "usd_por_1000"]
    return pd.DataFrame(filas).reindex(columns=cols).sort_values("f1_macro", ascending=False)


def costo_llm_por_1000(df_llm: pd.DataFrame, usd_millon_entrada: float, usd_millon_salida: float) -> float:
    """Costo estimado con los tokens reales usados y el precio público del proveedor."""
    ent = df_llm["tokens_entrada"].fillna(0).mean()
    sal = df_llm["tokens_salida"].fillna(0).mean()
    return round(1000 * (ent * usd_millon_entrada + sal * usd_millon_salida) / 1e6, 4)


def por_grupo(df: pd.DataFrame, columna: str, col_pred: str = "prediccion") -> pd.DataFrame:
    """F1 por tema o fuente: ¿dónde falla cada modelo?"""
    filas = []
    for g, d in df.groupby(columna):
        if d["etiqueta"].nunique() < 2 or len(d) < 10:
            continue
        filas.append({columna: g, "n": len(d),
                      "f1_macro": round(f1_score(d["etiqueta"], d[col_pred].clip(lower=0), average="macro"), 3)})
    return pd.DataFrame(filas).sort_values("n", ascending=False)
