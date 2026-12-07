# Proyecto de portafolio en ciencia de datos: todo lo que hicimos

Documento maestro con el resumen completo de la conversación: objetivos, decisiones, opciones consideradas, el proyecto elegido, el repositorio, el plan de 15 días, los pasos del Día 1 y los README del proyecto y del perfil de GitHub.

---

## 1. Resumen en 10 líneas

1. Querías hacer proyectos de portafolio como científico de datos y me pasaste dos ideas de guía (detector de fraude/riesgo crediticio con XGBoost + Streamlit, y analizador de reseñas con un LLM).
2. Te presenté las áreas con demanda en el mercado de ciencia de datos.
3. Me dijiste que "engineer" no te llama la atención, pero sí crear modelos tú mismo, usar IA generativa y, algún día, tener una consultora de ciencia de datos.
4. Te expliqué la diferencia entre AI engineer y el rol de modelado (Applied Scientist / ML Scientist) y cuál encaja con tu meta.
5. Te di 7 opciones de proyecto y escogiste la **opción 1: detector de noticias falsas en español (IA generativa + modelo propio)**.
6. Confirmé que es viable en 15 días con 4 a 6 horas diarias, y que solo tenías Claude Pro hasta el día siguiente, así que armé todo para que pudieras seguir solo.
7. Construí el repositorio `detector-desinformacion` (código, 3 notebooks, app, pruebas, CI) y un plan día por día. Te entregué `detector-desinformacion.zip` y `PLAN_15_DIAS.md`.
8. Te guié paso a paso por el Día 1 (cuentas, Git, entorno virtual, pruebas, GitHub Actions).
9. Revisamos tu GitHub y armé el README de tu perfil.
10. Lo corregimos: sin emojis, con tus contactos reales y con dos proyectos nuevos (Data Challenge HUN y el libro de cáncer).

---

## 2. Tu perfil y lo que buscas

- Estudiante de Ciencia de Datos, Universidad del Norte, Barranquilla.
- Te gusta crear y entrenar modelos, no tanto la parte de ingeniería de sistemas.
- Te atrae la IA generativa aplicada.
- Meta a largo plazo: tener una consultora de ciencia de datos.
- Tiempo disponible: unos 15 días de vacaciones, entre 4 y 6 horas diarias.
- Restricción: Claude Pro solo hasta el día siguiente, por eso el proyecto se entregó con guía completa.

---

## 3. Mercado: temas de ciencia de datos con demanda

Lo que piden en casi todas las ofertas: Python, machine learning y SQL. Cada vez pesa más llevar modelos a producción y entender de ingeniería de datos.

> Nota: las cifras de crecimiento que te mencioné (la demanda de NLP y prompt engineering pasó del 5 % al 19 % entre 2023 y 2024, y las ofertas de AI/ML Engineer crecieron 143 % en un año) salieron de búsquedas web. Verifica la fuente antes de citarlas en una entrevista o en LinkedIn.

Áreas donde te puedes especializar:

1. **Riesgo y finanzas** (crédito, fraude, cobranza). Probablemente lo que más empleo da en Colombia: bancos, fintechs y aseguradoras. Datos tabulares, boosting, AUC/KS, calibración, explicabilidad.
2. **IA generativa aplicada** (LLM, RAG, evaluación de modelos). Es lo que más crece. Lo que distingue es evaluar con métricas, no solo llamar una API.
3. **Producto y experimentación** (pruebas A/B, inferencia causal). Mucha estadística y SQL. Hay menos competencia que en ML puro.
4. **Series de tiempo.** Demanda, inventario, energía, precios.
5. **Clientes y marketing.** Churn, segmentación, valor de vida del cliente, recomendadores. Muchas vacantes junior.
6. **MLOps / ML en producción.** Es una capa que suma a cualquier sector.
7. **Nichos:** NLP en español, datos geoespaciales, salud. Menos vacantes, menos competencia.

Recomendación general: escoger un sector y sumarle prácticas de producción en cada proyecto (pruebas, despliegue, reproducibilidad).

---

## 4. AI engineer vs. el rol que describes tú

- **AI engineering:** construir productos sobre modelos que ya existen (APIs de LLM, RAG, agentes, infraestructura). Se parece a desarrollo de software.
- **Modelado (Applied Scientist / ML Scientist):** entender el problema, escoger o diseñar el modelo, entrenarlo, evaluarlo con rigor y explicar qué significa. Es lo que describes cuando dices "crear modelos".
- Crear desde cero modelos del tamaño de GPT es investigación pura (maestría o doctorado y mucho cómputo). La versión realista y bien pagada es entrenar o adaptar modelos para problemas concretos: un clasificador propio, fine-tuning de un modelo pequeño para español, un modelo de pronóstico a la medida.
- **Para la consultora** pesa más traducir un problema de negocio en un modelo y el modelo en una decisión con plata de por medio. Los servicios que más se venden: pronóstico de demanda, churn, riesgo, segmentación y, cada vez más, adopción de IA generativa con criterio.

