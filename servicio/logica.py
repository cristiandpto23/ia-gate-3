from servicio import cadena, respaldo

def responder(pregunta: str) -> tuple[str, list[str]]:
    return cadena.ejecutar(pregunta, respaldo.elegir_modelo())

