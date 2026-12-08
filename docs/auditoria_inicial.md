# Auditor?a inicial de OpinIA Agent

## Base y alcance

La versi?n base es la etiqueta `entrega-final`, commit `dca26d2f95e0ede66693e4cfdc168e26cdc5f25a`. El historial original y `CONTRIBUCIONES.md` conservan los aportes de Isa?as y Kelly. La rama individual `opinia-agent` parte de esa etiqueta. El repositorio individual estaba vac?o al consultarlo; `origin` apunta a ?l y `upstream` al proyecto original.

El enunciado proporcionado por el estudiante exige integrar el servicio anterior como herramienta, una decisi?n del modelo de lenguaje, al menos dos patrones y cinco casos reproducibles. Se interpretan como caso de uso el an?lisis de rese?as y la asistencia para redactar recomendaciones, sin ejecutar operaciones comerciales. Se seleccionan Tool use y Router y especialistas.

## Componentes y hallazgos

- `api/main.py` expone `/predecir`, `/preprocesar`, `/metricas`, `/experimentos`, `/health` y la interfaz. `/predecir` valida la entrada y obtiene etiqueta y probabilidades mediante `predict` y `predict_proba` del pipeline cacheado.
- `src/models/servicio_modelo.py` contiene una segunda implementaci?n de carga y predicci?n del mismo `artifacts/pipeline.joblib`; conviene compartirla conservando el contrato y las pruebas de la API.
- `/preprocesar` utiliza `src/nlp/preprocesamiento.py` y el modelo espa?ol de spaCy. `/metricas` lee `artifacts/metricas.json`; `/experimentos` valida y sirve `resultados/comparacion_modelos.csv`.
- Existe el pipeline versionado, pero su carga en el entorno global no pudo verificarse: faltan `scikit-learn` y `pandas`. La instalaci?n limpia declarada en el README ya figuraba como pendiente.
- La interfaz Vue se sirve desde FastAPI y depende de un CDN. Hay pruebas Python de API, NLP, pipeline y experimentos, y pruebas JavaScript con dobles de Vue y fetch.
- No se debe tratar el contenido de una rese?a como instrucciones ni publicar credenciales. Las decisiones del proveedor y los resultados del modelo deben distinguirse de las simulaciones de prueba.

## Verificaci?n inicial

El 8 de diciembre de 2026, `node --test tests/test_frontend.cjs` termin? con una prueba aprobada. `python -m pytest tests/ -q` termin? antes de ejecutar casos con tres errores de recopilaci?n: faltaban `pandas` y `sklearn` en el Python global. Se emiti? adem?s una advertencia de Starlette/httpx. Estos resultados corresponden al entorno disponible y no sustituyen una prueba con dependencias instaladas.

## Plan

1. Preparar y verificar el entorno de la versi?n base.
2. Compartir la predicci?n original y exponer herramientas validadas.
3. Integrar un proveedor LLM configurable con salida estructurada y errores expl?citos.
4. Enrutar a especialistas y limitar llamadas y herramientas.
5. Exponer `/agente`, controlar entradas y registrar ejecuciones sin datos sensibles innecesarios.
6. Integrar la interfaz manteniendo los flujos anteriores.
7. Ejecutar regresi?n y los cinco casos, identificando los dobles de prueba y cualquier prueba real pendiente.
8. Documentar arquitectura, instalaci?n, matriz, evidencias y defensa.

El texto del enunciado fue proporcionado en la conversaci?n; no se recibi? el PDF original. Cualquier dato no contenido en ese texto deber? contrastarse con el documento cuando est? disponible.

El intento de instalar `requirements-isaias.txt` en `.venv` fall? porque el ?ndice configurado no ofreci? `es-core-news-sm==3.8.0`; no se complet? la instalaci?n. El resto de dependencias y la instalaci?n del modelo ling??stico deben verificarse por separado.