Combinación recomendada para ti:
- **Base:** modelado sólido (estadística, ML clásico, deep learning).
- **Especialidad:** IA generativa desde el lado del modelado (ajustar, comparar y evaluar), no desde la "plomería".
- **Mentalidad de consultor:** cada proyecto termina en una recomendación con números.

---

## 5. Las 7 opciones de proyecto que te di

1. **Detector de noticias falsas o ciberacoso en español** (fine-tuning de un modelo pequeño + comparación con LLM y modelo clásico). **Escogida.**
2. **Scoring de riesgo crediticio** con umbral de aprobación por ganancia.
3. **Pronóstico de demanda** para retail o restaurantes.
4. **Churn con estrategia de retención** (incluye uplift modeling).
5. **Asistente que responde con documentos** (RAG) con un sistema propio de evaluación.
6. **Análisis causal:** qué funcionó de verdad en una campaña o política.
7. **Modelo con datos abiertos de Colombia** (por ejemplo Saber 11 o deserción universitaria).

---

## 6. Proyecto elegido: detector de noticias falsas en español

**Idea:** ajustar un modelo de lenguaje en español (BETO) para clasificar noticias como verdaderas o falsas y compararlo contra un modelo clásico y contra un LLM grande por API. El resultado final es una recomendación de consultor: cuál conviene según calidad, costo y velocidad.

**Viabilidad en 15 días:** sí, con 4 a 6 horas diarias. Los días 7 y 15 son de colchón.

**Qué entrega al final:**
- Tabla comparativa con F1 macro, intervalo de confianza, tiempo por noticia y costo por 1.000 noticias.
- Prueba estadística (McNemar) para saber si la diferencia entre modelos es real.
- Análisis de errores por tema y lectura manual.
- Modelo publicado en Hugging Face Hub y demo web gratis en Hugging Face Spaces.
- README de portafolio con recomendación.

### 6.1 Datos

**Spanish Fake News Corpus (FakeDeS, IberLEF 2021).** Repositorio: `https://github.com/jpposadas/FakeNewsCorpusSpanish`. Licencia CC BY 4.0.

| Partición | Archivo | Origen | Uso |
|---|---|---|---|
| train | `train.xlsx` | Noticias mexicanas, 2018 | Entrenar |
| validación | `development.xlsx` | Mismo origen | Hiperparámetros y mejor época |
| test | `test.xlsx` | 2021: COVID-19 y otros países | Evaluación final fuera de dominio |

- Columnas del corpus: Id, Category, Topic, Source, Headline, Text, Link.
- Etiquetas: "true" o "fake" en la columna Category (el código las normaliza a 0 = verdadera, 1 = falsa).
- La versión 1.0 tiene 971 noticias (491 reales y 480 falsas). La versión 2.0 trae un test de 572 noticias balanceado.
- El test se mira una sola vez por modelo.
- El cambio de dominio entre train (2018) y test (2021) es un hallazgo en sí mismo: mide cuánto bajan los modelos ante temas nuevos.

Referencia para citar: Gómez-Adorno, H., Posadas-Durán, J. P., Bel-Enguix, G., & Porto Capetillo, C. (2021). *Overview of FakeDeS at IberLEF 2021: Fake News Detection in Spanish Shared Task*. Procesamiento del Lenguaje Natural, 67, 223-231.

### 6.2 Tres enfoques a comparar

1. **Línea base clásica:** TF-IDF de palabras (1 a 2-gramas) y de caracteres (3 a 5) + regresión logística con `class_weight="balanced"`, y búsqueda de `C` en {0.3, 1, 3, 10} con validación cruzada de 5 pliegues.
2. **Transformer ajustado:** BETO (`dccuchile/bert-base-spanish-wwm-cased`) y opcionalmente RoBERTa-BNE (`PlanTL-GOB-ES/roberta-base-bne`), 3 semillas (42, 7, 123) para medir variación. Hiperparámetros por defecto: 4 épocas, lr 2e-5, lote 16, longitud máxima 512, warmup 10 %, weight decay 0.01.
3. **LLM por API:** zero-shot y few-shot (2 ejemplos por clase) con salida en JSON `{"etiqueta", "confianza", "razon"}`, caché en JSONL, pausa configurable entre llamadas y conteo de tokens para calcular el costo.

### 6.3 Metodología de evaluación

- F1 macro, accuracy, precisión y recall de la clase "falsa", AUC.
- Intervalos de confianza del 95 % por bootstrap (2.000 remuestreos).
- Prueba exacta de McNemar entre pares de modelos.
- Latencia (ms por noticia) y costo (USD por 1.000 noticias).
- F1 por tema y lectura de errores a mano.
- Escoger el mejor modelo por **validación**, nunca por test.
- Las respuestas del LLM que no se pueden interpretar se cuentan como `sin_respuesta` (valor -1) y se reportan aparte.

---

## 7. El repositorio `detector-desinformacion`

### 7.1 Estructura

