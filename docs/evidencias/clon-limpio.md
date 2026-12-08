# Instalación desde clon limpio

Fecha: 8 de diciembre de 2026. Sistema Windows, Python 3.13.14 y Node 24.9.0. Se clonó localmente el repositorio en un directorio temporal independiente, desde la rama `opinia-agent`, commit `f585ff3`; los commits posteriores hasta el registro de esta evidencia modifican solo documentación.

En el clon, sin copiar `.env` ni el entorno de desarrollo, se ejecutaron en orden:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-isaias.txt
.\.venv\Scripts\python.exe -m pytest tests/ -q -rs
node --test tests/test_frontend.cjs
.\.venv\Scripts\python.exe -m uvicorn api.main:app --host 127.0.0.1 --port 8001
```

La instalación terminó correctamente en un solo paso. Python registró 63 pruebas aprobadas, 2 omitidas y 2 advertencias; las omisiones corresponden al pipeline experimental aislado. La prueba JavaScript pasó. Se inició el servidor del clon en el puerto 8001: `/health` respondió activo, `/` respondió HTTP 200 y `/predecir` clasificó una reseña sintética como negativa. Después se detuvo el servidor de prueba.

El clon se obtuvo del repositorio local, no de GitHub. La ejecución se realizó en esta misma máquina con acceso a internet y a la caché de paquetes, por lo que no garantiza instalación en todos los sistemas ni reemplaza la comprobación de acceso de otra persona al repositorio publicado. Las pruebas del clon no realizaron llamadas a OpenAI.
