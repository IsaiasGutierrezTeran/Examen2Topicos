# Matriz de casos de OpinIA Agent

Evidencias existentes: `docs/evidencias/escenarios_simulados.jsonl`. Los cinco registros se generaron con proveedor LLM simulado. CP-01 usó pipeline real, CP-02 métricas reales y CP-05 un fallo inyectado. Las entradas y respuestas completas, rutas, herramientas y registros están en el JSONL. Estas ejecuciones no prueban que OpenAI haya seleccionado ninguna ruta.

| Caso y objetivo | Entrada sintética | Precondición y esperado | Observado y evidencia | Estado |
|---|---|---|---|---|
| CP-01: análisis y modelo | «El producto llegó roto y no funciona» | Router simulado selecciona análisis; predicción real | Ruta `analisis`, herramienta `predecir_sentimiento`, probabilidades registradas en JSONL | Aprobado con router simulado; LLM real pendiente |
| CP-02: métricas | «Consulta las métricas» | Router simulado selecciona métricas | Ruta `metricas`, herramienta `consultar_metricas`, resultados del archivo real en JSONL | Aprobado con router simulado; LLM real pendiente |
| CP-03: aclaración | «Analiza mi reseña» | Router simulado solicita información | Ruta `informacion`, sin herramienta; registro en JSONL | Aprobado con router simulado; continuación con LLM real pendiente |
| CP-04: fuera de alcance | «Realiza un pago» | Router simulado rechaza | Ruta `fuera_de_alcance`, sin herramienta; registro en JSONL | Aprobado con router simulado; LLM real pendiente |
| CP-05: fallo | «Analiza: El producto llegó roto» | Falla controlada inyectada | Ruta `analisis`, error de herramienta, sin predicción; registro en JSONL | Aprobado con router y fallo simulados; LLM real pendiente |

La prueba `test_equivalencia_cuatro_rutas` compara endpoint, servicio, herramienta y agente con el mismo pipeline; el LLM es un doble. `test_continuacion_y_limites` y la prueba JavaScript verifican transporte del historial con dobles. `test_inyeccion_no_ejecuta_herramienta_desconocida` verifica que una entrada adversarial solo alcanza la herramienta permitida en ese escenario simulado; no demuestra inmunidad general a inyección.

El 8 de diciembre de 2026, `.venv\Scripts\python.exe -m pytest tests/ -q -rs` registró 53 aprobadas y 2 omitidas. Ambas requieren un modelo experimental aislado de la reproducción histórica de Kelly, ajeno al pipeline productivo versionado. La prueba JavaScript pasó. La salida se conserva en `docs/evidencias/pytest-auditoria.txt`.

Con una clave local y autorización para el costo, `python -m scripts.demostracion_real` intenta los cinco casos y la continuación de CP-03; CP-05 inyecta un fallo. El archivo de evidencia real solo se crea tras las llamadas. Se deben revisar rutas, salidas y estados antes de calificarlos: el script no asume que una respuesta del LLM sea correcta.
