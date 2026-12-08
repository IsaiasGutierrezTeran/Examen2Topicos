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
