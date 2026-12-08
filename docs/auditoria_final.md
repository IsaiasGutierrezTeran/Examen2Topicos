# Auditoría final de OpinIA Agent

## Línea base de la auditoría

Auditoría iniciada sobre `opinia-agent`, HEAD `af74227`, árbol limpio. `entrega-final^{}` apunta a `dca26d2f95e0ede66693e4cfdc168e26cdc5f25a`, antecesor de HEAD. Git conserva commits de Isaías y Kelly y los remotos `origin` (individual) y `upstream` (original). El repositorio individual ya fue publicado en la conversación anterior; el nuevo encargo prohíbe publicar cambios adicionales sin autorización.

La revisión usa el texto completo del enunciado proporcionado por el estudiante en esta conversación; no se dispone del PDF original para contrastarlo visualmente. Python 3.13.14, Node 24.9.0, `.venv` y `artifacts/pipeline.joblib` están presentes. La existencia de un archivo no prueba por sí sola que pueda cargarse.

## Matriz inicial

| Requisito | Estado inicial | Componente y evidencia | Problema o corrección | Prioridad |
|---|---|---|---|---|
| Reutilizar predicción original | Parcial | `api/main.py`, `servicio_modelo.py`, `tools.py`; pruebas previas | Comparar los cuatro recorridos; cargas duplicadas y errores de carga | Alta |
| Decisión real del LLM | No verificable | `llm.py`, `router.py`; sin clave | Probar proveedor real cuando exista configuración; revisar contrato | Alta |
| Tool use y router/especialistas | Parcial | `router.py`, `orchestrator.py`, `tools.py` | Verificar decisiones, herramientas, límites y respuestas | Alta |
| Validación y seguridad | Parcial | `schemas.py`, `tools.py`, `orchestrator.py` | Ampliar pruebas de fallos, inyección y entradas | Alta |
| Registro reproducible | Parcial | `orchestrator.registrar` | Incluir modalidad, contador de herramientas y metadatos en traza | Alta |
| Integración web | Parcial | `frontend/index.html` | Trazabilidad incompleta, continuación y errores sin cobertura específica | Alta |
| Cinco casos | Parcial | `tests/test_agente.py`, `docs/evidencias/escenarios_simulados.jsonl` | Proveedor simulado; falta ejecución real y continuación CP-03 | Alta |
| Instalación limpia | Parcial | `requirements-isaias.txt`, README | Preparar entorno independiente y comprobar instrucciones | Alta |
| Configuración de credenciales | Parcial | `.env.example`, `.gitignore` | `.env` no se carga automáticamente; documentar configuración segura | Alta |
| Informe, diagramas y defensa | Parcial | `docs/` | Comparar documentos con implementación y actualizar | Media |
| Historial y repositorio | Completo para ascendencia local | `git merge-base`, etiqueta y autores | Revisar secretos; no reescribir historial ni publicar sin autorización | Alta |
| Auditoría independiente | Pendiente | No existe paquete | Preparar fuente y evidencia sanitizada fuera del repositorio | Media |

Los resultados anteriores (43 aprobadas, 2 omitidas) son históricos; esta auditoría debe repetir las pruebas antes de confirmar el estado actual.

## Verificaciones y correcciones de esta auditoría

- La consulta oficial identifica `gpt-4o-mini` como descontinuado. Se cambió la plantilla a `gpt-6-luna`, con Responses y Structured Outputs según la documentación oficial; su acceso y funcionamiento con la cuenta no se han verificado. El proveedor usa HTTP (`httpx`), no el SDK de OpenAI. Fuentes: https://developers.openai.com/api/docs/models/gpt-4o-mini y https://developers.openai.com/api/docs/models/gpt-6-luna y https://developers.openai.com/api/docs/guides/structured-outputs.
- Se añadió lectura local de `.env` con `python-dotenv`, sin sobrescribir variables existentes; la clave sigue excluida de Git. Se valida estado completado del proveedor y se devuelve error controlado ante una respuesta inválida.
- Se añadieron ID, contadores y error al panel y modalidad de herramienta al registro; se corrigió el mensaje del frontend y se añadieron pruebas de historial, envío duplicado y fallo de red.
- `test_equivalencia_cuatro_rutas` comparó la misma reseña a través de endpoint, servicio, herramienta y agente con router simulado; los resultados coincidieron. Se comprobaron clases y probabilidades. Se añadieron pruebas de límites, inyección con doble, fallo y recuperación, y formato del proveedor con HTTP simulado.
- La regresión en `.venv` produjo 53 aprobadas y 2 omitidas, con dos advertencias. Las omisiones requieren reproducir un pipeline experimental aislado del primer parcial; no son necesarias para cargar el pipeline productivo, pero siguen sin verificarse. `node --test tests/test_frontend.cjs` pasó.
- Una búsqueda por patrones de claves OpenAI, GitHub, AWS y cabeceras de claves privadas no encontró coincidencias en archivos de texto versionados ni parches históricos. Esta búsqueda es parcial, no analiza semántica ni garantiza ausencia de secretos en binarios. Por eso no se certifica todo el historial como seguro para un bundle compartible.
- En esta etapa inicial no se había ejecutado una llamada real a OpenAI porque no había clave configurada. `scripts/demostracion_real.py` está preparado para ejecutarse localmente después de configurar `.env` y autorizar el costo. El cierre posterior registra las ejecuciones reales sin inventar resultados.

