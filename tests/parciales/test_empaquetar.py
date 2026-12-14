from servicio.cadena import empaquetar

def test_devuelve_texto_y_fuentes():
    fragmentos = [{"fuente": "horarios.md", "texto": "Dato."}]
    texto, fuentes = empaquetar("Respuesta.", fragmentos)
    assert texto == "Respuesta."
    assert fuentes == ["horarios.md"]

def test_no_repite_fuentes():
    fragmentos = [
        {"fuente": "horarios.md", "texto": "Fragmento 1."},
        {"fuente": "horarios.md", "texto": "Fragmento 2."},
        {"fuente": "citas.md", "texto": "Fragmento 3."},
    ]
    _, fuentes = empaquetar("Respuesta.", fragmentos)
    assert fuentes == ["horarios.md", "citas.md"]

def test_sin_fragmentos_devuelve_fuentes_vacias():
    texto, fuentes = empaquetar("Sin datos.", [])
    assert texto == "Sin datos."
    assert fuentes == []

def test_contrato_fuentes_es_lista_de_textos():
    _, fuentes = empaquetar("Ok.", [{"fuente": "a.md", "texto": "x"}])
    assert isinstance(fuentes, list)
    assert all(isinstance(f, str) for f in fuentes)