```
detector-desinformacion/
├── README.md                  # README de portafolio con espacios para tus resultados
├── PLAN_15_DIAS.md            # plan día por día
├── pyproject.toml             # paquete instalable con pip install -e .
├── requirements.txt           # dependencias completas
├── requirements-ci.txt        # dependencias mínimas para GitHub Actions
├── .env.example               # plantilla de claves del LLM (nunca subir .env)
├── .gitignore
├── .github/workflows/ci.yml   # corre pytest en cada push
├── src/detector/
│   ├── config.py              # rutas, semilla, URLs, modelos de Hugging Face
│   ├── datos.py               # descarga, limpieza y particiones
│   ├── base_clasica.py        # TF-IDF + regresión logística
│   ├── finetune.py            # ajuste fino con Hugging Face (Colab)
│   ├── llm.py                 # clasificación con LLM por API + caché
│   └── evaluacion.py          # métricas, bootstrap, McNemar, costos
├── notebooks/
│   ├── 01_exploracion_y_base.ipynb
│   ├── 02_finetuning_colab.ipynb
│   └── 03_llm_y_comparacion.ipynb
├── app/app.py                 # demo con Gradio
├── tests/test_proyecto.py     # 14 pruebas
├── data/raw/  data/processed/
└── results/predicciones/  results/figuras/
```

### 7.2 Qué hace cada módulo

**`config.py`**
- Define rutas (`RAIZ`, `DATOS_CRUDOS`, `PREDICCIONES`, `FIGURAS`, `MODELOS`), la semilla 42, el diccionario `ARCHIVOS`, las etiquetas y los modelos de Hugging Face (`beto`, `roberta_bne`).

**`datos.py`**
- `descargar()`: baja los tres `.xlsx` del repo original (intenta ramas `master` y `main`); si falla, te dice que los bajes a mano.
- `limpiar_texto()`: quita URLs y espacios sobrantes, tolera NaN.
- `normalizar()`: unifica nombres de columnas, convierte la etiqueta (fake/false/falsa a 1, true/verdadera a 0), crea `texto` = titular + cuerpo, `n_palabras`, y quita duplicados. Lanza error si encuentra etiquetas desconocidas.
- `cargar_todo()`: carga las tres particiones y elimina del test cualquier texto que ya esté en train o validación para evitar fuga de datos.
- Se ejecuta con `python -m detector.datos`.

**`base_clasica.py`**
- `construir()`, `entrenar()` (con GridSearchCV opcional), `predecir()` (devuelve probabilidad, predicción y ms por noticia) y `palabras_clave()` (términos con más peso hacia cada clase, útil para el análisis de si el modelo aprende contenido, estilo o fuente).

**`llm.py`**
- Cliente compatible con OpenAI para Gemini o Groq (capa gratuita), configurado por variables de entorno.
- `construir_prompt()`, `interpretar()` (tolera texto alrededor del JSON), `prob_falsa()` (convierte etiqueta y confianza en probabilidad para el AUC), `ClienteLLM` con caché, reintentos con espera creciente y pausa, y `elegir_ejemplos()` para few-shot balanceado.
- Recorta noticias a 4.000 caracteres para controlar costo.

**`evaluacion.py`**
- `metricas()`, `intervalo_bootstrap()`, `mcnemar()`, `tabla_comparativa()`, `costo_llm_por_1000()` y `por_grupo()` (F1 por tema o fuente).

**`finetune.py`**
- Entrena con `Trainer` de Hugging Face, guarda las predicciones de cada semilla en `results/predicciones/` y el modelo en `models/<nombre>_s<semilla>/`.
- Uso: `python -m detector.finetune --modelo beto --epocas 4 --semillas 42 7 123`.

**`app/app.py`**
- Interfaz Gradio con titular y cuerpo, devuelve probabilidades por clase y muestra un aviso de limitaciones. Usa la variable `MODELO_ID`.

### 7.3 Archivos de configuración

`.env.example`:

```
# Copia este archivo como .env y pon tu clave. NUNCA subas .env a GitHub.
# Opción A: Google Gemini (capa gratuita en aistudio.google.com)
LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
LLM_API_KEY=pon_aqui_tu_clave
LLM_MODELO=gemini-2.5-flash
# Opción B: Groq (capa gratuita en console.groq.com)
# LLM_BASE_URL=https://api.groq.com/openai/v1
# LLM_MODELO=llama-3.3-70b-versatile
# Revisa en la documentación del proveedor que el nombre del modelo siga vigente.
```

`.github/workflows/ci.yml`:

```yaml
name: pruebas
on: [push, pull_request]
jobs:
  pruebas:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements-ci.txt
      - run: pytest -q
```

### 7.4 Notebooks

