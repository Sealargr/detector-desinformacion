"""Demo web con Gradio. Se publica gratis en Hugging Face Spaces.

Local:   python app/app.py
Spaces:  sube este archivo como app.py y pon MODELO_ID con tu modelo en el Hub.
"""
import os

import gradio as gr
from transformers import pipeline

# Cambia esto por tu modelo publicado, por ejemplo "sebastianariza/beto-noticias-falsas-es"
MODELO_ID = os.environ.get("MODELO_ID", "models/beto_s42")

clasificador = pipeline("text-classification", model=MODELO_ID, truncation=True, max_length=512, top_k=None)

AVISO = ("⚠️ Este modelo detecta patrones de estilo y contenido típicos de noticias falsas en el corpus "
         "con el que se entrenó (México, 2018). No verifica hechos ni reemplaza a un verificador humano.")


def clasificar(titular: str, cuerpo: str):
    texto = f"{titular.strip()}. {cuerpo.strip()}".strip(". ")
    if len(texto.split()) < 15:
        return {"Escribe una noticia más larga (mínimo 15 palabras)": 1.0}
    salida = clasificador(texto)[0]
    return {d["label"]: float(d["score"]) for d in salida}


demo = gr.Interface(
    fn=clasificar,
    inputs=[gr.Textbox(label="Titular"), gr.Textbox(label="Cuerpo de la noticia", lines=12)],
    outputs=gr.Label(label="Probabilidad", num_top_classes=2),
    title="Detector de noticias falsas en español",
    description=AVISO,
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch()
