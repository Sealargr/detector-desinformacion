"""Descarga, carga y limpieza del Spanish Fake News Corpus (FakeDeS)."""
from __future__ import annotations

import re
import urllib.request
from pathlib import Path

import pandas as pd

from .config import ARCHIVOS, DATOS_CRUDOS, DATOS_PROCESADOS, REPO_CORPUS


def descargar(destino: Path = DATOS_CRUDOS) -> None:
    """Descarga los tres .xlsx del repositorio original si no existen."""
    destino.mkdir(parents=True, exist_ok=True)
    for archivo in ARCHIVOS.values():
        ruta = destino / archivo
        if ruta.exists():
            continue
        for rama in ("master", "main"):
            try:
                urllib.request.urlretrieve(REPO_CORPUS.format(rama=rama, archivo=archivo), ruta)
                print(f"Descargado {archivo}")
                break
            except Exception:
                continue
        else:
            raise RuntimeError(
                f"No pude descargar {archivo}. Bájalo a mano de "
                "https://github.com/jpposadas/FakeNewsCorpusSpanish y ponlo en data/raw/"
            )


def limpiar_texto(texto: str) -> str:
    """Limpieza mínima: los transformers trabajan mejor con el texto casi original."""
    texto = str(texto) if pd.notna(texto) else ""
    texto = re.sub(r"http\S+", " ", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()


def normalizar(df: pd.DataFrame) -> pd.DataFrame:
    """Unifica nombres de columnas y crea `texto` (titular + cuerpo) y `etiqueta` (1 = falsa)."""
    df = df.rename(columns=lambda c: str(c).strip().lower())
    df = df.rename(columns={"topics": "topic", "category": "categoria"})
    if "categoria" not in df:
        raise KeyError(f"No encontré la columna de categoría. Columnas: {list(df.columns)}")

    cat = df["categoria"].astype(str).str.strip().str.lower()
    mapa = {"fake": 1, "false": 1, "falsa": 1, "true": 0, "verdadera": 0}
    desconocidas = set(cat) - set(mapa)
    if desconocidas:
        raise ValueError(f"Etiquetas no reconocidas: {desconocidas}")

    salida = pd.DataFrame({
        "titular": df.get("headline", "").map(limpiar_texto) if "headline" in df else "",
        "cuerpo": df["text"].map(limpiar_texto),
        "tema": df["topic"].astype(str).str.strip().str.lower() if "topic" in df else "desconocido",
        "fuente": df["source"].astype(str).str.strip() if "source" in df else "desconocida",
        "etiqueta": cat.map(mapa).astype(int),
    })
    salida["texto"] = (salida["titular"] + ". " + salida["cuerpo"]).str.strip(". ")
    salida["n_palabras"] = salida["texto"].str.split().str.len()
    salida = salida[salida["texto"].str.len() > 0]
    return salida.drop_duplicates(subset="texto").reset_index(drop=True)


def cargar(particion: str, carpeta: Path = DATOS_CRUDOS) -> pd.DataFrame:
    """Carga una partición: 'train', 'validacion' o 'test'."""
    ruta = carpeta / ARCHIVOS[particion]
    if not ruta.exists():
        raise FileNotFoundError(f"Falta {ruta}. Corre primero: python -m detector.datos")
    return normalizar(pd.read_excel(ruta))


def cargar_todo(carpeta: Path = DATOS_CRUDOS) -> dict[str, pd.DataFrame]:
    datos = {p: cargar(p, carpeta) for p in ARCHIVOS}
    # Evita fuga: quita del test cualquier texto que también esté en train/validación
    vistos = set(datos["train"]["texto"]) | set(datos["validacion"]["texto"])
    datos["test"] = datos["test"][~datos["test"]["texto"].isin(vistos)].reset_index(drop=True)
    return datos


def guardar_procesados(datos: dict[str, pd.DataFrame], carpeta: Path = DATOS_PROCESADOS) -> None:
    carpeta.mkdir(parents=True, exist_ok=True)
    for nombre, df in datos.items():
        df.to_csv(carpeta / f"{nombre}.csv", index=False)


if __name__ == "__main__":
    descargar()
    datos = cargar_todo()
    guardar_procesados(datos)
    for nombre, df in datos.items():
        print(f"{nombre:>10}: {len(df):4d} noticias | % falsas = {df['etiqueta'].mean():.1%}")