1. **`01_exploracion_y_base.ipynb`** (local): descarga y prepara datos, balance de clases, longitud, temas y fuentes, palabras frecuentes por clase, línea base TF-IDF + regresión logística y sus palabras clave. Tiene celdas marcadas con "✍️" para que escribas tus conclusiones.
2. **`02_finetuning_colab.ipynb`** (Google Colab con GPU T4): clona tu repo, descarga datos, entrena BETO con 3 semillas, opcionalmente RoBERTa-BNE, descarga `predicciones.zip` y sube el mejor modelo a Hugging Face Hub. Cambia `TU_USUARIO` por tu usuario de GitHub y `TU_USUARIO_HF` por el de Hugging Face.
3. **`03_llm_y_comparacion.ipynb`** (local): prueba con 20 noticias, zero-shot y few-shot completos con caché, tabla comparativa, McNemar, figura de calidad vs. velocidad, F1 por tema, errores del mejor modelo y recomendación.

### 7.5 Qué se probó y qué no

- **Probado en el entorno de trabajo:** las 14 pruebas pasan; el notebook 01 corrió completo con datos de prueba generados; la tabla comparativa se verificó con predicciones simuladas.
- **No probado:** la descarga del dataset real, el fine-tuning (necesita la GPU de Colab) y las llamadas al LLM (necesitan tu clave).
- Si alguna columna del corpus real trae otro nombre, se ajusta en `normalizar()` de `datos.py` (es el Día 2 del plan).

---

## 8. Plan de 15 días (4 a 6 horas diarias)

Regla de oro: hacer commit y push al final de cada día.

### Semana 1: datos, línea base y fine-tuning

**Día 1. Preparar todo**
- Crear cuentas: GitHub, Hugging Face, Google AI Studio (clave de Gemini gratis) o Groq.
- Instalar Python 3.11 a 3.13, Git y VS Code.
- Crear el repo `detector-desinformacion` en GitHub y subir el proyecto.
- Crear el entorno virtual e instalar dependencias. Correr `pytest -q` (14 pruebas).
- Listo cuando: el check verde de GitHub Actions aparece en el repo.

**Día 2. Conocer los datos**
- Aprender: qué es el cambio de dominio y por qué el test de 2021 es más difícil.
- Hacer: `python -m detector.datos` y las secciones 1 a 3 del notebook 01. Leer 10 noticias falsas y 10 verdaderas completas.
- Listo cuando: escribiste las conclusiones de las secciones 1 y 2.

**Día 3. Línea base clásica**
- Aprender: TF-IDF, regresión logística, precisión, recall y F1 macro.
- Hacer: sección 4 del notebook 01 e interpretar las palabras clave (contenido, estilo o fuente).
- Listo cuando: existe `results/predicciones/tfidf_logreg.csv` y escribiste la conclusión.

**Día 4. Entender los transformers**
- Aprender: curso gratis de Hugging Face (huggingface.co/learn/llm-course), capítulos 1 a 3.
- Hacer: abrir el notebook 02 en Colab (GPU T4) y correr una semilla (`--semillas 42`).
- Listo cuando: entiendes cada argumento de `TrainingArguments` en `finetune.py` y tienes el primer F1.

**Día 5. Fine-tuning serio**
- Hacer: BETO con 3 semillas (42, 7, 123) y anotar modelo, semilla, F1 en validación y F1 en test.
- Aprender: por qué varias semillas (con pocos datos el resultado varía).
- Listo cuando: tienes media ± desviación del F1 de BETO.

**Día 6. Un experimento propio**
- Escoger UNO: RoBERTa-BNE vs BETO, o `--max_len 256` vs `512`.
- Escoger el mejor por validación, nunca por test.
- Listo cuando: puedes explicar en una frase qué aprendiste.

**Día 7. Colchón y publicar el modelo**
- Subir el mejor modelo a Hugging Face Hub y escribir su model card (datos, métricas, limitaciones).
- Descargar `predicciones.zip` y poner los CSV en `results/predicciones/`. Commit.

### Semana 2: LLM, comparación y publicación

**Día 8. LLM zero-shot**
- Aprender: zero-shot, few-shot, tokens y cómo cobran los proveedores.
- Hacer: crear `.env`, correr la prueba de 20 noticias del notebook 03 y revisar que el JSON salga bien. Luego el zero-shot completo (con `pausa=4.5` tarda unos 45 minutos; la caché permite parar y seguir).
- Revisar los límites vigentes de la capa gratuita; si te bloquea, subir la pausa.
- Listo cuando: existe `llm_zero_shot.csv`.

**Día 9. LLM few-shot y una variante de prompt**
- Correr few-shot. Si alcanza la cuota, probar una variante (por ejemplo, pedir que razone sobre fuente, tono y verificabilidad).
- Listo cuando: existe `llm_few_shot.csv`.

**Día 10. Comparación**
- Secciones 3 y 4 del notebook 03: tabla comparativa, McNemar y figura de calidad vs. velocidad. Buscar el precio vigente del proveedor.
- Aprender: intervalo de confianza y p-valor en palabras simples.
- Listo cuando: tienes `results/tabla_comparativa.csv` y la figura.

**Día 11. Análisis de errores** (lo que más te diferencia)
- Leer 30 errores del mejor modelo y clasificarlos a mano (sátira, tema nuevo como COVID, noticia corta, titular engañoso con cuerpo real). Hacer tabla de conteos y comparar F1 por tema.
- Listo cuando: tienes 3 hallazgos concretos con números.