## Matriz provisional anterior a la prueba real

| Requisito | Estado | Archivo / evidencia | Pendiente |
|---|---|---|---|
| Caso de uso y acceso web | COMPLETO para implementación y pruebas con dobles | frontend, endpoint y pruebas JS | Prueba visual y con LLM real |
| Pipeline original y probabilidades | COMPLETO para entorno probado | `test_equivalencia_cuatro_rutas` | No supone exactitud garantizada del clasificador |
| Decisión de LLM durante ejecución | PARCIAL | `llm.py`, `router.py`; HTTP simulado | Verificar cuenta, salida y rutas con OpenAI real |
| Tool use y router/especialistas | PARCIAL | `router.py`, `orchestrator.py`, matriz | Demostración integral con LLM real |
| Validaciones y registro | PARCIAL | esquemas, pruebas y JSONL | Comprobar registros con ejecución real; hash no es anonimización |
| Cinco escenarios | PARCIAL | `matriz_pruebas.md`, JSONL sintético | Rutas reales y continuación CP-03 con proveedor real |
| Instalación limpia | PARCIAL | entorno independiente y pruebas verificadas en dos pasos | Repetir desde clon nuevo con archivo definitivo |
| Informe, diagrama y defensa | COMPLETO como documentación | informe, arquitectura y guion | Ensayar defensa real |
| Historial y etiqueta | COMPLETO para ascendencia local | `git merge-base`, `git rev-parse` | Auditoría de secretos no exhaustiva |
| Seguridad para publicación | NO VERIFICABLE | búsqueda de patrones parcial | Revisión humana de datos, secretos y binarios |

## Entorno independiente

Se creó `.venv-auditoria` vacío y se instalaron las dependencias desde el archivo del proyecto en dos etapas, porque se añadió `python-dotenv` durante la auditoría. En ese entorno la regresión terminó con 53 aprobadas y 2 omitidas, y `TestClient` obtuvo 200 en `/health`, `/` y `/predecir`. Detalles y comandos: [entorno-independiente.md](evidencias/entorno-independiente.md). En ese momento no se había ensayado un clon nuevo con el archivo definitivo; la comprobación posterior se documenta en la sección de instalación final.

## Cierre de pruebas reales

El 8 de diciembre de 2026, los cinco casos se ejecutaron con OpenAI real y entradas sintéticas. CP-01 y la continuación de CP-03 usaron el pipeline original; CP-02 consultó métricas reales; CP-03 y CP-04 no ejecutaron herramientas; CP-05 inyectó únicamente el fallo de la herramienta. La [matriz actualizada](matriz_pruebas.md) y [registros reales](evidencias/escenarios_reales.jsonl) sustituyen las menciones anteriores que indicaban que faltaba la llamada real. El clasificador respondió normalmente después de CP-05. La regresión final fue de 63 aprobadas y 2 omitidas. La comprobación visual y la instalación desde un clon local limpio se documentan en las secciones posteriores.

La interfaz se comprobó visualmente en escritorio y móvil emulado; en móvil se realizó además una solicitud real con predicción y trazabilidad. [Evidencia](evidencias/interfaz-visual.md). La instalación posterior desde un clon local limpio se describe al final de este documento.

## Matriz actual de cierre

| Requisito | Estado | Evidencia y límite |
|---|---|---|
| Caso de uso e integración web | Completo para el entorno probado | Endpoint y frontend; `evidencias/interfaz-visual.md` registra escritorio y móvil emulado |
| Predicción original y probabilidades | Completo para el entorno probado | CP-01 y continuación de CP-03 en `evidencias/escenarios_reales.jsonl` |
| Decisión de LLM y patrones | Completo para los escenarios probados | Rutas seleccionadas por OpenAI real, herramientas y especialistas registrados en la matriz |
| Validaciones y control de errores | Completo para los casos probados | 63 pruebas aprobadas, error inyectado en CP-05 y recuperación del clasificador |
| Cinco casos | Completo con límites declarados | LLM real en todos; el fallo de herramienta de CP-05 es inyectado |
| Instalación desde clon local limpio | Completo para el entorno probado | Instalación, 63 pruebas y servidor verificados; límites en evidencias/clon-limpio.md |
| Documentación y defensa | Completo como material | Informe, diagramas y guion; falta ensayo personal del estudiante |
| Historial original | Completo para ascendencia local | Etiqueta y commit base conservados |
| Seguridad para publicar | Revisión parcial | `.env` excluido y búsqueda de patrones sin coincidencias; no garantiza ausencia de datos sensibles en binarios |

## Instalación final desde clon independiente

La instalación en una sola ejecución desde un clon local limpio se completó correctamente. El clon registró 63 pruebas aprobadas, 2 omitidas y la prueba JavaScript aprobada; el servidor del clon respondió en `/health`, `/` y `/predecir`. Los comandos y límites de la comprobación constan en [clon-limpio.md](evidencias/clon-limpio.md). El clon se creó en esta máquina desde el repositorio local y no garantiza el resultado en otros entornos.
