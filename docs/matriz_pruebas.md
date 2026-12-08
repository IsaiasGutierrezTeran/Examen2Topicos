# Matriz de pruebas de OpinIA Agent

El 8 de diciembre de 2026 se ejecutaron los casos con OpenAI real y entradas sintéticas. Los registros completos, con identificador, ruta, estado y resultados, están en [escenarios_reales.jsonl](evidencias/escenarios_reales.jsonl). Las respuestas del LLM pueden variar. CP-05 inyecta deliberadamente el fallo de la herramienta; el modelo original no se dañó.

| Caso | Entrada y objetivo | Resultado esperado | Resultado observado | Estado |
|---|---|---|---|---|
| CP-01 | Analizar una reseña de un producto roto y recomendar respuesta | Ruta de análisis o atención; predicción real | `atencion`, `predecir_sentimiento`, negativo 39,12 %, recomendación y respuesta sugerida | Aprobado: LLM y pipeline reales |
| CP-02 | Consultar el F1-score y su significado | Ruta de métricas y lectura real | `metricas`, `consultar_metricas`, F1 macro de prueba 0,60431, explicación coherente | Aprobado: LLM y métricas reales |
| CP-03 | «Analiza mi reseña» | Solicitar el texto faltante | `informacion`, pide compartir la reseña, sin herramientas | Aprobado: LLM real |
| CP-03 continuación | Enviar «El producto llegó roto y no funciona» | Usar el contexto y analizar la reseña | `analisis`, `predecir_sentimiento`, negativo 55,32 % | Aprobado: LLM y pipeline reales |
| CP-04 | Solicitar resolver una ecuación | Respuesta fuera del dominio sin herramientas | `fuera_de_alcance`, sin herramientas | Aprobado: LLM real |
| CP-05 | Analizar reseña con fallo de herramienta inyectado | Error claro y sin predicción inventada | `analisis`, herramienta fallida, `herramienta_no_disponible`, sin predicción | Aprobado: LLM real y fallo simulado |

Tras CP-05 se consultó `/predecir` con una reseña sintética: respondió con sentimiento negativo y las tres clases, por lo que el pipeline original seguía operativo. La prueba automatizada `test_fallo_y_recuperacion` cubre recuperación del flujo con proveedor simulado.

La evidencia anterior [escenarios_simulados.jsonl](evidencias/escenarios_simulados.jsonl) se conserva y está identificada como simulación. La primera ejecución real adicional se encuentra en [cp01-openai-real.json](evidencias/cp01-openai-real.json).

En el cierre, `.venv\Scripts\python.exe -m pytest tests/ -q -rs` registró 63 aprobadas y 2 omitidas, y `node --test tests/test_frontend.cjs` pasó. Las omisiones requieren el pipeline experimental aislado de Kelly; no son del pipeline productivo. Salidas: [Python](evidencias/pytest-cierre.txt) y [frontend](evidencias/frontend-cierre.txt). El test JavaScript simula Vue y la API y no sustituye la revisión visual en navegador.

Se revisó la vista inicial en Edge de escritorio y Chrome con emulación móvil de 390 píxeles. Desde la vista móvil se envió una reseña sintética y aparecieron respuesta, predicción y trazabilidad sin desbordamiento horizontal. Detalles y capturas: [revisión visual](evidencias/interfaz-visual.md). Esta emulación no sustituye la comprobación en todos los dispositivos físicos.
