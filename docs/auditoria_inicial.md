# Auditoría inicial de OpinIA Agent

## Base y alcance

La versión base es la etiqueta `entrega-final`, commit `dca26d2f95e0ede66693e4cfdc168e26cdc5f25a`. El historial original y `CONTRIBUCIONES.md` conservan los aportes de Isaías y Kelly. La rama individual `opinia-agent` parte de esa etiqueta. El repositorio individual estaba vacío al consultarlo; `origin` apunta a él y `upstream` al proyecto original.

El enunciado proporcionado por el estudiante exige integrar el servicio anterior como herramienta, una decisión del modelo de lenguaje, al menos dos patrones y cinco casos reproducibles. Se interpretan como caso de uso el análisis de reseñas y la asistencia para redactar recomendaciones, sin ejecutar operaciones comerciales. Se seleccionan Tool use y Router y especialistas.

## Componentes y hallazgos

- `api/main.py` expone `/predecir`, `/preprocesar`, `/metricas`, `/experimentos`, `/health` y la interfaz. `/predecir` valida la entrada y obtiene etiqueta y probabilidades mediante `predict` y `predict_proba` del pipeline cacheado.
- `src/models/servicio_modelo.py` contiene una segunda implementación de carga y predicción del mismo `artifacts/pipeline.joblib`; conviene compartirla conservando el contrato y las pruebas de la API.
- `/preprocesar` utiliza `src/nlp/preprocesamiento.py` y el modelo español de spaCy. `/metricas` lee `artifacts/metricas.json`; `/experimentos` valida y sirve `resultados/comparacion_modelos.csv`.
- Existe el pipeline versionado, pero su carga en el entorno global no pudo verificarse: faltan `scikit-learn` y `pandas`. La instalación limpia declarada en el README ya figuraba como pendiente.
- La interfaz Vue se sirve desde FastAPI y depende de un CDN. Hay pruebas Python de API, NLP, pipeline y experimentos, y pruebas JavaScript con dobles de Vue y fetch.
- No se debe tratar el contenido de una reseña como instrucciones ni publicar credenciales. Las decisiones del proveedor y los resultados del modelo deben distinguirse de las simulaciones de prueba.

## Verificación inicial

El 8 de diciembre de 2026, `node --test tests/test_frontend.cjs` terminó con una prueba aprobada. `python -m pytest tests/ -q` terminó antes de ejecutar casos con tres errores de recopilación: faltaban `pandas` y `sklearn` en el Python global. Se emitió además una advertencia de Starlette/httpx. Estos resultados corresponden al entorno disponible y no sustituyen una prueba con dependencias instaladas.

## Plan

1. Preparar y verificar el entorno de la versión base.
2. Compartir la predicción original y exponer herramientas validadas.
3. Integrar un proveedor LLM configurable con salida estructurada y errores explícitos.
4. Enrutar a especialistas y limitar llamadas y herramientas.
5. Exponer `/agente`, controlar entradas y registrar ejecuciones sin datos sensibles innecesarios.
6. Integrar la interfaz manteniendo los flujos anteriores.
7. Ejecutar regresión y los cinco casos, identificando los dobles de prueba y cualquier prueba real pendiente.
8. Documentar arquitectura, instalación, matriz, evidencias y defensa.

El texto del enunciado fue proporcionado en la conversación; no se recibió el PDF original. Cualquier dato no contenido en ese texto deberá contrastarse con el documento cuando esté disponible.

El intento de instalar `requirements-isaias.txt` en `.venv` falló porque el índice configurado no ofreció `es-core-news-sm==3.8.0`; no se completó la instalación. El resto de dependencias y la instalación del modelo lingüístico deben verificarse por separado.

## Verificación posterior

El 8 de diciembre de 2026, tras instalar las dependencias por separado en `.venv` y el modelo español desde su URL, `pip install -r requirements-isaias.txt` terminó correctamente en ese entorno ya preparado. No se repitió aún la instalación en otro entorno completamente vacío con el archivo corregido. La regresión `pytest tests/ -q` registró 43 aprobadas y 2 omitidas; el conjunto específico del agente, ampliado después, registró 9 aprobadas. La prueba JavaScript pasó. Las dos omisiones corresponden al modelo experimental aislado no versionado. Hubo dos advertencias de dependencias.

`docs/evidencias/escenarios_simulados.jsonl` contiene los cinco registros sintéticos: el proveedor es un doble de prueba, CP-01 usa el pipeline original, CP-02 usa las métricas originales y CP-05 inyecta un fallo. La integración con el proveedor real sigue pendiente por falta de clave.