**Día 12. Demo en vivo**
- Crear un Space de Gradio en Hugging Face, subir `app/app.py` como `app.py` y un `requirements.txt` con `transformers` y `torch`, definir `MODELO_ID`.
- Probar con noticias reales de hoy (por ejemplo contrastando con ColombiaCheck).
- Listo cuando: el enlace funciona desde el celular.

**Día 13. README de portafolio**
- Llenar todo lo marcado con "✍️": tabla, recomendación, hallazgos, limitaciones, enlaces.
- Prueba de fuego: que alguien que no sabe de datos entienda la primera sección en 30 segundos.

**Día 14. Pulir y publicar**
- Borrar celdas de prueba, dejar los notebooks ejecutados de arriba a abajo, verificar `pytest` y el check de GitHub. Fijar el repo en el perfil.
- Publicar en LinkedIn: problema, figura, resultado principal y enlace a la demo. Corto.

**Día 15. Colchón y entrevistas**

Respuestas de 1 minuto para:
1. ¿Por qué F1 macro y no accuracy?
2. ¿Por qué tu modelo baja tanto en test? (cambio de dominio)
3. ¿Cómo sabes que la diferencia entre modelos no es suerte? (bootstrap y McNemar)
4. ¿Cuándo usarías el LLM y cuándo el modelo ajustado? (costo, latencia, privacidad, control)
5. ¿Qué harías con más tiempo? (más datos de Colombia, LoRA en un LLM pequeño, detectar el tema primero)

### Si te trabas (sin Claude Pro)
1. Lee el error completo de abajo hacia arriba: la última línea dice qué pasó y las de arriba dónde.
2. Busca el mensaje exacto entre comillas en Google o en los foros de Hugging Face.
3. Usa la versión gratuita de Claude u otro asistente pegando solo el archivo relevante y el error completo.
4. Si algo no funciona en 1 hora, simplifícalo (menos semillas, menos noticias, `--max_len 256`) y sigue. Un proyecto terminado vale más que uno perfecto a medias.

### Extras si te sobra tiempo
- Ajustar un LLM pequeño (1 a 3 mil millones de parámetros) con LoRA y compararlo.
- Recolectar 100 noticias colombianas verificadas por ColombiaCheck y medir cómo les va a tus modelos.
- Explicabilidad con `shap` o `captum`.

---

## 9. Guía del Día 1 (Windows, PowerShell)

**1. Cuentas (unos 15 minutos)**
- GitHub: ya la tienes.
- Hugging Face: crearla en huggingface.co (el usuario aparece en la URL de tu modelo y demo).
- Clave del LLM: aistudio.google.com, "Get API key". Guardarla en un lugar seguro y **no ponerla en ningún archivo del proyecto todavía**.

**2. Verificar herramientas**
```powershell
python --version
git --version
git config --global user.name "Sebastián Ariza"
git config --global user.email "tu_correo_de_github@ejemplo.com"
```
Python debe ser 3.11, 3.12 o 3.13 (con "Add Python to PATH" marcado al instalar).

**3. Ubicar el proyecto**
```powershell
cd $HOME\Documents\proyectos\detector-desinformacion
dir
```

**4. Crear el repo en GitHub** (público, sin README, sin .gitignore, sin licencia) y subir:
```powershell
git init
git add .
git commit -m "Esqueleto inicial del proyecto"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/detector-desinformacion.git
git push -u origin main
```

