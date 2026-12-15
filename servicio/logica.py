import logging

from servicio import cadena, respaldo

logger = logging.getLogger("servicio")

def responder(pregunta: str) -> tuple[str, list[str]]:
    texto, fuentes = cadena.ejecutar(pregunta, respaldo.elegir_modelo())
    logger.info(
        "consulta atendida longitud=%d fuentes=%d",
        len(pregunta),
        len(fuentes),
    )
    return texto, fuentes
