# Plan de 15 días (4 a 6 horas diarias)

Cada día tiene una **meta**, lo que tienes que **aprender**, lo que tienes que **hacer** y un **listo cuando**. Si un día te sobra tiempo, adelanta. Si te atrasas, los días 7 y 15 son de colchón.

Regla de oro: **haz commit y push al final de cada día**. Un historial de commits constante también se ve en tu perfil de GitHub.

---

## Semana 1 · Datos, línea base y fine-tuning

### Día 1 · Preparar todo
- **Hacer:**
  - Crea cuentas: GitHub, Hugging Face (huggingface.co), Google AI Studio (clave de Gemini gratis) o Groq.
  - Instala Python 3.11 o 3.12, Git y VS Code.
  - Crea el repo `detector-desinformacion` en GitHub (público, sin README) y sube esta carpeta:
    ```bash
    git init
    git add .
    git commit -m "Esqueleto inicial del proyecto"
    git branch -M main
    git remote add origin https://github.com/TU_USUARIO/detector-desinformacion.git
    git push -u origin main
    ```
  - Crea el entorno: `python -m venv .venv`, actívalo, `pip install -r requirements.txt` y `pip install -e .`
  - Corre `pytest -q` (deben pasar 14 pruebas).
- **Listo cuando:** el check verde de GitHub Actions aparece en el repo.

### Día 2 · Conocer los datos
- **Aprender:** qué es el cambio de dominio (*domain shift*) y por qué el test de 2021 es más difícil.
- **Hacer:** `python -m detector.datos` y las secciones 1 a 3 del notebook `01`. Mira 10 noticias falsas y 10 verdaderas leyéndolas completas.
- **Ojo:** si una columna se llama distinto, ajusta `normalizar()` en `datos.py`.
- **Listo cuando:** escribiste las conclusiones ✍️ de las secciones 1 y 2.

### Día 3 · Línea base clásica
- **Aprender:** TF-IDF, regresión logística, precisión, recall y F1 macro. (Busca "TF-IDF explicado" y la guía de scikit-learn sobre *text feature extraction*).
- **Hacer:** sección 4 del notebook `01`. Interpreta las palabras clave: ¿son de contenido, de estilo o delatan la fuente?
- **Listo cuando:** existe `results/predicciones/tfidf_logreg.csv` y escribiste la conclusión.

### Día 4 · Entender los transformers
- **Aprender:** curso gratis de Hugging Face (huggingface.co/learn/llm-course), capítulos 1 a 3. El capítulo 3 es exactamente el fine-tuning que vas a hacer.
- **Hacer:** abre `notebooks/02_finetuning_colab.ipynb` en Colab (GPU T4) y corre **una** semilla: `--semillas 42`.
- **Listo cuando:** entiendes qué hace cada argumento de `TrainingArguments` en `finetune.py` y tienes el primer F1.

### Día 5 · Fine-tuning serio
- **Hacer:** BETO con 3 semillas (42, 7, 123). Anota en una tabla: modelo, semilla, F1 en validación, F1 en test.
- **Aprender:** por qué se usan varias semillas (con pocos datos el resultado varía mucho).
- **Listo cuando:** tienes media ± desviación del F1 de BETO.

### Día 6 · Un experimento propio
- **Hacer:** escoge UNO: RoBERTa-BNE vs BETO, o `--max_len 256` vs `512`. Anótalo en la tabla de experimentos.
- **Importante:** escoge el mejor modelo por **validación**, nunca por test.
- **Listo cuando:** puedes explicar en una frase qué aprendiste del experimento.

### Día 7 · Colchón y publicar el modelo
- **Hacer:** sube el mejor modelo a Hugging Face Hub (última celda del notebook `02`). Escribe su *model card*: datos, métricas, limitaciones.
- Descarga `predicciones.zip` y pon los CSV en `results/predicciones/` de tu repo. Commit.

---

## Semana 2 · LLM, comparación y publicación

