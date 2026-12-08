# Evidencias

La matriz describe las pruebas automatizadas y sus limitaciones. Los registros reales de demostración con entradas sintéticas están en escenarios_reales.jsonl; no se incluyen credenciales ni datos personales. El registro de ejecución local se escribe por defecto en `logs/agente.jsonl` y se excluye de Git.

Los registros de `escenarios_simulados.jsonl` se generaron con proveedor simulado y entradas sintéticas. CP-01 ejecuta el pipeline real, CP-02 consulta métricas reales y CP-05 inyecta un fallo. No acreditan una llamada real al proveedor.

Se dispone de [escenarios reales](escenarios_reales.jsonl) con entradas sintéticas y OpenAI real. En CP-05 el fallo de la herramienta fue inyectado. Los registros anteriores con proveedor simulado se conservan por separado.
