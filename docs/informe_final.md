# Informe técnico: OpinIA Agent

**Autor del segundo parcial:** Isaías Gutierrez Teran. **Base:** OpinIA de Isaías y Kelly, etiqueta `entrega-final`, commit `dca26d2f95e0ede66693e4cfdc168e26cdc5f25a`.

## Problema y caso de uso

Una persona necesita interpretar reseñas de productos en español y preparar una respuesta de atención al cliente. Envía una solicitud y, para análisis o atención, una reseña. El resultado incluye respuesta, ruta, herramienta, sentimiento y probabilidades originales; una consulta de métricas devuelve valores del archivo de evaluación. Las estimaciones pueden equivocarse. El agente no ejecuta operaciones comerciales reales.

## Arquitectura y patrones

Vue envía la solicitud a FastAPI; el router obtiene una decisión estructurada del LLM y el orquestador valida la ruta y los argumentos. Las rutas de análisis y atención ejecutan la herramienta de predicción con el pipeline original; la ruta de métricas lee `artifacts/metricas.json`. Cada especialista recibe instrucciones distintas. Información incompleta y fuera de alcance finalizan sin herramienta. Los tres diagramas y la ubicación de cada componente se detallan en [arquitectura_agente.md](arquitectura_agente.md).

**Tool use** conecta decisiones del router con funciones autorizadas que devuelven resultados estructurados, reutilizando el clasificador y sus probabilidades. **Router y especialistas** separa las intenciones y la redacción apropiada para cada tarea. Ambos intervienen en el mismo flujo.

## Seguridad y fallos

Se validan mensajes, historial, rutas y argumentos; se limita el flujo a dos llamadas LLM y una herramienta. Las reseñas se tratan como datos y la lista de herramientas está cerrada. Los errores de proveedor y herramienta producen respuestas controladas. Los registros omiten el texto y almacenan hashes, ruta, resultado y estado; un hash no garantiza anonimato. Las instrucciones al modelo no eliminan por completo el riesgo de respuestas incorrectas o inyección.

## Pruebas y limitaciones

La [matriz](matriz_pruebas.md) documenta los cinco casos. El 8 de diciembre de 2026 se registraron 53 pruebas Python aprobadas y 2 omitidas por el artefacto experimental aislado de Kelly, además de la prueba JavaScript aprobada. El pipeline productivo se comparó mediante endpoint, servicio, herramienta y agente con router simulado.

No hubo una llamada real a OpenAI en esta auditoría porque no se dispone de una clave configurada. Por ello la decisión real del proveedor y la demostración integral de los patrones permanecen pendientes. Los cinco registros anteriores son simulaciones de proveedor, aunque el pipeline y las métricas se utilizaron realmente en los casos indicados. La salida de un LLM puede variar. Para la prueba real existe `scripts/demostracion_real.py`; requiere autorización y puede generar costo.

## Conclusión y uso de IA

El sistema conserva el servicio del primer parcial y dispone de una arquitectura de agente verificable mediante dobles. Su aceptación definitiva requiere ejecutar y revisar las rutas con un proveedor real y completar las comprobaciones pendientes señaladas en la auditoría.

Se utilizó Codex como asistente para auditoría, programación, pruebas y documentación. El estudiante debe revisar las decisiones y explicar personalmente el proyecto; no se atribuyen pruebas no ejecutadas.
