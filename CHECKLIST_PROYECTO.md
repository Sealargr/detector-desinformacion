# Checklist: Detector de noticias falsas en español

Marca con `[x]` cada casilla al terminarla. Funciona en VS Code (vista previa de Markdown) y en GitHub.
Regla de oro: **commit y push al final de cada día.**

---

## Día 1 · Preparar todo
- [X] Cuenta de GitHub lista
- [X] Cuenta de Hugging Face creada y correo verificado
- [X] Token de Hugging Face (tipo Write) creado y guardado en un lugar seguro
- [X] Clave de API de Gemini (Google AI Studio) o Groq creada y guardada (sin activar facturación si no es necesario)
- [ ] Python 3.11 a 3.13 instalado (`python --version`)
- [ ] Git instalado (`git --version`)
- [ ] VS Code instalado
- [ ] Zip del proyecto descomprimido y abierto en VS Code (o repo reconstruido)
- [ ] Repo `detector-desinformacion` creado en GitHub (público, sin README)
- [ ] Proyecto subido con `git init`, `commit`, `remote add origin` y `push`
- [ ] Entorno virtual creado (`python -m venv .venv`) y activado
- [ ] `pip install -r requirements.txt` ejecutado sin errores
- [ ] `pip install -e .` ejecutado sin errores
- [ ] `pytest -q` muestra 14 pruebas pasando
- [ ] `.env` creado a partir de `.env.example` con tu clave
- [ ] `.env` aparece en `.gitignore` y NO se subió a GitHub
- [ ] Check verde de GitHub Actions en el repo
- [ ] Commit y push del día

## Día 2 · Conocer los datos
- [ ] Entendí qué es el cambio de dominio (*domain shift*) y por qué el test de 2021 es más difícil
- [ ] `python -m detector.datos` corre y descarga los datos
- [ ] Revisé si `normalizar()` necesita ajuste por nombres de columnas
- [ ] Secciones 1 a 3 del notebook `01` ejecutadas
- [ ] Leí 10 noticias falsas completas
- [ ] Leí 10 noticias verdaderas completas
- [ ] Escribí las conclusiones ✍️ de la sección 1
- [ ] Escribí las conclusiones ✍️ de la sección 2
- [ ] Commit y push del día

## Día 3 · Línea base clásica
- [ ] Entendí TF-IDF, regresión logística, precisión, recall y F1 macro
- [ ] Sección 4 del notebook `01` ejecutada
- [ ] Interpreté las palabras clave: ¿contenido, estilo o fuente?
- [ ] Existe `results/predicciones/tfidf_logreg.csv`
- [ ] Escribí la conclusión ✍️ de la línea base
- [ ] Commit y push del día

## Día 4 · Entender los transformers
- [ ] Capítulo 1 del curso de Hugging Face (huggingface.co/learn/llm-course)
- [ ] Capítulo 2 del curso
- [ ] Capítulo 3 del curso (fine-tuning)
- [ ] Notebook `02` abierto en Google Colab con GPU T4
- [ ] `TU_USUARIO` y `TU_USUARIO_HF` reemplazados en el notebook
- [ ] Corrí una semilla (`--semillas 42`) y tengo el primer F1
- [ ] Entiendo cada argumento de `TrainingArguments` en `finetune.py`
- [ ] Commit y push del día

## Día 5 · Fine-tuning serio
- [ ] BETO entrenado con la semilla 42
- [ ] BETO entrenado con la semilla 7
- [ ] BETO entrenado con la semilla 123
- [ ] Tabla anotada: modelo, semilla, F1 en validación, F1 en test
- [ ] Tengo la media ± desviación del F1 de BETO
- [ ] Entiendo por qué se usan varias semillas
- [ ] Commit y push del día

## Día 6 · Un experimento propio
- [ ] Escogí UNO: RoBERTa-BNE vs BETO, o `--max_len 256` vs `512`
- [ ] Corrí el experimento
- [ ] Lo anoté en la tabla de experimentos
- [ ] Escogí el mejor modelo por **validación**, no por test
- [ ] Puedo explicar en una frase qué aprendí del experimento
- [ ] Commit y push del día

## Día 7 · Colchón y publicar el modelo
- [ ] Mejor modelo subido a Hugging Face Hub (última celda del notebook `02`)
- [ ] Model card escrita: datos, métricas y limitaciones
- [ ] `predicciones.zip` descargado
- [ ] CSV copiados en `results/predicciones/` del repo
- [ ] Commit y push del día

## Día 8 · LLM zero-shot
- [ ] Entendí zero-shot, few-shot, tokens y cómo cobran los proveedores
- [ ] Revisé los límites vigentes de la capa gratuita del proveedor
- [ ] Revisé que el nombre del modelo en `.env` siga vigente
- [ ] Prueba de 20 noticias del notebook `03` ejecutada
- [ ] Revisé que el JSON de las respuestas salga bien
- [ ] Zero-shot completo ejecutado (con `pausa` ajustada si hace falta)
- [ ] Existe `llm_zero_shot.csv`
- [ ] Commit y push del día