**5. Entorno virtual e instalación**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
# si sale error de ejecución de scripts:
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```
Puede tardar entre 10 y 20 minutos por PyTorch.

**6. Pruebas**
```powershell
pytest -q
```
Debe decir `14 passed`.

**7. GitHub Actions:** en la pestaña Actions debe aparecer "pruebas" con check verde.

**Día 1 terminado cuando:** el repo está en GitHub, `pytest -q` da 14 passed, el check está verde y tienes las cuentas de Hugging Face y la clave de Gemini.

---

## 10. README del proyecto (plantilla con espacios por llenar)

Es el `README.md` del repo `detector-desinformacion`. Estructura:

- Título y frase de una línea del problema.
- Enlaces a demo, modelo en Hugging Face y notebooks, más la insignia de CI.
- **Resultados:** tabla con F1 macro, IC 95 %, ms por noticia y USD por 1.000 noticias para los cuatro enfoques (TF-IDF + LogReg, BETO ajustado, LLM zero-shot, LLM few-shot) y la figura de calidad vs. velocidad.
- **Recomendación** en 3 o 4 líneas, escrita como consultor.
- **Hallazgos clave:** cuánto bajan los modelos de 2018 a 2021, si la diferencia entre el mejor y el segundo es significativa (McNemar), y el tipo de error más común.
- Problema, datos (con la tabla de particiones), enfoques, metodología de evaluación.
- **Limitaciones y ética:** el modelo aprende estilo, temas y fuentes del corpus, no verifica hechos; el español es mayoritariamente mexicano de 2018; un falso positivo puede etiquetar periodismo legítimo como falso, por eso sirve para priorizar revisión humana, no para censurar.
- Estructura del repo, cómo reproducirlo, tecnologías, autor y créditos del corpus.

Los espacios por llenar están marcados con "✍️" y con `TU_USUARIO`, `TU_PERFIL`.

---

## 11. Tu perfil de GitHub

### 11.1 Lo que encontré

- Usuario: **Sealargr**, nombre "Sebastian Ariza Grubert". Sin biografía ni ubicación en el perfil.
- 2 repositorios públicos: `LatinR` y `Sealargr` (el del README del perfil).
- Logro de GitHub: Pull Shark.
- No pude leer la lista de repositorios ni la actividad por restricciones del sitio, así que armé el perfil con los README de los repos que me diste.

**`Sealargr/LatinR`** (R): flujo reproducible para analizar el confort térmico en Barranquilla con datos horarios de la NOAA (estación Ernesto Cortissoz, enero 2023 a agosto 2025).
- Métodos: humedad relativa (fórmula de Magnus), temperatura aparente de Steadman, Índice de Confort Térmico diario y cadenas de Markov de tres estados por temporada (seca de diciembre a abril, lluviosa de mayo a noviembre).
- Resultados: mayor comodidad relativa a principios de año, sobre todo en febrero, y menor en septiembre. La temperatura aparente alcanza su máximo entre las 11:00 y las 14:00. Persistencia alta: de nivel alto a alto 77 % en temporada seca y de bajo a bajo 65 % en temporada lluviosa. Correlación de Spearman de aproximadamente -0.81 entre humedad y viento.
- Paquetes: dplyr, tidyr, ggplot2, scales, rmarkdown, knitr (R 4.2 o superior). Salidas en HTML y PDF y un sitio en GitHub Pages (`docs/`).
- Es el trabajo #22 de LatinR 2026. Autores: Joseph Arias Viloria y Sebastian Ariza Grubert, Universidad del Norte.

**`J0S23/Libro`** (proyecto de Métodos Estadísticos): libro en R Markdown y bookdown con capítulos de introducción, EDA, metodología, análisis estadístico, discusión, conclusiones y referencias.
- Pregunta: si la mortalidad por cáncer difiere de forma significativa entre regiones de EE. UU. con distinto nivel socioeconómico (pobreza, ingreso, educación y cobertura de salud), y qué tan fuerte es la asociación.
- Variable respuesta: `target_deathrate`. Variables clave: `povertypercent`, `medincome`, `binnedinc`, `coverage_balance`.
- Objetivos: normalidad y varianzas, comparación de grupos (t, z, Welch o no paramétrica), correlaciones de Pearson, ANOVA por cobertura, chi-cuadrado entre ingreso y mortalidad, y regresión lineal múltiple con supuestos, atípicos, VIF por debajo de 5, AIC/BIC y dummies de ingreso (decil más bajo como referencia).
- Detalle pendiente: el README del repo sigue siendo la plantilla de bookdown y no tiene descripción.

**`DiegoxorG/data-challenge-hun`** (Data Challenge HUN 2026, equipo *The Outliers*: Joseph Arias, Sebastian Ariza y Diego Payares): análisis del flujo de pacientes en urgencias del Hospital Universidad del Norte con una base OMOP CDM en PostgreSQL.
- Métodos: reconstrucción de episodios y trayectorias, análisis de cuellos de botella, pronóstico horario de llegadas a 14 días con un GLM de conteo contra líneas base, *backtesting* móvil, intervalos del 90 % calibrados, escenarios con la ley de Little y una señal de saturación por turno (verde, amarillo, rojo) con protocolo de acción.
- Herramientas: Python, PostgreSQL, SQL, Jupyter, Power BI, pre-commit y GitHub Actions. Se reproduce con una base sintética.
- **Datos sensibles:** el repositorio establece que no contiene ni debe contener datos del HUN. En el perfil solo se describen métodos, nunca datos ni cifras del hospital.

### 11.2 Correcciones que pediste

- Sin emojis.
- LinkedIn: `https://www.linkedin.com/in/sebastian-ariza-grubert-681371355/`
- Correo de la universidad: `sgrubert@uninorte.edu.co`
- Correo personal: `sebastianariza0607@gmail.com`
- Sin cuenta de Hugging Face en el perfil.
- Agregar el libro de cáncer (`https://github.com/J0S23/Libro`) y el Data Challenge (`https://github.com/DiegoxorG/data-challenge-hun`), sin datos.

### 11.3 README final del perfil (listo para pegar en `Sealargr/README.md`)

````markdown
<h1 align="center">Hola, soy Sebastián Ariza Grubert</h1>
<h3 align="center">Estudiante de Ciencia de Datos en la Universidad del Norte · Barranquilla, Colombia</h3>

