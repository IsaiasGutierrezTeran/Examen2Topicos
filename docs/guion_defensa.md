# Guion de defensa

**Antes de empezar:** iniciar el servidor con acceso autorizado al proveedor, abrir OpinIA Agent y comprobar que la conexión funciona. Preparar las dos solicitudes siguientes. Si no existe una ejecución real verificada, no se debe presentar como real.

**0–15 s.** «OpinIA Agent amplía mi clasificador de sentimientos para analizar reseñas y orientar la atención al cliente. Conserva el pipeline del primer parcial.»

**15–45 s.** Enviar: «Analiza esta reseña y dime cómo responder: El producto llegó roto y nadie respondió mi reclamo». Mostrar el sentimiento, las probabilidades y abrir la trazabilidad. «El router utiliza el LLM para seleccionar la ruta; la herramienta ejecuta el clasificador original y el especialista redacta una respuesta a partir del resultado.»

**45–65 s.** Enviar: «¿Cuál es el F1-score de tu modelo y qué significa?». Mostrar la ruta de métricas y su herramienta. «Esto demuestra Router y especialistas y Tool use con dos rutas en el mismo caso de uso.»

**65–75 s.** «Las llamadas están limitadas, se validan entradas y no se ejecutan operaciones comerciales reales». Dejar el tiempo restante para preguntas.

## Preguntas posibles

- **¿El LLM clasifica el sentimiento?** No. El pipeline entrenado hace la predicción y calcula las probabilidades; el LLM enruta y redacta.
- **¿Qué es Tool use?** El sistema ejecuta herramientas autorizadas con argumentos validados y utiliza sus resultados.
- **¿Por qué un router?** Separa análisis, atención, métricas, aclaración y solicitudes fuera del alcance.
- **¿Qué pasa si falla el modelo o proveedor?** Se devuelve un error controlado sin inventar una predicción.
- **¿Las probabilidades son certezas?** No; son estimaciones del clasificador.

## Alternativa sin conexión

Mostrar `docs/evidencias/escenarios_simulados.jsonl` y explicar que el proveedor está simulado: CP-01 utilizó el pipeline original, CP-02 las métricas y CP-05 un fallo inyectado. No afirmar que es una llamada real. Si ya existe una evidencia real obtenida previamente, mostrarla identificando su fecha y configuración sin exponer claves.