## Día 9 · LLM few-shot y variante de prompt
- [ ] Few-shot ejecutado
- [ ] Existe `llm_few_shot.csv`
- [ ] (Si alcanzó la cuota) Probé una variante del prompt y la comparé
- [ ] Commit y push del día

## Día 10 · Comparación
- [ ] Tabla comparativa generada (secciones 3 y 4 del notebook `03`)
- [ ] Prueba de McNemar ejecutada entre pares de modelos
- [ ] Figura de calidad vs. velocidad generada
- [ ] Busqué el precio vigente del proveedor y calculé el costo por 1.000 noticias
- [ ] Entiendo qué es un intervalo de confianza y qué significa un p-valor
- [ ] Existe `results/tabla_comparativa.csv`
- [ ] Existe la figura en `results/figuras/`
- [ ] Commit y push del día

## Día 11 · Análisis de errores
- [ ] Leí 30 errores del mejor modelo
- [ ] Los clasifiqué a mano (sátira, tema nuevo como COVID, noticia corta, titular engañoso con cuerpo real, etc.)
- [ ] Hice una tabla de conteos por tipo de error
- [ ] Comparé el F1 por tema entre modelos
- [ ] Tengo 3 hallazgos concretos con números
- [ ] Commit y push del día

## Día 12 · Demo en vivo
- [ ] Space de tipo Gradio creado en Hugging Face
- [ ] `app/app.py` subido como `app.py`
- [ ] `requirements.txt` del Space con `transformers` y `torch`
- [ ] Variable `MODELO_ID` apuntando a mi modelo del Hub
- [ ] Probé con noticias reales de hoy (verdaderas y falsas, por ejemplo contrastando con ColombiaCheck) y anoté qué pasó
- [ ] El enlace de la demo funciona desde el celular
- [ ] Commit y push del día

## Día 13 · README de portafolio
- [ ] Tabla de resultados llena
- [ ] Recomendación de consultor escrita (qué modelo conviene según calidad, costo y velocidad)
- [ ] Hallazgos escritos con números
- [ ] Limitaciones escritas
- [ ] Enlaces al modelo y a la demo puestos
- [ ] Figura principal arriba del README
- [ ] Todo lo marcado con ✍️ completado
- [ ] Prueba de fuego: alguien que no sabe de datos entiende la primera sección en 30 segundos
- [ ] Commit y push del día

## Día 14 · Pulir y publicar
- [ ] Celdas de prueba borradas
- [ ] Notebooks ejecutados de arriba a abajo
- [ ] `pytest` pasa
- [ ] Check de GitHub Actions en verde
- [ ] Repo fijado (pinned) en mi perfil de GitHub
- [ ] Publicación en LinkedIn: problema, figura, resultado principal y enlace a la demo (corta)
- [ ] Commit y push del día

## Día 15 · Colchón y preparación para entrevistas
Respuesta de 1 minuto lista para cada pregunta:
- [ ] ¿Por qué F1 macro y no accuracy?
- [ ] ¿Por qué tu modelo baja tanto en test? (cambio de dominio)
- [ ] ¿Cómo sabes que la diferencia entre modelos no es suerte? (bootstrap y McNemar)
- [ ] ¿Cuándo usarías el LLM y cuándo el modelo ajustado? (costo, latencia, privacidad, control)
- [ ] ¿Qué harías con más tiempo? (más datos de Colombia, LoRA en un LLM pequeño, detectar el tema primero)

---

## Entregables finales del proyecto
- [ ] Tabla comparativa con F1 macro, intervalo de confianza, tiempo por noticia y costo por 1.000 noticias
- [ ] Prueba de McNemar entre modelos
- [ ] Análisis de errores por tema y lectura manual
- [ ] Modelo publicado en Hugging Face Hub
- [ ] Demo web en Hugging Face Spaces
- [ ] README de portafolio con recomendación
- [ ] Repo público, con historial de commits constante y CI en verde

## Buenas prácticas de metodología (verifica al final)
- [ ] El test se miró una sola vez por modelo
- [ ] El mejor modelo se escogió por validación, nunca por test
- [ ] Las respuestas del LLM que no se pudieron interpretar se reportan aparte (`sin_respuesta`)
- [ ] Ninguna clave (`.env`, token de Hugging Face) está en GitHub

## Extras opcionales
- [ ] Ajustar un LLM pequeño (1 a 3 mil millones de parámetros) con LoRA y compararlo
- [ ] Recolectar 100 noticias colombianas verificadas por ColombiaCheck y medir cómo les va a los modelos
- [ ] Explicabilidad con `shap` o `captum`
- [ ] README del perfil de GitHub actualizado con este proyecto