<p align="center">
  Me interesa <b>crear y evaluar modelos</b>, desde la estadística clásica hasta los modelos de lenguaje,
  y convertir sus resultados en decisiones claras.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/sebastian-ariza-grubert-681371355/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:sgrubert@uninorte.edu.co"><img src="https://img.shields.io/badge/Uninorte-sgrubert%40uninorte.edu.co-0078D4?style=for-the-badge&logo=microsoftoutlook&logoColor=white" alt="Correo Uninorte"></a>
  <a href="mailto:sebastianariza0607@gmail.com"><img src="https://img.shields.io/badge/Gmail-sebastianariza0607%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a>
</p>

---

## En qué estoy trabajando

- **Detector de noticias falsas en español:** ajusto un modelo de lenguaje en español (BETO) y lo comparo contra un modelo clásico y un LLM grande en calidad, costo y velocidad.
- **LatinR 2026:** presento con Joseph Arias Viloria un análisis reproducible del confort térmico en Barranquilla (trabajo #22).
- **Aprendiendo:** fine-tuning de transformers con Hugging Face, evaluación de LLMs y pruebas estadísticas para comparar modelos.

---

## Proyectos destacados

### [Flujo de urgencias del Hospital Universidad del Norte](https://github.com/DiegoxorG/data-challenge-hun) · Python, SQL · Data Challenge HUN 2026
Con el equipo *The Outliers* (Joseph Arias, Diego Payares y yo) analizamos el flujo de pacientes en urgencias a partir de una base OMOP CDM en PostgreSQL.
- Reconstrucción de episodios y trayectorias de pacientes, y análisis de cuellos de botella.
- Pronóstico horario de llegadas a 14 días con un **GLM de conteo**, validación con *backtesting* móvil e intervalos del 90 % calibrados.
- Escenarios de mejora basados en la **ley de Little** y una alerta de saturación por turno (verde, amarillo, rojo) con protocolo de acción.
- Tablero en Power BI. Los datos del hospital nunca salen de su entorno; el repositorio se reproduce con una base sintética.
- `Python` `PostgreSQL` `SQL` `Power BI` `Jupyter` `GitHub Actions`

### [Confort térmico en Barranquilla](https://github.com/Sealargr/LatinR) · R · LatinR 2026
Flujo reproducible en R con datos horarios de la NOAA (aeropuerto Ernesto Cortissoz, 2023-2025).
- Calculé humedad relativa (fórmula de Magnus), temperatura aparente de Steadman y un **Índice de Confort Térmico** diario.
- Modelé la transición diaria entre niveles de confort con **cadenas de Markov por temporada** (seca y lluviosa).
- Hallazgos: febrero es el mes más cómodo y septiembre el menos; en temporada seca, un día de incomodidad alta es seguido por otro igual el **77 %** de las veces.
- `R` `dplyr` `tidyr` `ggplot2` `R Markdown`

### [Cáncer y condiciones socioeconómicas](https://github.com/J0S23/Libro) · R · Métodos Estadísticos
Libro en bookdown, hecho con Joseph Arias, que estudia si la mortalidad por cáncer en regiones de Estados Unidos cambia según la pobreza, el ingreso, la educación y la cobertura de salud.
- Comparación de regiones con alta y baja pobreza (pruebas t, Welch o no paramétricas según normalidad y varianzas).
- Correlaciones de Pearson, ANOVA por tipo de cobertura y prueba chi-cuadrado entre ingreso y mortalidad.
- **Regresión lineal múltiple** con revisión de supuestos, atípicos, VIF y selección por AIC/BIC, más variables dummy de ingreso.
- `R` `bookdown` `R Markdown` `ggplot2`

### [Detector de noticias falsas en español](https://github.com/Sealargr/detector-desinformacion) · Python · En progreso
¿Conviene un modelo clásico, un transformer ajustado o un LLM gigante? Comparación con F1, intervalos de confianza, prueba de McNemar, costo por cada 1.000 noticias y una demo en vivo.
- `Python` `scikit-learn` `PyTorch` `Hugging Face Transformers` `API de LLM` `Gradio`

### Timeless Glitch · Python · Estructuras de Datos 2
Juego multijugador 2D sobre desinformación y ciberacoso, hecho en equipo para la universidad. Fui el programador principal.
- Árboles **ABB y AVL** para el expediente de casos, con recorrido inorden para el informe final.
- **Servidor autoritativo** multijugador desplegado con Docker, bots que usan el mismo protocolo que los jugadores y más de 600 pruebas automáticas.
- Banda sonora compuesta por síntesis propia.
- `Python` `pygame-ce` `Docker` `unittest`

---

## Herramientas

**Lenguajes**
<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/R-276DC3?style=flat-square&logo=r&logoColor=white" alt="R">
  <img src="https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white" alt="SQL">
</p>

**Ciencia de datos y ML**
<p>
  <img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas">
  <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch">
  <img src="https://img.shields.io/badge/tidyverse-1A162D?style=flat-square&logo=tidyverse&logoColor=white" alt="tidyverse">
  <img src="https://img.shields.io/badge/ggplot2-276DC3?style=flat-square&logo=r&logoColor=white" alt="ggplot2">
</p>

**Datos, reportes y trabajo**
<p>
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=black" alt="Power BI">
  <img src="https://img.shields.io/badge/R%20Markdown-2A6EBB?style=flat-square&logo=rstudioide&logoColor=white" alt="R Markdown">
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter">
  <img src="https://img.shields.io/badge/Google%20Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=black" alt="Colab">
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/LaTeX-008080?style=flat-square&logo=latex&logoColor=white" alt="LaTeX">
</p>

---

## Temas que me interesan
Modelos de lenguaje en español, desinformación, analítica en salud, estadística aplicada al clima y cómo saber si un modelo es mejor que otro de verdad.

<p align="center"><i>Abierto a prácticas y proyectos en ciencia de datos.</i></p>
````

### 11.4 Tareas pendientes en GitHub

1. Poner una biografía en el perfil, por ejemplo "Estudiante de Ciencia de Datos · Uninorte · Barranquilla".
2. Fijar los repositorios (LatinR y, cuando exista, el detector).
3. En `LatinR`, agregar descripción corta y el enlace de GitHub Pages si está activo.
4. En `Libro`, reemplazar el README de plantilla por uno de 4 o 5 líneas con la pregunta, los datos y el enlace al libro publicado (le toca a Joseph o a ustedes dos).
5. El enlace del detector de noticias falsas dará error hasta que subas ese repo con el nombre `detector-desinformacion`. Mientras tanto, quítale el enlace al título.
6. Timeless Glitch no tiene enlace porque vive en el repo del equipo (`EDD2LAB/laboratorio`). Agrégalo solo si ese repo es público.

---

## 12. Proyecto alterno que dejé a medias: scoring de riesgo crediticio

Antes de que escogieras, empecé un repositorio de riesgo crediticio como propuesta. **No se terminó ni se entregó**, y no está en el zip. Lo que se alcanzó a diseñar:

- Dataset: *Give Me Some Credit* de Kaggle (`cs-training.csv`), con columnas renombradas al español.
- Limpieza: edad 0 como error, códigos de mora 96 y 98 convertidos en NaN con una bandera, duplicados fuera. La imputación va dentro del pipeline para evitar fuga de datos.
- Partición en entrenamiento, validación y prueba, estratificada.
- Variables derivadas con sentido de negocio (total de moras, mora grave, ingreso faltante, deuda mensual estimada, ingreso por persona, uso recortado al percentil 99).
- Modelos: regresión logística como línea base, boosting de scikit-learn y XGBoost, con calibración isotónica.
- Evaluación: AUC, Gini, KS, PR-AUC, Brier, tabla de deciles de riesgo y **umbral de aprobación que maximiza la ganancia** con supuestos de negocio explícitos (monto promedio, margen del buen cliente y pérdida dado incumplimiento). Si las probabilidades están calibradas, conviene aprobar cuando `p < G / (G + L)`.
- Revisión de equidad por grupo (por ejemplo, rangos de edad).
- Si quieres retomarlo, es un buen segundo proyecto: encaja con la consultora y es la otra área con más empleo en Colombia.

---

## 13. Otras ideas para después del primer proyecto

- Proyecto de riesgo crediticio (sección anterior) como proyecto clásico con decisión de negocio.
- Fine-tuning con LoRA de un LLM pequeño para detectar ciberacoso en español, conectando con el tema de Timeless Glitch.
- Pronóstico de demanda para pymes (series de tiempo + ML).
- Churn con uplift modeling.
- RAG sobre leyes colombianas con un sistema propio de evaluación de alucinaciones.
- Análisis causal de una campaña o política pública.
- Modelo con datos abiertos de Colombia (ICFES o deserción universitaria).

---

## 14. Archivos entregados

| Archivo | Qué es |
|---|---|
| `detector-desinformacion.zip` | Repositorio completo del proyecto (código, notebooks, app, pruebas, CI, README y plan) |
| `PLAN_15_DIAS.md` | Plan día por día |
| `README.md` (perfil) | README final de tu perfil de GitHub (sección 11.3 de este documento) |
| `proyecto_portafolio_completo.md` | Este documento |

---

## 15. Lista rápida de pendientes

- [ ] Crear cuentas (Hugging Face, clave de Gemini o Groq) y repo `detector-desinformacion` en GitHub.
- [ ] Subir el proyecto, instalar dependencias y ver `14 passed` y el check verde.
- [ ] Día 2: descargar datos reales y revisar si `normalizar()` necesita ajustes de columnas.
- [ ] Seguir el plan de los días 3 al 15.
- [ ] Reemplazar `TU_USUARIO`, `TU_PERFIL` y `TU_USUARIO_HF` en README y notebooks.
- [ ] Pegar el README del perfil, poner biografía y fijar repositorios.
- [ ] Pedirle a Joseph un README real para el repo `Libro`.
- [ ] Publicar en LinkedIn al terminar el proyecto.
