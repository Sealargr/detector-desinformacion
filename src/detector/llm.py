"""Clasificación con un LLM grande por API (zero-shot y few-shot).

Usa el cliente de OpenAI contra cualquier proveedor compatible. Gemini y Groq
tienen capa gratuita y endpoint compatible. Configura en `.env`:

    LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
    LLM_API_KEY=tu_clave
    LLM_MODELO=gemini-2.5-flash        # revisa el nombre vigente en la doc del proveedor

Las respuestas se guardan en caché (JSONL) para no pagar ni esperar dos veces.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
from pathlib import Path

import pandas as pd

SISTEMA = (
    "Eres un verificador de datos experto en noticias en español. "
    "Clasificas noticias como VERDADERA o FALSA según su contenido y estilo."
)

PLANTILLA = """Clasifica la siguiente noticia.

{ejemplos}Noticia:
\"\"\"{texto}\"\"\"

Responde SOLO con un JSON válido, sin texto adicional:
{{"etiqueta": "VERDADERA" o "FALSA", "confianza": número entre 0 y 1, "razon": "máximo 20 palabras"}}"""

MAX_CARACTERES = 4000  # recorta noticias largas para controlar costo


def construir_prompt(texto: str, ejemplos: pd.DataFrame | None = None) -> str:
    bloque = ""
    if ejemplos is not None and len(ejemplos):
        partes = []
        for _, fila in ejemplos.iterrows():
            etiqueta = "FALSA" if fila["etiqueta"] == 1 else "VERDADERA"
            partes.append(f'Ejemplo:\n"""{fila["texto"][:800]}"""\nRespuesta: {{"etiqueta": "{etiqueta}"}}\n')
        bloque = "\n".join(partes) + "\n"
    return PLANTILLA.format(ejemplos=bloque, texto=texto[:MAX_CARACTERES])


def interpretar(respuesta: str) -> tuple[int | None, float | None]:
    """Convierte la respuesta del LLM en (etiqueta, confianza). Tolera texto alrededor del JSON."""
    if not respuesta:
        return None, None
    coincidencia = re.search(r"\{.*\}", respuesta, flags=re.S)
    if coincidencia:
        try:
            datos = json.loads(coincidencia.group(0))
            etiqueta = str(datos.get("etiqueta", "")).upper()
            conf = datos.get("confianza")
            conf = float(conf) if conf is not None else None
            if "FALS" in etiqueta:
                return 1, conf
            if "VERDAD" in etiqueta:
                return 0, conf
        except (json.JSONDecodeError, ValueError, TypeError):
            pass
    texto = respuesta.upper()
    tiene_falsa, tiene_verdadera = "FALSA" in texto, "VERDADERA" in texto
    if tiene_falsa != tiene_verdadera:
        return (1 if tiene_falsa else 0), None
    return None, None


def prob_falsa(etiqueta: int | None, confianza: float | None) -> float:
    """Convierte (etiqueta, confianza) en probabilidad de 'falsa' para calcular AUC."""
    if etiqueta is None:
        return 0.5
    c = 0.75 if confianza is None else min(max(confianza, 0.5), 1.0)
    return c if etiqueta == 1 else 1 - c


class ClienteLLM:
    def __init__(self, modelo: str | None = None, cache: Path | None = None,
                 pausa: float = 0.0, temperatura: float = 0.0):
        from openai import OpenAI  # import perezoso

        self.modelo = modelo or os.environ["LLM_MODELO"]
        self.cliente = OpenAI(base_url=os.environ.get("LLM_BASE_URL"), api_key=os.environ["LLM_API_KEY"])
        self.cache = cache
        self.pausa = pausa  # segundos entre llamadas (respeta el límite de la capa gratuita)
        self.temperatura = temperatura
        self._memoria = self._leer_cache()

    def _clave(self, prompt: str) -> str:
        return hashlib.sha256(f"{self.modelo}|{prompt}".encode()).hexdigest()

    def _leer_cache(self) -> dict:
        if not self.cache or not self.cache.exists():
            return {}
        with open(self.cache, encoding="utf-8") as f:
            return {d["clave"]: d for d in map(json.loads, f)}

    def _guardar(self, registro: dict) -> None:
        if self.cache:
            self.cache.parent.mkdir(parents=True, exist_ok=True)
            with open(self.cache, "a", encoding="utf-8") as f:
                f.write(json.dumps(registro, ensure_ascii=False) + "\n")

    def preguntar(self, prompt: str, reintentos: int = 5) -> dict:
        clave = self._clave(prompt)
        if clave in self._memoria:
            return self._memoria[clave]
        espera = 2.0
        for intento in range(reintentos):
            try:
                inicio = time.perf_counter()
                r = self.cliente.chat.completions.create(
                    model=self.modelo, temperature=self.temperatura,
                    messages=[{"role": "system", "content": SISTEMA}, {"role": "user", "content": prompt}],
                )
                registro = {
                    "clave": clave,
                    "respuesta": r.choices[0].message.content,
                    "segundos": time.perf_counter() - inicio,
                    "tokens_entrada": getattr(r.usage, "prompt_tokens", None),
                    "tokens_salida": getattr(r.usage, "completion_tokens", None),
                }
                self._memoria[clave] = registro
                self._guardar(registro)
                time.sleep(self.pausa)
                return registro
            except Exception as e:  # límite de tasa, red, etc.
                if intento == reintentos - 1:
                    raise
                print(f"Error ({e.__class__.__name__}); reintento en {espera:.0f} s")
                time.sleep(espera)
                espera *= 2
        raise RuntimeError("inalcanzable")

    def clasificar(self, textos: pd.Series, ejemplos: pd.DataFrame | None = None) -> pd.DataFrame:
        filas = []
        for i, texto in enumerate(textos, 1):
            reg = self.preguntar(construir_prompt(texto, ejemplos))
            etiqueta, conf = interpretar(reg["respuesta"])
            filas.append({
                "prediccion": etiqueta if etiqueta is not None else -1,
                "prob_falsa": prob_falsa(etiqueta, conf),
                "ms_por_noticia": 1000 * reg["segundos"],
                "tokens_entrada": reg["tokens_entrada"],
                "tokens_salida": reg["tokens_salida"],
                "respuesta": reg["respuesta"],
            })
            if i % 25 == 0:
                print(f"{i}/{len(textos)} noticias clasificadas")
        return pd.DataFrame(filas)


def elegir_ejemplos(train: pd.DataFrame, n_por_clase: int = 2, semilla: int = 42) -> pd.DataFrame:
    """Ejemplos balanceados y cortos para el modo few-shot."""
    cortos = train[train["n_palabras"].between(60, 250)]
    partes = [g.sample(min(n_por_clase, len(g)), random_state=semilla)
              for _, g in cortos.groupby("etiqueta")]
    return pd.concat(partes).sample(frac=1, random_state=semilla)
