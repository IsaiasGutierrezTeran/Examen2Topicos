# Verificación en entorno independiente

Fecha: 8 de diciembre de 2026. Sistema: Windows, Python 3.13.14. Se creó `.venv-auditoria` separado del entorno de desarrollo con `python -m venv .venv-auditoria`.

1. Se ejecutó `.\.venv-auditoria\Scripts\python.exe -m pip install -r requirements-isaias.txt` cuando el archivo aún no incluía `python-dotenv`; terminó correctamente, incluido `es-core-news-sm==3.8.0` desde la URL del proyecto.
2. Tras añadir `python-dotenv`, se repitió el mismo comando con el archivo actualizado y terminó correctamente. El entorno empezó vacío, pero la instalación se realizó en dos pasos, no en un único comando desde un clon nuevo.
3. `.\.venv-auditoria\Scripts\python.exe -m pytest tests/ -q -rs`: **53 aprobadas, 2 omitidas, 2 advertencias, 90.30 s**. Las omisiones requieren el modelo experimental aislado de Kelly.
4. Con `fastapi.testclient.TestClient` en ese entorno: GET `/health` 200, GET `/` 200, POST `/predecir` 200. Esta prueba no es una comprobación visual de navegador ni una llamada real al LLM.

Pendiente: repetir el procedimiento en un clon recién obtenido con el archivo de requisitos definitivo y verificar el proveedor OpenAI con credenciales autorizadas. La instalación en dos pasos no garantiza reproducibilidad en otra máquina o índice de paquetes.
