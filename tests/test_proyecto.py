"""Pruebas rápidas que no necesitan GPU, internet ni el dataset real."""
import numpy as np
import pandas as pd
import pytest

from detector import base_clasica, evaluacion, llm
from detector.datos import limpiar_texto, normalizar


@pytest.fixture
def crudo():
    """Imita el formato del corpus original (columnas en inglés y mayúsculas)."""
    filas = []
    rng = np.random.default_rng(0)
    for i in range(80):
        falsa = i % 2 == 0
        texto = ("increíble escándalo que los medios ocultan comparte ya " if falsa
                 else "según el informe oficial publicado este martes por el ministerio ") * 3
        filas.append({"Id": i, "Category": "Fake" if falsa else "True", "Topic": "Politics",
                      "Source": "fuente", "Headline": f"Titular {i}",
                      "Text": texto + f" palabra{rng.integers(1000)} http://x.co/{i}", "Link": ""})
    return pd.DataFrame(filas)


def test_normalizar_etiquetas_y_texto(crudo):
    df = normalizar(crudo)
    assert set(df["etiqueta"]) == {0, 1}
    assert df.loc[0, "etiqueta"] == 1  # Fake -> 1
    assert "http" not in " ".join(df["texto"])
    assert df["texto"].str.startswith("Titular").all()


def test_normalizar_rechaza_etiqueta_rara(crudo):
    crudo.loc[0, "Category"] = "quizás"
    with pytest.raises(ValueError):
        normalizar(crudo)


def test_limpiar_texto_nan():
    assert limpiar_texto(float("nan")) == ""
    assert limpiar_texto("  hola \n\n mundo ") == "hola mundo"


def test_base_clasica_aprende(crudo):
    df = normalizar(crudo)
    pipe = base_clasica.entrenar(df["texto"], df["etiqueta"], buscar=False)
    pred = base_clasica.predecir(pipe, df["texto"])
    assert evaluacion.metricas(df["etiqueta"], pred["prediccion"])["accuracy"] > 0.9
    assert len(base_clasica.palabras_clave(pipe, 5)) == 5


@pytest.mark.parametrize("respuesta,esperado", [
    ('{"etiqueta": "FALSA", "confianza": 0.9, "razon": "x"}', (1, 0.9)),
    ('Claro: ```json\n{"etiqueta": "VERDADERA", "confianza": 0.7}\n```', (0, 0.7)),
    ("La noticia es FALSA.", (1, None)),
    ("No puedo determinarlo", (None, None)),
    ("", (None, None)),
])
def test_interpretar_respuesta_llm(respuesta, esperado):
    assert llm.interpretar(respuesta) == esperado


def test_prob_falsa():
    assert llm.prob_falsa(1, 0.9) == 0.9
    assert llm.prob_falsa(0, 0.9) == pytest.approx(0.1)
    assert llm.prob_falsa(None, None) == 0.5


def test_prompt_incluye_ejemplos(crudo):
    df = normalizar(crudo)
    df["n_palabras"] = 100
    ejemplos = llm.elegir_ejemplos(df, n_por_clase=1)
    prompt = llm.construir_prompt("texto de prueba", ejemplos)
    assert prompt.count("Ejemplo:") == 2 and "texto de prueba" in prompt


def test_metricas_ignora_sin_respuesta():
    m = evaluacion.metricas([0, 1, 1, 0], [0, 1, -1, 0])
    assert m["sin_respuesta"] == 1 and m["accuracy"] == 1.0


def test_mcnemar_e_intervalo():
    y = np.array([0, 1] * 50)
    perfecto, malo = y.copy(), 1 - y
    r = evaluacion.mcnemar(y, perfecto, malo)
    assert r["solo_a_acierta"] == 100 and r["p_valor"] < 0.001
    bajo, alto = evaluacion.intervalo_bootstrap(y, perfecto, n=200)
    assert bajo == alto == 1.0


def test_costo_llm():
    df = pd.DataFrame({"tokens_entrada": [1000, 1000], "tokens_salida": [50, 50]})
    assert evaluacion.costo_llm_por_1000(df, 0.30, 2.50) == pytest.approx(0.425)
