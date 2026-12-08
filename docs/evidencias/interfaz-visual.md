# Revisión de interfaz en navegador

Fecha: 8 de diciembre de 2026. Aplicación local en `http://127.0.0.1:8000/`.

- Edge en escritorio: captura de la vista inicial a 1440 × 1000; el formulario, ejemplos y secciones se muestran correctamente. Evidencia: `interfaz-escritorio.png`.
- Chrome con emulación móvil: ancho CSS de 390 píxeles, alto 844; el ancho del documento fue 390 píxeles. La captura `interfaz-movil.png` muestra la vista inicial.
- En esa emulación se envió mediante la interfaz la reseña sintética «Analiza esta reseña: El producto llegó roto y no funciona». Se comprobó una respuesta del asistente con estado `ok`, predicción y panel de trazabilidad. El ancho del documento siguió siendo 390 píxeles después de la respuesta. Esta ejecución utilizó OpenAI y el pipeline reales.
- La prueba automatizada JavaScript utiliza API simulada y se registra por separado en `frontend-cierre.txt`.

La emulación no sustituye la revisión del estudiante en su dispositivo físico ni garantiza todas las resoluciones posibles.
