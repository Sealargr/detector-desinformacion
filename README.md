# 📰 Detector de noticias falsas en español
### ¿Modelo clásico, transformer ajustado o LLM gigante? Una comparación con calidad, costo y velocidad

> **En una frase:** ajusté un modelo de lenguaje en español para detectar noticias falsas y lo comparé contra un modelo clásico y contra un LLM grande por API, para responder la pregunta que haría un cliente: *¿cuál conviene usar y por qué?*

**[🚀 Demo en vivo](https://huggingface.co/spaces/TU_USUARIO/detector-noticias-falsas)** · **[🤗 Modelo en Hugging Face](https://huggingface.co/TU_USUARIO/beto-noticias-falsas-es)** · **[📓 Notebooks](notebooks/)**

![pruebas](https://github.com/TU_USUARIO/detector-desinformacion/actions/workflows/ci.yml/badge.svg)

---

## Resultados (✍️ llénalo al final)

| Modelo | F1 macro (test) | IC 95 % | ms / noticia | USD / 1.000 noticias |
|---|---|---|---|---|
| TF-IDF + regresión logística | 0.__ | [0.__, 0.__] | __ | 0 |
| BETO ajustado (media de 3 semillas) | 0.__ ± 0.__ | [0.__, 0.__] | __ | ~0 |
| LLM zero-shot (`modelo`) | 0.__ | [0.__, 0.__] | __ | __ |
| LLM few-shot (`modelo`) | 0.__ | [0.__, 0.__] | __ | __ |

![Calidad vs velocidad](results/figuras/03_calidad_vs_velocidad.png)

### Recomendación
✍️ *Escribe 3 o 4 líneas como consultor. Ejemplo de estructura:*
- Para un medio que revisa **miles de noticias al día**, conviene ___ porque ___.
- El LLM es útil para ___, pero cuesta ___ veces más y tarda ___.
- Ningún modelo debe usarse sin revisión humana: ___.

### Hallazgos clave
1. ✍️ *Cuánto bajan todos los modelos al pasar de 2018 a 2021 (cambio de dominio).*
2. ✍️ *Si la diferencia entre el mejor y el segundo es significativa (McNemar, p = __).*
3. ✍️ *El tipo de error más común según el análisis manual.*

---

## El problema
La desinformación se mueve más rápido que la verificación manual. Un sistema que priorice qué noticias revisar primero ahorra tiempo a los verificadores. La pregunta no es solo *qué modelo acierta más*, sino **cuál da la mejor relación entre calidad, costo, velocidad y control** para usarlo de verdad.

## Datos
**Spanish Fake News Corpus (FakeDeS, IberLEF 2021)** — [repositorio original](https://github.com/jpposadas/FakeNewsCorpusSpanish), licencia CC BY 4.0.

| Partición | Origen | Uso |
|---|---|---|
| `train.xlsx` | Noticias mexicanas, 2018 | Entrenar |
| `development.xlsx` | Mismo origen | Escoger hiperparámetros y mejor época |
| `test.xlsx` | 2021: COVID-19 y otros países | Evaluación final **fuera de dominio** |

El test se mira **una sola vez** por modelo. Así la comparación es honesta.

## Enfoques
1. **Línea base clásica:** TF-IDF de palabras y caracteres + regresión logística, con búsqueda de `C` por validación cruzada.
2. **Transformer ajustado:** [BETO](https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased) (y RoBERTa-BNE), 3 semillas para medir variación.
3. **LLM por API:** zero-shot y few-shot con salida en JSON, caché de respuestas y medición de tokens para calcular el costo.

## Metodología de evaluación
- **F1 macro** (las dos clases pesan igual), precisión y recall de la clase "falsa", AUC.
- **Intervalos de confianza por bootstrap** (2.000 remuestreos).
- **Prueba de McNemar** para saber si la diferencia entre dos modelos es real o ruido.
- **Costo y latencia** por cada 1.000 noticias.
- **Análisis de errores** por tema y lectura manual de errores.

## Limitaciones y ética
- El modelo aprende **estilo, temas y fuentes** del corpus; **no verifica hechos**.
- Español mayoritariamente mexicano de 2018: puede fallar con otras variantes o temas nuevos.
- Un falso positivo puede etiquetar periodismo legítimo como falso: la herramienta sirve para **priorizar revisión humana**, no para censurar.

## Estructura
```
├── src/detector/        # código reutilizable
│   ├── datos.py         # descarga, limpieza y particiones
│   ├── base_clasica.py  # TF-IDF + regresión logística
│   ├── finetune.py      # ajuste fino con Hugging Face (Colab)
│   ├── llm.py           # clasificación con LLM por API + caché
│   └── evaluacion.py    # métricas, bootstrap, McNemar, costos
├── notebooks/           # 01 exploración · 02 fine-tuning (Colab) · 03 LLM y comparación
├── app/app.py           # demo con Gradio (Hugging Face Spaces)
├── tests/               # pruebas con pytest (corren en GitHub Actions)
└── results/             # predicciones, tabla comparativa y figuras
```

## Cómo reproducirlo
```bash
git clone https://github.com/TU_USUARIO/detector-desinformacion.git
cd detector-desinformacion
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
python -m detector.datos          # descarga y prepara los datos
pytest -q                         # pruebas
jupyter notebook notebooks/       # 01 local · 02 en Colab con GPU · 03 local
```
Para el LLM: copia `.env.example` como `.env` y pon tu clave (Gemini o Groq tienen capa gratuita).

## Tecnologías
Python · pandas · scikit-learn · PyTorch · Hugging Face Transformers · API de LLM · Gradio · pytest · GitHub Actions

## Autor
**Sebastián Ariza** · Estudiante de ✍️ ___ · [LinkedIn](https://linkedin.com/in/TU_PERFIL) · [GitHub](https://github.com/TU_USUARIO)

## Créditos del corpus
Gómez-Adorno, H., Posadas-Durán, J. P., Bel-Enguix, G., & Porto Capetillo, C. (2021). *Overview of FakeDeS at IberLEF 2021: Fake News Detection in Spanish Shared Task*. Procesamiento del Lenguaje Natural, 67, 223-231.
