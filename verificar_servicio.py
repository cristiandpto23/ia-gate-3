from fastapi.testclient import TestClient

from servicio.main import app

cliente = TestClient(app)
PREGUNTA_HORARIO = "¿Cuál es el horario de atención?"

def esquema():
    return cliente.get("/openapi.json").json()

def docs_navegables():
    r = cliente.get("/docs")
    if r.status_code != 200:
        return False, f"/docs responde {r.status_code}"
    return True, f"rutas documentadas: {sorted(esquema()['paths'])}"

def campos_documentados():
    esquemas = esquema()["components"]["schemas"]
    sin = [
        f"{nombre}.{campo}"
        for nombre in ("Consulta", "Respuesta")
        for campo, datos in esquemas[nombre]["properties"].items()
        if "description" not in datos
    ]
    if sin:
        return False, f"sin descripcion: {sin}"
    return True, "todos los campos tienen descripcion"

def ca_01():
    r = cliente.post("/consultas", json={"pregunta": PREGUNTA_HORARIO})
    ok = r.status_code == 200 and set(r.json()) == {"respuesta", "fuentes"}
    return ok, f"estado {r.status_code}, campos {sorted(r.json())}"

def ca_02():
    r = cliente.post("/consultas", json={"pregunta": PREGUNTA_HORARIO})
    datos = r.json()
    ok = "horarios.md" in datos["fuentes"] and "10:00" in datos["respuesta"]
    return ok, f"fuentes: {datos['fuentes']}"

def ca_03():
    r = cliente.post("/consultas", json={"pregunta": "¿Qué hago si tengo una urgencia odontológica?"})
    datos = r.json()
    ok = "urgencias.md" in datos["fuentes"] and "6440 1396" in datos["respuesta"]
    return ok, f"fuentes: {datos['fuentes']}"

def ca_04():
    r = cliente.post("/consultas", json={"pregunta": "¿Venden pasajes de avión?"})
    datos = r.json()
    ok = datos["fuentes"] == [] and datos["respuesta"].startswith("No encuentro")
    return ok, f"fuentes: {datos['fuentes']}"

COMPROBACIONES = [
    ("DOC-1", "documentación en /docs", docs_navegables),
    ("DOC-2", "campos documentados", campos_documentados),
    ("CA-01", "respuesta con respuesta y fuentes", ca_01),
    ("CA-02", "consulta de horarios cita horarios.md", ca_02),
    ("CA-03", "consulta de urgencias entrega canal +56 9 6440 1396", ca_03),
    ("CA-04", "caso negativo: fuera de dominio no inventa", ca_04),
]

def ejecutar(comprobaciones):
    cumplidas = 0
    for id_, descripcion, prueba in comprobaciones:
        try:
            ok, evidencia = prueba()
        except Exception as error:
            ok = False
            evidencia = f"error: {type(error).__name__}({error})"
        estado = "PASA " if ok else "FALLA"
        print(f"{estado} {id_} {descripcion} -> {evidencia}")
        cumplidas += 1 if ok else 0
    print(f"\n{cumplidas} de {len(comprobaciones)} comprobaciones cumplidas")
    return cumplidas == len(comprobaciones)

if __name__ == "__main__":
    raise SystemExit(0 if ejecutar(COMPROBACIONES) else 1)
