import hashlib
import json
import logging
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from src.agente.llm import ErrorProveedor, ProveedorOpenAI
from src.agente.router import decidir, responder
from src.agente.tools import ejecutar_herramienta

logger = logging.getLogger(__name__)


def registrar(registro):
    ruta = Path(os.getenv("AGENTE_AUDIT_PATH", "logs/agente.jsonl"))
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(registro, ensure_ascii=False) + "\n")


def ejecutar(solicitud, proveedor_factory=ProveedorOpenAI, herramienta=ejecutar_herramienta, auditor=registrar):
    inicio = time.monotonic()
    resultado = {"id": str(uuid4()), "estado": "error", "ruta": None, "respuesta": "",
                 "herramientas": [], "prediccion": None, "error": None,
                 "llamadas_llm": 0, "cantidad_herramientas": 0, "detalle_error": None, "estado_http_proveedor": None}
    llamadas = 0
    try:
        proveedor = proveedor_factory()
        llamadas += 1
        decision = decidir(proveedor, solicitud)
        resultado["ruta"] = decision.ruta
        if decision.ruta == "informacion":
            resultado["respuesta"] = decision.pregunta or "Comparte la reseña que deseas analizar."
        elif decision.ruta == "fuera_de_alcance":
            resultado["respuesta"] = "Solo puedo analizar reseñas, orientar la atención al cliente y consultar métricas del modelo."
        else:
            textos = [solicitud.mensaje] + [m.contenido for m in solicitud.historial if m.rol == "usuario"]
            resena_verificable = bool(decision.resena.strip()) and any(decision.resena in texto for texto in textos)
            if decision.ruta in ("analisis", "atencion") and not resena_verificable:
                resultado["ruta"] = "informacion"
                resultado["respuesta"] = "Comparte la reseña que deseas analizar."
            else:
                nombre = "consultar_metricas" if decision.ruta == "metricas" else "predecir_sentimiento"
                args = {} if nombre == "consultar_metricas" else {"texto": decision.resena}
                try:
                    datos = herramienta(nombre, args)
                except Exception as error:
                    logger.warning("Fallo de herramienta %s: %s", nombre, type(error).__name__)
                    resultado["herramientas"].append({"nombre": nombre, "estado": "error", "resultado": None})
                    resultado["error"] = "herramienta_no_disponible"
                    resultado["respuesta"] = "No fue posible consultar el servicio necesario. Inténtalo más tarde."
                    return resultado
                resultado["herramientas"].append({"nombre": nombre, "estado": "ok", "resultado": datos,
                                                  "argumentos": {"texto_sha256": hashlib.sha256(decision.resena.encode()).hexdigest()} if args else {}})
                if nombre == "predecir_sentimiento":
                    resultado["prediccion"] = datos
                llamadas += 1
                resultado["respuesta"] = responder(proveedor, decision.ruta, solicitud.mensaje, datos)
        resultado["estado"] = "ok"
    except ErrorProveedor as error:
        mensajes = {
            "clave_no_configurada": "Configura la clave del proveedor en el archivo .env del servidor.",
            "configuracion_invalida": "La configuración del proveedor no es válida.",
            "autenticacion": "El proveedor rechazó la clave API. Revisa la clave configurada en el servidor.",
            "permisos": "La cuenta no tiene permiso para usar el proveedor o el modelo configurado.",
            "modelo_no_disponible": "El modelo configurado no está disponible para esta solicitud.",
            "cuota_o_saldo": "El proveedor indica que se agotó la cuota o el saldo disponible.",
            "limite_solicitudes": "El proveedor ha limitado las solicitudes. Inténtalo más tarde.",
            "solicitud_invalida": "El proveedor rechazó la solicitud o su formato. Revisa la configuración.",
            "proveedor_error": "El proveedor está experimentando un error. Inténtalo más tarde.",
            "tiempo_agotado": "La respuesta del proveedor tardó demasiado. Inténtalo más tarde.",
            "conexion": "No se pudo conectar con el proveedor. Comprueba la conexión.",
            "respuesta_invalida": "El proveedor devolvió una respuesta que no se pudo validar.",
        }
        logger.warning("Fallo del proveedor: codigo=%s http=%s", error.codigo, error.estado_http)
        resultado["error"] = "proveedor_no_disponible"
        resultado["detalle_error"] = error.codigo
        resultado["estado_http_proveedor"] = error.estado_http
        resultado["respuesta"] = mensajes.get(error.codigo, "El servicio de lenguaje no está disponible. Inténtalo más tarde.")
    except Exception as error:
        logger.warning("Error del agente: %s", type(error).__name__)
        resultado["error"] = "error_interno"
        resultado["respuesta"] = "No se pudo completar la solicitud. Inténtalo más tarde."
    finally:
        resultado["llamadas_llm"] = llamadas
        resultado["cantidad_herramientas"] = len(resultado["herramientas"])
        registro = {"id": resultado["id"], "fecha": datetime.now(timezone.utc).isoformat(),
                    "version": "0.1.0", "proveedor": "openai" if proveedor_factory is ProveedorOpenAI else "inyectado",
                    "modalidad": "real" if proveedor_factory is ProveedorOpenAI else "simulada",
                    "herramienta_modalidad": "real" if herramienta is ejecutar_herramienta else "inyectada",
                    "modelo": getattr(locals().get("proveedor"), "modelo", None),
                    "ruta": resultado["ruta"], "herramientas": resultado["herramientas"],
                    "entrada_sha256": hashlib.sha256(solicitud.mensaje.encode()).hexdigest(),
                    "llamadas_llm": llamadas, "cantidad_herramientas": resultado["cantidad_herramientas"], "duracion_ms": round((time.monotonic()-inicio)*1000),
                    "estado": resultado["estado"], "error": resultado["error"],
                    "detalle_error": resultado["detalle_error"], "estado_http_proveedor": resultado["estado_http_proveedor"]}
        try:
            auditor(registro)
        except OSError:
            logger.error("No se pudo escribir el registro de auditoría")
    return resultado
