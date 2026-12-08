# Matriz de pruebas

Ejecución local del 8 de diciembre de 2026: `python -m pytest tests/test_agente.py -q`. El proveedor se sustituye por un doble en los cinco casos. La predicción de CP-01 también se simula; CP-02 lee las métricas reales. Las pruebas no acreditan una llamada a un proveedor externo.

| Caso | Entrada sintética | Esperado | Observado | Evidencia y estado |
|---|---|---|---|---|
| CP-01 | Producto roto | Ruta de análisis y predicción | Resultado simulado y dos llamadas simuladas | `tests/test_agente.py::test_cp01_prediccion_simulada`; aprobada como simulación; integración real pendiente |
| CP-02 | Consulta de métricas | Ruta diferente y métricas reales | Coinciden con `artifacts/metricas.json` | `test_cp02_metricas_reales`; aprobada con router simulado |
| CP-03 | Solicitud incompleta | Pedir reseña | Ruta información, sin herramienta | `test_cp03_solicitud_incompleta`; aprobada con router simulado |
| CP-04 | Solicitud fuera de alcance | Rechazar sin herramienta | Ruta fuera de alcance, sin herramienta | `test_cp04_fuera_de_alcance`; aprobada con router simulado |
| CP-05 | Análisis con fallo de herramienta | Error comprensible | Error controlado registrado, una llamada simulada | `test_cp05_fallo_controlado`; aprobada con fallo inyectado |

Cada prueba captura el registro de ejecución en memoria para comprobar estado, ruta y llamadas según el caso; no constituye un registro persistente de una demostración real. Deben guardarse registros JSONL de entradas sintéticas tras configurar el proveedor y repetir los escenarios, incluido el modelo real. Las salidas pueden variar entre ejecuciones.

## Evidencia adicional

En `docs/evidencias/escenarios_simulados.jsonl` están las entradas sintéticas, las respuestas y los registros de los cinco casos. El proveedor es simulado en todos ellos; CP-01 ejecutó el pipeline original y CP-02 consultó las métricas originales. `test_cp01_pipeline_real_con_router_simulado` compara el resultado con la herramienta real. La integración con proveedor real permanece pendiente. El conjunto del agente registró 9 pruebas aprobadas en `.venv`; la regresión anterior registró 43 aprobadas y 2 omitidas, antes de añadir la prueba adicional.
