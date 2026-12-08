from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator


class Mensaje(BaseModel):
    model_config = ConfigDict(extra="forbid")
    rol: Literal["usuario", "asistente"]
    contenido: str = Field(min_length=1, max_length=5000)


class Solicitud(BaseModel):
    model_config = ConfigDict(extra="forbid")
    mensaje: str = Field(min_length=1, max_length=5000)
    historial: list[Mensaje] = Field(default_factory=list, max_length=6)

    @field_validator("mensaje")
    @classmethod
    def no_vacio(cls, valor):
        if not valor.strip():
            raise ValueError("El mensaje no puede estar vacío")
        return valor


class Decision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    ruta: Literal["analisis", "atencion", "metricas", "informacion", "fuera_de_alcance"]
    resena: str = Field(max_length=5000)
    pregunta: str = Field(max_length=1000)


class RespuestaEspecialista(BaseModel):
    model_config = ConfigDict(extra="forbid")
    respuesta: str = Field(min_length=1, max_length=5000)
