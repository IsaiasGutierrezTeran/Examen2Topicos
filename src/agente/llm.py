"""Proveedor de lenguaje mediante la API Responses."""
import json
import os
from pathlib import Path

import httpx
from dotenv import load_dotenv
from pydantic import BaseModel


class ErrorProveedor(Exception):
    def __init__(self, codigo="proveedor_no_disponible", estado_http=None):
        self.codigo = codigo
        self.estado_http = estado_http
        super().__init__(codigo)


def clasificar_http(respuesta):
    estado = respuesta.status_code
    try:
        error = respuesta.json().get("error", {})
        codigo = error.get("code") if isinstance(error, dict) else None
    except (ValueError, AttributeError):
        codigo = None
    if estado == 401:
        return "autenticacion"
    if estado == 403:
        return "permisos"
    if estado == 404:
        return "modelo_no_disponible"
    if estado == 429:
        if codigo in {"insufficient_quota", "credit_balance_exhausted", "billing_hard_limit_reached"}:
            return "cuota_o_saldo"
        return "limite_solicitudes"
    if estado == 400:
        return "solicitud_invalida"
    if estado >= 500:
        return "proveedor_error"
    return "proveedor_no_disponible"


class ProveedorOpenAI:
    def __init__(self):
        load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=False)
        self.clave = os.getenv("OPENAI_API_KEY", "").strip()
        self.modelo = os.getenv("OPENAI_MODEL", "gpt-6-luna").strip()
        try:
            self.timeout = float(os.getenv("AGENTE_TIMEOUT", "30"))
        except ValueError as error:
            raise ErrorProveedor("configuracion_invalida") from error
        if not 0 < self.timeout <= 120 or not self.modelo:
            raise ErrorProveedor("configuracion_invalida")
        if not self.clave:
            raise ErrorProveedor("clave_no_configurada")

    def estructurado(self, instrucciones: str, datos: dict, esquema: type[BaseModel]):
        def limpiar(objeto):
            if isinstance(objeto, dict):
                return {k: limpiar(v) for k, v in objeto.items() if k not in {"maxLength", "minLength", "title"}}
            if isinstance(objeto, list):
                return [limpiar(v) for v in objeto]
            return objeto

        schema = limpiar(esquema.model_json_schema())
        schema["additionalProperties"] = False
        try:
            respuesta = httpx.post(
                "https://api.openai.com/v1/responses",
                headers={"Authorization": f"Bearer {self.clave}"},
                json={"model": self.modelo, "instructions": instrucciones,
                      "input": json.dumps(datos, ensure_ascii=False),
                      "text": {"format": {"type": "json_schema", "name": esquema.__name__,
                                            "strict": True, "schema": schema}}},
                timeout=self.timeout,
            )
            if respuesta.is_error:
                raise ErrorProveedor(clasificar_http(respuesta), respuesta.status_code)
            contenido = respuesta.json()
            if contenido.get("status") != "completed":
                raise ValueError("Respuesta incompleta")
            textos = [parte["text"] for salida in contenido.get("output", [])
                      for parte in salida.get("content", []) if parte.get("type") == "output_text"]
            if len(textos) != 1:
                raise ValueError("Respuesta estructurada ausente")
            return esquema.model_validate_json(textos[0])
        except httpx.TimeoutException as error:
            raise ErrorProveedor("tiempo_agotado") from error
        except httpx.RequestError as error:
            raise ErrorProveedor("conexion") from error
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise ErrorProveedor("respuesta_invalida") from error
