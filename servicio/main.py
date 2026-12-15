from fastapi import FastAPI

from fastapi.responses import JSONResponse
from servicio import respaldo
from servicio import config, logica
from servicio.errores import registrar
from servicio.esquemas import Consulta, ErrorRespuesta, Respuesta

app = FastAPI(
    title="Asistente - Centro Odontológico Perla del Norte",
    version="0.1.0",
    description=(
        "Responde consultas sobre horarios, citas, servicios, urgencias, "
        "medios de pago y cuidados odontológicos con sus fuentes."
    ),
)
registrar(app)

ERRORES_CONSULTA = { 
    422: {"model": ErrorRespuesta, "description": "Entrada invalida."}, 
}

@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    modelo = "configurado" if config.modelo_configurado() else "sin clave"
    datos = {"entorno": config.entorno(), "modelo": modelo}
    try:
        activo = respaldo.elegir_modelo().nombre
    except respaldo.ModeloNoDisponible as error:
        datos |= {
            "estado": "error",
            "modelo_activo": "ninguno",
            "motivo": str(error),
        }
        return JSONResponse(datos, status_code=503)
    return {"estado": "ok", "modelo_activo": activo, **datos}

@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar información de la clínica",
    responses=ERRORES_CONSULTA,
)
def consultar(consulta: Consulta):
    """Devuelve la respuesta basada en los documentos de la clínica y sus fuentes."""
    texto, fuentes = logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)