### Día 8 · LLM zero-shot
- **Aprender:** qué es zero-shot y few-shot, qué son los tokens y cómo cobran los proveedores.
- **Hacer:** crea `.env` desde `.env.example`. Corre la prueba de 20 noticias del notebook `03`. Lee las respuestas: ¿el JSON sale bien?
- Luego corre el zero-shot completo. Con `pausa=4.5` tarda ~45 minutos; la caché te deja parar y seguir.
- **Ojo:** revisa los límites actuales de la capa gratuita de tu proveedor. Si te bloquea, sube la `pausa`.
- **Listo cuando:** existe `llm_zero_shot.csv`.

### Día 9 · LLM few-shot y una variante de prompt
- **Hacer:** corre el few-shot. Si te alcanza la cuota, prueba una variante del prompt (por ejemplo, pedir que razone sobre fuente, tono y verificabilidad) y compárala.
- **Listo cuando:** existe `llm_few_shot.csv`.

### Día 10 · Comparación
- **Hacer:** secciones 3 y 4 del notebook `03`: tabla comparativa, McNemar y la figura de calidad vs. velocidad. Busca el precio vigente de tu proveedor para calcular el costo.
- **Aprender:** qué es un intervalo de confianza y qué significa un p-valor (en palabras simples, para poder explicarlo en una entrevista).
- **Listo cuando:** tienes `results/tabla_comparativa.csv` y la figura.

### Día 11 · Análisis de errores (lo que más te diferencia)
- **Hacer:** lee 30 errores del mejor modelo y clasifícalos a mano: sátira, tema nuevo (COVID), noticia corta, titular engañoso con cuerpo real, etc. Haz una tablita con conteos.
- Compara el F1 por tema entre modelos.
- **Listo cuando:** tienes 3 hallazgos concretos con números.

### Día 12 · Demo en vivo
- **Hacer:** crea un Space en Hugging Face (tipo Gradio). Sube `app/app.py` como `app.py` y un `requirements.txt` con `transformers` y `torch`. Define `MODELO_ID` con tu modelo del Hub.
- Prueba con noticias reales de hoy (verdaderas y falsas de sitios como ColombiaCheck) y anota qué pasa.
- **Listo cuando:** el enlace de la demo funciona desde el celular.

### Día 13 · README de portafolio
- **Hacer:** llena todo lo marcado con ✍️ en el README: tabla, recomendación, hallazgos, limitaciones, enlaces. Pon la figura principal arriba.
- **Prueba de fuego:** que alguien que no sabe de datos entienda la primera sección en 30 segundos.

### Día 14 · Pulir y publicar
- **Hacer:** borra celdas de prueba, deja los notebooks ejecutados de arriba a abajo, revisa que `pytest` pase y que el check de GitHub esté verde. Fija el repo en tu perfil de GitHub.
- Publica en LinkedIn: problema, figura, resultado principal, enlace a la demo. Corto.

### Día 15 · Colchón y preparación para entrevistas
Prepara respuestas de 1 minuto para:
1. ¿Por qué F1 macro y no accuracy?
2. ¿Por qué tu modelo baja tanto en test? (cambio de dominio)
3. ¿Cómo sabes que la diferencia entre modelos no es suerte? (bootstrap y McNemar)
4. ¿Cuándo usarías el LLM y cuándo el modelo ajustado? (costo, latencia, privacidad, control)
5. ¿Qué harías con más tiempo? (más datos de Colombia, ajustar un LLM pequeño con LoRA, detectar el tema primero)

---

## Si te trabas (sin Claude Pro)
1. Lee el error completo, de abajo hacia arriba: la última línea dice qué pasó, las de arriba dónde.
2. Busca el mensaje exacto entre comillas en Google o en los foros de Hugging Face.
3. Usa la versión gratuita de Claude u otro asistente pegando **solo** el archivo relevante y el error completo.
4. Si algo no funciona en 1 hora, simplifícalo (menos semillas, menos noticias, `--max_len 256`) y sigue. Un proyecto terminado vale más que uno perfecto a medias.

## Extras si te sobra tiempo
- Ajustar un LLM pequeño (por ejemplo, de 1 a 3 mil millones de parámetros) con LoRA y compararlo: es el paso siguiente natural hacia "crear tus propios modelos".
- Recolectar 100 noticias colombianas verificadas por ColombiaCheck y medir cómo les va a tus modelos.
- Explicabilidad: qué palabras pesan en cada predicción del transformer (librería `shap` o `captum`).
