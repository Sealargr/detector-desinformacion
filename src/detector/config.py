"""Rutas, semillas y nombres usados en todo el proyecto."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DATOS_CRUDOS = RAIZ / "data" / "raw"
DATOS_PROCESADOS = RAIZ / "data" / "processed"
RESULTADOS = RAIZ / "results"
PREDICCIONES = RESULTADOS / "predicciones"
FIGURAS = RESULTADOS / "figuras"
MODELOS = RAIZ / "models"

SEMILLA = 42

# Repositorio original del corpus (FakeDeS, IberLEF 2021). Licencia CC BY 4.0.
REPO_CORPUS = "https://github.com/jpposadas/FakeNewsCorpusSpanish/raw/{rama}/{archivo}"
ARCHIVOS = {
    "train": "train.xlsx",            # noticias mexicanas de 2018
    "validacion": "development.xlsx",  # mismo origen que train
    "test": "test.xlsx",               # 2021: COVID-19 y otros países (cambio de dominio)
}

# Etiqueta: 1 = falsa, 0 = verdadera
ETIQUETAS = {0: "verdadera", 1: "falsa"}

# Modelos en español para ajustar (fine-tuning). Prueba primero el base.
MODELOS_HF = {
    "beto": "dccuchile/bert-base-spanish-wwm-cased",
    "roberta_bne": "PlanTL-GOB-ES/roberta-base-bne",
}
