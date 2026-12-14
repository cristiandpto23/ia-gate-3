from servicio import cadena

def responder(pregunta: str) -> tuple[str, list[str]]:
    return cadena.ejecutar(pregunta)
