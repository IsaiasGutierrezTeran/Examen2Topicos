"""Escenarios con dobles de proveedor; el modelo real se prueba por separado."""
import pytest
from pydantic import ValidationError
from fastapi.testclient import TestClient
from api.main import app
from src.agente.orchestrator import ejecutar
from src.agente.schemas import Decision, RespuestaEspecialista, Solicitud
from src.agente.tools import ejecutar_herramienta


class ProveedorSimulado:
    def __init__(self, ruta, resena="", pregunta=""):
        self.decision = Decision(ruta=ruta, resena=resena, pregunta=pregunta)
        self.llamadas = 0

    def estructurado(self, instrucciones, datos, esquema):
        self.llamadas += 1
        return self.decision if esquema is Decision else RespuestaEspecialista(respuesta="Respuesta basada en el resultado")


def escenario(ruta, resena="", herramienta=None):
    proveedor = ProveedorSimulado(ruta, resena)
    registros = []
    kwargs = {"proveedor_factory": lambda: proveedor, "auditor": registros.append}
    if herramienta:
        kwargs["herramienta"] = herramienta
    respuesta = ejecutar(Solicitud(mensaje=resena + " " + "Solicitud sintética"), **kwargs)
    return respuesta, registros[0], proveedor


def test_cp01_prediccion_simulada():
    resultado = {"sentimiento": "negativo", "probabilidades": {"negativo": 0.8, "neutro": 0.1, "positivo": 0.1}}
    respuesta, registro, proveedor = escenario("analisis", "Producto roto", lambda nombre, args: resultado)
    assert respuesta["prediccion"] == resultado
    assert respuesta["herramientas"][0]["nombre"] == "predecir_sentimiento"
    assert registro["llamadas_llm"] == proveedor.llamadas == 2


def test_cp02_metricas_reales():
    respuesta, registro, _ = escenario("metricas")
    assert respuesta["estado"] == "ok"
    assert respuesta["herramientas"][0]["resultado"] == ejecutar_herramienta("consultar_metricas", {})
    assert registro["ruta"] == "metricas"


def test_cp03_solicitud_incompleta():
    respuesta, _, proveedor = escenario("informacion")
    assert respuesta["estado"] == "ok" and not respuesta["herramientas"]
    assert proveedor.llamadas == 1


def test_cp04_fuera_de_alcance():
    respuesta, _, _ = escenario("fuera_de_alcance")
    assert respuesta["estado"] == "ok" and not respuesta["herramientas"]


def test_cp05_fallo_controlado():
    def fallo(nombre, args):
        raise RuntimeError("fallo simulado")
    respuesta, registro, proveedor = escenario("analisis", "Producto roto", fallo)
    assert respuesta["error"] == "herramienta_no_disponible"
    assert respuesta["herramientas"][0]["estado"] == "error"
    assert registro["estado"] == "error" and proveedor.llamadas == 1


def test_validacion_y_lista_cerrada():
    with pytest.raises(ValueError):
        ejecutar_herramienta("shell", {})
    with pytest.raises(ValidationError):
        ejecutar_herramienta("predecir_sentimiento", {"texto": "  "})
    with pytest.raises(ValidationError):
        Solicitud(mensaje=" ")
    assert TestClient(app).post("/agente", json={"mensaje": "x" * 5001}).status_code == 422


def test_fallo_proveedor(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setattr("src.agente.llm.load_dotenv", lambda *args, **kwargs: None)
    registros = []
    respuesta = ejecutar(Solicitud(mensaje="Hola"), auditor=registros.append)
    assert respuesta["error"] == "proveedor_no_disponible"
    assert registros[0]["estado"] == "error"

def test_no_acepta_resena_inventada():
    proveedor = ProveedorSimulado("analisis", "Texto inventado")
    respuesta = ejecutar(Solicitud(mensaje="Analiza mi reseña"), proveedor_factory=lambda: proveedor, auditor=lambda registro: None)
    assert respuesta["ruta"] == "informacion"
    assert not respuesta["herramientas"]

def test_cp01_pipeline_real_con_router_simulado():
    resena = "El producto llego roto y no funciona."
    respuesta, registro, proveedor = escenario("analisis", resena)
    original = ejecutar_herramienta("predecir_sentimiento", {"texto": resena})
    assert respuesta["prediccion"] == original
    assert sum(original["probabilidades"].values()) == pytest.approx(1)
    assert registro["herramientas"][0]["resultado"] == original
    assert proveedor.llamadas == 2
