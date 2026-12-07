"""Línea base clásica: TF-IDF (palabras + caracteres) + regresión logística.

Es rápida, barata y explicable. Si el transformer no le gana por buen margen,
esa también es una conclusión valiosa para el informe.
"""
from __future__ import annotations

import time

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import FeatureUnion, Pipeline

from .config import SEMILLA


def construir() -> Pipeline:
    return Pipeline([
        ("tfidf", FeatureUnion([
            ("palabras", TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=50_000,
                                         sublinear_tf=True, strip_accents=None, lowercase=True)),
            ("caracteres", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=3,
                                           max_features=80_000, sublinear_tf=True)),
        ])),
        ("modelo", LogisticRegression(max_iter=3000, class_weight="balanced", random_state=SEMILLA)),
    ])


def entrenar(textos: pd.Series, y: pd.Series, buscar: bool = True) -> Pipeline:
    """Entrena con búsqueda de C por validación cruzada (5 pliegues)."""
    pipe = construir()
    if not buscar:
        return pipe.fit(textos, y)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
    busqueda = GridSearchCV(pipe, {"modelo__C": [0.3, 1, 3, 10]}, scoring="f1_macro", cv=cv, n_jobs=-1)
    busqueda.fit(textos, y)
    print(f"Mejor C = {busqueda.best_params_['modelo__C']} | F1 CV = {busqueda.best_score_:.3f}")
    return busqueda.best_estimator_


def predecir(pipe: Pipeline, textos: pd.Series) -> pd.DataFrame:
    inicio = time.perf_counter()
    prob = pipe.predict_proba(textos)[:, 1]
    seg = time.perf_counter() - inicio
    return pd.DataFrame({
        "prob_falsa": prob,
        "prediccion": (prob >= 0.5).astype(int),
        "ms_por_noticia": 1000 * seg / max(len(textos), 1),
    })


def palabras_clave(pipe: Pipeline, n: int = 20) -> pd.DataFrame:
    """Términos con más peso hacia 'falsa' y hacia 'verdadera' (para el análisis de errores)."""
    union = pipe.named_steps["tfidf"]
    nombres = np.concatenate([t.get_feature_names_out() for _, t in union.transformer_list])
    coef = pipe.named_steps["modelo"].coef_[0]
    orden = np.argsort(coef)
    return pd.DataFrame({
        "hacia_verdadera": nombres[orden[:n]],
        "hacia_falsa": nombres[orden[::-1][:n]],
    })
