"""Herramientas autorizadas para OpinIA Agent."""
import json
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field, field_validator
from src.models.servicio_modelo import predecir_sentimiento


class ArgumentosPrediccion(BaseModel):
    model_config = ConfigDict(extra="forbid")
    texto: str = Field(min_length=3, max_length=5000)

    @field_validator("texto")
    @classmethod
    def validar_texto(cls, valor):
        if not valor.strip() or not any(c.isalpha() for c in valor):
            raise ValueError("La reseña debe contener palabras.")
        return valor


class ArgumentosMetricas(BaseModel):
    model_config = ConfigDict(extra="forbid")


def consultar_metricas():
    ruta = Path(__file__).resolve().parents[2] / "artifacts" / "metricas.json"
    with ruta.open(encoding="utf-8") as archivo:
        return json.load(archivo)


HERRAMIENTAS = {
    "predecir_sentimiento": (ArgumentosPrediccion, predecir_sentimiento),
    "consultar_metricas": (ArgumentosMetricas, consultar_metricas),
}


def ejecutar_herramienta(nombre, argumentos):
    if nombre not in HERRAMIENTAS:
        raise ValueError("Herramienta no autorizada")
    esquema, funcion = HERRAMIENTAS[nombre]
    return funcion(**esquema.model_validate(argumentos).model_dump())
