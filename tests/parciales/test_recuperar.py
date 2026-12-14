from servicio.cadena import recuperar

def test_horario_trae_el_fragmento_de_horarios():
    fragmentos = recuperar("¿Cuándo abren la clínica?")
    textos = [f["texto"] for f in fragmentos]
    assert len(textos) == 1
    assert "lunes a viernes de 10:00 a 13:00" in textos[0]

def test_urgencia_trae_el_fragmento_de_urgencias():
    fragmentos = recuperar("¿Qué hago ante una urgencia dental?")
    textos = [f["texto"] for f in fragmentos]
    assert len(textos) == 1
    assert "+56 9 6440 1396" in textos[0]

def test_pregunta_fuera_del_manual_no_trae_nada():
    assert recuperar("¿Cuál es el menú del restaurante?") == []

def test_no_distingue_mayusculas():
    assert recuperar("HORARIO") == recuperar("horario")

def test_contrato_cada_fragmento_tiene_fuente_y_texto():
    for pregunta in ("abren", "urgencia", "abren y urgencia"):
        for fragmento in recuperar(pregunta):
            assert set(fragmento) == {"fuente", "texto"}
            assert all(isinstance(v, str) for v in fragmento.values())

