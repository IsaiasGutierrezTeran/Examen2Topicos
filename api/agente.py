from fastapi import APIRouter
from src.agente.orchestrator import ejecutar
from src.agente.schemas import Solicitud

router = APIRouter()


@router.post("/agente")
def agente(solicitud: Solicitud):
    return ejecutar(solicitud)
