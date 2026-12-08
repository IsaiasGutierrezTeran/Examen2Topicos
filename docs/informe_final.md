# Informe final: OpinIA Agent

**Autor:** Isaías Gutierrez Teran. **Base:** OpinIA, primer parcial, etiqueta `entrega-final`, commit `dca26d2f95e0ede66693e4cfdc168e26cdc5f25a`. Se conservan en Git los aportes originales de Isaías y Kelly.

El sistema ayuda a interpretar reseñas de productos en español y orientar respuestas de atención al cliente. La entrada es una solicitud y, cuando corresponde, una reseña; la salida incluye ruta, respuesta, herramientas, sentimiento y probabilidades del clasificador. Las acciones comerciales reales están fuera del alcance.

La [arquitectura y el diagrama](arquitectura_agente.md) explican Tool use y Router y especialistas. El primero utiliza el pipeline TF-IDF y clasificador original, mientras el segundo emplea el LLM para decidir la ruta y especialistas para responder. Los controles incluyen validación, herramientas autorizadas, dos llamadas como máximo al proveedor, una herramienta por solicitud, tiempo límite y errores controlados. Las reseñas se tratan como datos no confiables y el registro no almacena el texto de entrada.

La [matriz](matriz_pruebas.md) distingue pruebas simuladas y datos reales. La prueba con proveedor LLM real y las evidencias completas de la defensa requieren una clave configurada; no se consideran aprobadas sin ejecutarlas. El modelo de lenguaje puede producir respuestas diferentes entre ejecuciones y no garantiza exactitud.

**Defensa sugerida:** presentar el caso de uso, analizar una reseña sintética mostrando las probabilidades y la traza, consultar métricas y explicar cómo el router y las herramientas participan. Reservar tiempo para preguntas dentro del límite de dos minutos.

**Uso de asistentes de IA:** se utilizó Codex para auditoría, implementación, pruebas y documentación. El autor debe revisar, comprender y defender el trabajo y sus resultados.
