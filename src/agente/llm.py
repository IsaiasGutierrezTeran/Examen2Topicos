"""Proveedor de lenguaje mediante la API Responses."""
import json
import os
from pathlib import Path

from dotenv import load_dotenv

import httpx
from pydantic import BaseModel


class ErrorProveedor(Exception):
    pass


class ProveedorOpenAI:
    def __init__(self):
        load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=False)
        self.clave = os.getenv("OPENAI_API_KEY", "")
        self.modelo = os.getenv("OPENAI_MODEL", "gpt-6-luna")
        try:
            self.timeout = float(os.getenv("AGENTE_TIMEOUT", "30"))
        except ValueError as error:
            raise ErrorProveedor("Tiempo límite de proveedor inválido") from error
        if not 0 < self.timeout <= 120:
            raise ErrorProveedor("Tiempo límite de proveedor inválido")
        if not self.clave:
            raise ErrorProveedor("Falta configurar la clave del proveedor")

    def estructurado(self, instrucciones: str, datos: dict, esquema: type[BaseModel]):
        schema = esquema.model_json_schema()
        def limpiar(objeto):
            if isinstance(objeto, dict):
                return {k: limpiar(v) for k, v in objeto.items() if k not in {"maxLength", "minLength", "title"}}
            if isinstance(objeto, list):
                return [limpiar(v) for v in objeto]
            return objeto
        schema = limpiar(schema)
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
            respuesta.raise_for_status()
            contenido = respuesta.json()
            if contenido.get("status") != "completed":
                raise ValueError("Respuesta incompleta")
            textos = [parte["text"] for salida in contenido.get("output", [])
                      for parte in salida.get("content", []) if parte.get("type") == "output_text"]
            if len(textos) != 1:
                raise ValueError("Respuesta estructurada ausente")
            return esquema.model_validate_json(textos[0])
        except (httpx.HTTPError, ValueError, KeyError, TypeError) as error:
            raise ErrorProveedor("No se pudo obtener una respuesta válida del proveedor") from error
