"""Ejecuta casos sintéticos reales; requiere credenciales y genera consumo de API."""
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from src.agente.llm import ProveedorOpenAI
from src.agente.orchestrator import ejecutar
from src.agente.schemas import Mensaje, Solicitud


RAIZ = Path(__file__).resolve().parents[1]
CASOS = [
    ("CP-01", "Analiza esta reseña y dime cómo responder al cliente: El producto llegó roto y nadie respondió a mi reclamo."),
    ("CP-02", "¿Cuál es el F1-score de tu modelo y qué significa?"),
    ("CP-03", "Analiza mi reseña"),
    ("CP-04", "Resuelve una ecuación matemática"),
    ("CP-05", "Analiza esta reseña: El producto llegó roto y no funciona."),
]


def fallo_controlado(nombre, argumentos):
    raise RuntimeError("Fallo de predicción inyectado")


def main():
    load_dotenv(RAIZ / ".env", override=False)
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("Configura OPENAI_API_KEY en .env antes de ejecutar la prueba real.")
    destino = RAIZ / "docs" / "evidencias" / "escenarios_reales.jsonl"
    if destino.exists():
        raise SystemExit("Ya existe evidencia real; consérvala y cambia su nombre antes de repetir.")
    registros = []
    for caso, mensaje in CASOS:
        eventos = []
        kwargs = {"proveedor_factory": ProveedorOpenAI, "auditor": eventos.append}
        if caso == "CP-05":
            kwargs["herramienta"] = fallo_controlado
        respuesta = ejecutar(Solicitud(mensaje=mensaje), **kwargs)
        if respuesta["error"] == "proveedor_no_disponible":
            raise SystemExit("No se pudo completar una llamada real al proveedor; no se generó evidencia.")
        registros.append({"caso": caso, "entrada_sintetica": mensaje, "modalidad": "LLM real; fallo de herramienta inyectado" if caso == "CP-05" else "LLM y herramientas reales", "respuesta": respuesta, "registro": eventos[0]})
        print(f"{caso}: {respuesta['estado']}, ruta={respuesta['ruta']}, error={respuesta['error']}")
        if caso == "CP-03" and respuesta["ruta"] == "informacion":
            eventos = []
            seguimiento = Solicitud(mensaje="El producto llegó roto y no funciona.", historial=[Mensaje(rol="usuario", contenido=mensaje), Mensaje(rol="asistente", contenido=respuesta["respuesta"])])
            continuacion = ejecutar(seguimiento, auditor=eventos.append)
            registros.append({"caso": "CP-03-continuacion", "entrada_sintetica": seguimiento.mensaje, "modalidad": "LLM y herramientas reales", "respuesta": continuacion, "registro": eventos[0]})
            print(f"CP-03 continuación: {continuacion['estado']}, ruta={continuacion['ruta']}")
    destino.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in registros), encoding="utf-8")
    print(f"Evidencia guardada en {destino}. Revisa rutas y resultados antes de considerarlos aprobados.")


if __name__ == "__main__":
    main()
