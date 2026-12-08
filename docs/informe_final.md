# Informe técnico: OpinIA Agent

**Autor del segundo parcial:** Isaías Gutierrez Teran. **Base:** OpinIA de Isaías y Kelly, etiqueta `entrega-final`, commit `dca26d2f95e0ede66693e4cfdc168e26cdc5f25a`.

## Problema y caso de uso

OpinIA Agent ayuda a interpretar reseñas de productos en español y preparar respuestas de atención al cliente. Recibe una solicitud y, para análisis o atención, una reseña. Devuelve una respuesta con ruta, herramientas, sentimiento y probabilidades originales; también permite consultar métricas. Las predicciones pueden equivocarse. El agente no ejecuta operaciones comerciales reales.

## Arquitectura y patrones

Vue envía la solicitud a FastAPI. El router pide una decisión estructurada al LLM y el orquestador valida la ruta y los argumentos. Análisis y atención ejecutan la herramienta de predicción con el pipeline original; métricas lee `artifacts/metricas.json`. Los especialistas usan instrucciones diferentes. Información incompleta y fuera de alcance terminan sin herramienta. Los diagramas están en [arquitectura_agente.md](arquitectura_agente.md).

**Tool use** conecta las decisiones con funciones autorizadas y resultados estructurados, reutilizando el clasificador y sus probabilidades. **Router y especialistas** separa las intenciones y la redacción de análisis, atención y métricas. Ambos participan en el mismo caso de uso.

## Seguridad y fallos

Se validan mensajes, historial, rutas y argumentos; cada solicitud se limita a dos llamadas al LLM y una herramienta. Las reseñas se tratan como datos y las herramientas están en una lista cerrada. Los errores de proveedor y herramienta producen respuestas controladas. Los registros omiten el texto y almacenan hashes, ruta, resultado y estado; un hash no garantiza anonimato. Las instrucciones al modelo no eliminan por completo el riesgo de respuestas incorrectas o inyección.

## Pruebas y limitaciones

El 8 de diciembre de 2026 se verificaron los cinco escenarios con OpenAI real: predicción, métricas, aclaración y continuación, fuera de alcance y fallo controlado. En CP-05 solo el fallo de la herramienta fue inyectado; el LLM fue real. La [matriz](matriz_pruebas.md) y el [registro real](evidencias/escenarios_reales.jsonl) contienen entradas y resultados. El flujo de CP-01 utilizó la clasificación original y generó recomendaciones. Las salidas del LLM pueden variar.

La regresión final registró 63 pruebas Python aprobadas y 2 omitidas, además de la prueba JavaScript aprobada. Las omisiones requieren un artefacto experimental aislado de Kelly, ajeno al pipeline productivo. La prueba JavaScript usa dobles; la revisión visual separada se documenta en evidencias/interfaz-visual.md. La instalación se comprobó también en una sola ejecución desde un clon local limpio: pasaron 63 pruebas y el servidor respondió. No garantiza el resultado en otros entornos; véase evidencias/clon-limpio.md.

## Conclusión y uso de IA

El agente integra el modelo del primer parcial con decisiones reales del LLM, conserva las herramientas verificables y gestiona los escenarios exigidos. La disponibilidad del proveedor, el acceso al modelo y la exactitud de sus respuestas no están garantizados. La defensa debe mostrar las ejecuciones reales o identificar explícitamente las simulaciones si falla la conexión.

Se utilizó Codex como asistente para auditoría, programación, pruebas y documentación. El estudiante debe revisar y explicar personalmente el trabajo y sus resultados.
