# Arquitectura de OpinIA Agent

El cliente Vue llama a FastAPI. La ruta `/agente` valida la solicitud, consulta al router LLM, ejecuta como máximo una herramienta autorizada y, cuando corresponde, solicita una respuesta al especialista. El pipeline original y `metricas.json` son fuentes verificables. No se ejecutan operaciones comerciales reales.

## Arquitectura general

```mermaid
flowchart LR
 U[Usuario] --> V[Frontend Vue]
 V --> API[FastAPI /agente]
 API --> VAL[Validación Pydantic]
 VAL --> R[Router LLM]
 R --> O[Orquestador]
 O --> P[Herramienta de predicción]
 P --> ML[Pipeline original]
 O --> M[Herramienta de métricas]
 M --> JSON[metricas.json]
 ML --> E[Especialista LLM]
 JSON --> E
 O --> LOG[Registro JSONL]
 E --> API
 API --> V
```

## Flujo y patrones

```mermaid
flowchart TD
 A[Solicitud validada] --> R[Router y especialistas: decisión estructurada del LLM]
 R --> I{Ruta}
 I -->|información| Q[Pedir reseña]
 I -->|fuera de alcance| X[Rechazar]
 I -->|análisis o atención| C[Verificar reseña en mensajes del usuario]
 C -->|no verificable| Q
 C -->|verificable| T[Tool use: predecir_sentimiento]
 I -->|métricas| M[Tool use: consultar_metricas]
 T --> S[Especialista con resultado real]
 M --> S
 S --> RESP[Respuesta final]
 Q --> RESP
 X --> RESP
 RESP --> AUD[Registrar ruta, resultado y estado]
```

## Secuencia de análisis

```mermaid
sequenceDiagram
 actor U as Usuario
 participant V as Vue
 participant A as FastAPI /agente
 participant R as Router LLM
 participant T as Herramienta
 participant P as Pipeline
 participant S as Especialista LLM
 participant L as Auditoría JSONL
 U->>V: Solicitud y reseña
 V->>A: Mensaje e historial limitado
 A->>A: Validar entrada
 A->>R: Solicitar ruta estructurada
 R-->>A: Ruta y reseña extraída
 A->>A: Verificar reseña y herramienta permitida
 A->>T: predecir_sentimiento(texto)
 T->>P: predict y predict_proba
 P-->>T: Etiqueta y probabilidades
 T-->>A: Resultado estructurado
 A->>S: Solicitud y resultado
 S-->>A: Respuesta
 A->>L: Ruta, contadores, resultado y estado
 A-->>V: Respuesta y trazabilidad
 V-->>U: Resultado y panel
```

Tool use comienza con la decisión del router y continúa con la selección cerrada y validación de argumentos en `orchestrator.ejecutar` y `tools.ejecutar_herramienta`; termina al entregar el resultado al especialista. Router y especialistas se implementa en `router.decidir` y `router.responder`, con instrucciones diferentes para análisis, atención y métricas; información y fuera de alcance terminan sin herramienta.

El sistema limita cada solicitud a dos llamadas LLM y una ejecución de herramienta. La reseña debe aparecer literalmente en un mensaje del usuario. Los mensajes son datos no confiables, las herramientas disponibles están fijadas en backend y no existe una herramienta para ejecutar comandos o pagos. Estas restricciones no garantizan que el LLM nunca produzca texto incorrecto o siga una instrucción maliciosa. Los resultados del clasificador se muestran por separado para que se puedan verificar.

Los registros guardan identificador, versión, modalidad declarada, proveedor/modelo, ruta, nombres y resultados de herramientas, hashes de entrada y argumentos, contadores, duración y estado. No guardan el texto de la reseña; los hashes pueden ser susceptibles a ataques por diccionario. Los registros sintéticos y las simulaciones se identifican en `docs/evidencias/`.
