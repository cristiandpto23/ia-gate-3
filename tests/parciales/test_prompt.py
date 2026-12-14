from servicio.cadena import construir_prompt

def test_el_prompt_incluye_la_pregunta_y_el_contexto():
    fragmentos = [{"fuente": "horarios.md", "texto": "Atención de 10:00 a 13:00."}]
    prompt = construir_prompt("¿A qué hora abren?", fragmentos)
    assert "¿A qué hora abren?" in prompt
    assert "Atención de 10:00 a 13:00." in prompt

def test_varios_fragmentos_van_uno_por_linea():
    fragmentos = [
        {"fuente": "horarios.md", "texto": "Dato uno."},
        {"fuente": "urgencias.md", "texto": "Dato dos."},
    ]
    prompt = construir_prompt("Consulta", fragmentos)
    assert "- Dato uno.\n- Dato dos." in prompt

def test_prompt_con_contexto_vacio():
    prompt = construir_prompt("¿Venden seguros?", [])
    assert "¿Venden seguros?" in prompt
    assert "Contexto:\n\nPregunta:" in prompt

def test_contrato_prompt_es_texto():
    prompt = construir_prompt("Pregunta", [{"fuente": "a.md", "texto": "Texto."}])
    assert isinstance(prompt, str)
