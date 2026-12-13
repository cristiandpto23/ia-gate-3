from fastapi import FastAPI

from servicio import logica
from servicio.esquemas import Consulta, Respuesta

app = FastAPI(
    title="Asistente - Centro Odontológico Perla del Norte",
    version="0.1.0",
    description=(
        "Responde consultas sobre horarios, citas, servicios, urgencias, "
        "medios de pago y cuidados odontológicos con sus fuentes."
    ),
)

@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    return {"estado": "ok"}

@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar información de la clínica",
)
def consultar(consulta: Consulta):
    """Devuelve la respuesta basada en los documentos de la clínica y sus fuentes."""
    texto, fuentes = logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)
