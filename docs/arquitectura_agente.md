# Arquitectura de OpinIA Agent

El agente amplía OpinIA sobre `entrega-final` (`dca26d2`). El cliente envía un mensaje y hasta seis turnos anteriores a `POST /agente`. El router consulta al proveedor con una salida estructurada validada. Según la ruta, solicita información, rechaza el pedido o ejecuta una herramienta de una lista cerrada. Un especialista genera la respuesta a partir del resultado verificable.

```mermaid
flowchart LR
    U[Usuario] --> V[Interfaz Vue]
    V --> A[POST /agente]
    A --> R[Router LLM]
    R -->|análisis o atención| P[predecir_sentimiento]
    P --> M[Pipeline original]
    R -->|métricas| T[consultar_metricas]
    T --> J[metricas.json]
    M --> S[Especialista LLM]
    J --> S
    R -->|información o fuera de alcance| V
    S --> V
    A --> L[Auditoría JSONL]
```

**Tool use:** `src/agente/tools.py` valida argumentos y restringe los nombres a predicción y métricas. La predicción utiliza `src/models/servicio_modelo.py`, el pipeline original y sus probabilidades. El endpoint anterior comparte esa función.

**Router y especialistas:** `src/agente/router.py` pide una decisión estructurada real al proveedor y define instrucciones separadas para análisis, atención y métricas. El orquestador verifica que la reseña extraída aparezca en una entrada del usuario y limita el flujo a una herramienta y dos llamadas LLM. El proveedor es sustituible para pruebas.

Las reseñas y resultados se tratan como datos no confiables. El agente no ejecuta pagos, devoluciones, comandos ni mensajes. Se validan longitudes; el tiempo límite del proveedor es configurable. Ninguna defensa por instrucciones elimina por completo el riesgo de inyección. Las claves se mantienen en variables del servidor. El registro local omite texto y guarda hash de entrada y reseña, resultados de herramientas, ruta, estado, errores y duración. Las respuestas LLM pueden variar y las reseñas se envían al proveedor configurado. Las pruebas con dobles se identifican como simulaciones; no demuestran conectividad real.
