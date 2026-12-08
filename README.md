# OpinIA Agent

OpinIA Agent amplía OpinIA, aplicación de análisis de sentimientos de reseñas en español. Isaías Gutierrez Teran desarrolla el segundo parcial; OpinIA fue creado por Isaías y Kelly Mendoza. Base: [Proyecto_Topicos](https://github.com/IsaiasGutierrezTeran/Proyecto_Topicos), etiqueta `entrega-final`, commit `dca26d2f95e0ede66693e4cfdc168e26cdc5f25a`. El historial original se conserva.

El agente enruta solicitudes mediante un LLM, consulta el pipeline original o las métricas y propone respuestas de atención al cliente. Implementa Tool use y Router y especialistas. No realiza pagos, devoluciones ni envía mensajes. [Arquitectura y diagramas](docs/arquitectura_agente.md); [informe](docs/informe_final.md); [auditoría](docs/auditoria_final.md).

## Requisitos

Windows, PowerShell, Python 3.13 y conexión a internet para instalar dependencias y cargar Vue desde CDN. Para usar el agente se requiere acceso autorizado a la API de OpenAI, un modelo disponible en la cuenta y crédito. La clasificación original no requiere clave. Las reseñas enviadas al agente se transmiten al proveedor; usa datos sintéticos y evita información sensible.

## Instalación y ejecución

```powershell
git clone https://github.com/IsaiasGutierrezTeran/Examen2Topicos.git
cd Examen2Topicos
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-isaias.txt
Copy-Item .env.example .env
notepad .env
.\.venv\Scripts\python.exe -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

En `.env`, completa `OPENAI_API_KEY` localmente; no compartas la clave ni la subas a Git. `OPENAI_MODEL` se puede cambiar a un modelo disponible que admita Responses y Structured Outputs; `AGENTE_TIMEOUT` es el límite por llamada en segundos. El backend carga `.env` al crear el proveedor, sin reemplazar variables existentes. Tras cambiar la configuración, reinicia el servidor. La plantilla usa `gpt-6-luna`; el acceso concreto depende de la cuenta. La API se usa por HTTP mediante `httpx`, sin SDK de OpenAI.

Abre http://127.0.0.1:8000/ para usar Vue y http://127.0.0.1:8000/docs para probar endpoints. `/predecir`, `/preprocesar`, `/metricas` y `/experimentos` mantienen los servicios anteriores. El endpoint `/agente` recibe `mensaje` y un historial opcional de hasta seis mensajes; devuelve ID, estado, ruta, respuesta, resultados, contadores y errores controlados.

Las instrucciones de instalación se están comprobando con un entorno independiente; consulta [auditoría](docs/auditoria_final.md) para el resultado y límites concretos. El pipeline serializado proviene del repositorio original; no cargues archivos Joblib de fuentes no confiables.

## Pruebas y demostración

```powershell
.\.venv\Scripts\python.exe -m pytest tests/ -q -rs
node --test tests/test_frontend.cjs
.\.venv\Scripts\python.exe -m scripts.demostracion_real
```

El último comando realiza llamadas reales con costo y requiere `.env` configurado. Usa entradas sintéticas y escribe `docs/evidencias/escenarios_reales.jsonl` solo tras completar las llamadas. CP-05 inyecta un fallo en la herramienta. Revisa las rutas y resultados antes de marcar los casos aprobados. El archivo no se sobrescribe. Los registros de ejecución del servidor se guardan en `logs/agente.jsonl`, excluido de Git; no guardan el texto original, pero los hashes no garantizan anonimato para entradas fáciles de adivinar.

Ejemplos: «Analiza esta reseña: el producto llegó roto», «¿Cuál es el F1-score del modelo?» y «Analiza mi reseña». La [matriz de pruebas](docs/matriz_pruebas.md) y `docs/evidencias/` distinguen las simulaciones de las pruebas reales. El [guion de defensa](docs/guion_defensa.md) contempla una demostración de 60–75 segundos.

## Diagnóstico

Si aparece «servicio de lenguaje no disponible», verifica la clave y acceso al modelo sin compartir secretos, la conexión y el tiempo límite. Si falla el modelo, instala las versiones declaradas y el paquete español de spaCy, y comprueba `artifacts/pipeline.joblib`. Si no carga Vue, comprueba el acceso al CDN. Los cinco casos cuentan con evidencia real; las pruebas con dobles se identifican por separado.

Se utilizó Codex como asistente en auditoría, programación, pruebas y documentación. El estudiante debe revisar y poder explicar el trabajo y sus resultados.

La instalación también se ensayó en un entorno independiente inicialmente vacío en dos pasos; la regresión y tres endpoints respondieron correctamente. Posteriormente se comprobó también desde un clon local limpio con el archivo de requisitos definitivo. Véase [evidencia del entorno](docs/evidencias/entorno-independiente.md).

### Diagnóstico del proveedor

El archivo debe estar en `C:\proycto2topicos\.env` para esta instalación local. Edítalo con `notepad .env`: asigna una clave API válida a `OPENAI_API_KEY` y un modelo accesible a `OPENAI_MODEL`. No compartas la clave ni la añadas a Git. Si existen variables del mismo nombre en el entorno del servidor, tienen prioridad sobre `.env`; reinicia el servidor después de cambiar la configuración. Comprueba que la cuenta tenga acceso al modelo y créditos si el proveedor lo requiere.

El panel de trazabilidad distingue `clave_no_configurada`, `configuracion_invalida`, `autenticacion` (HTTP 401), `permisos` (403), `modelo_no_disponible` (404), `cuota_o_saldo` (429 con código de cuota reconocido), `limite_solicitudes` (otros 429), `solicitud_invalida` (400), `proveedor_error` (5xx), `tiempo_agotado`, `conexion` y `respuesta_invalida`. Un HTTP 400 no identifica por sí solo si el problema es el esquema o algún otro argumento. Los registros incluyen solo la categoría y el estado HTTP, no la clave ni el mensaje del proveedor. El servicio utiliza `httpx` directamente, no el SDK de OpenAI.

En la prueba controlada del 8 de diciembre de 2026, OpenAI respondió HTTP 401 `invalid_api_key`; por tanto, la clave de ese momento fue rechazada. Esa respuesta no permite concluir nada sobre el saldo ni el acceso al modelo. Se sustituyó la clave posteriormente y la prueba real de los cinco casos se completó correctamente; el valor de la clave no se registra.

## Resultados de cierre

Los cinco casos se ejecutaron con OpenAI real y entradas sintéticas; CP-05 usa un fallo de herramienta inyectado. Consulta la [matriz de resultados](docs/matriz_pruebas.md) y [registros reales](docs/evidencias/escenarios_reales.jsonl). La regresión final obtuvo 63 pruebas Python aprobadas, 2 omitidas y una prueba JavaScript aprobada. La instalación desde un clon local limpio se verificó en esta máquina; los detalles figuran más abajo.

La revisión visual incluyó la vista inicial en escritorio y móvil emulado, y un envío real con respuesta, predicción y trazabilidad en móvil. Véase [evidencia visual](docs/evidencias/interfaz-visual.md).

La instalación desde un clon local limpio se verificó en una sola ejecución; las pruebas y el servidor del clon funcionaron. Consulta [clon limpio](docs/evidencias/clon-limpio.md) para las condiciones y límites.
