from servicio.cadena import ModeloSimulado, SIN_INFORMACION

def test_modelo_responde_con_el_contexto():
    modelo = ModeloSimulado()
    prompt = (
        "Responde solo con el contexto. Si no alcanza, dilo.\n"
        "Contexto:\n- La evaluación inicial cuesta $10.000 CLP.\n"
        "Pregunta: ¿Cuánto cuesta la evaluación?"
    )
    assert modelo.generar(prompt) == "La evaluación inicial cuesta $10.000 CLP."

def test_modelo_dice_que_no_sabe_sin_contexto():
    modelo = ModeloSimulado()
    prompt = (
        "Responde solo con el contexto. Si no alcanza, dilo.\n"
        "Contexto:\n\n"
        "Pregunta: ¿Venden seguros automotrices?"
    )
    assert modelo.generar(prompt) == SIN_INFORMACION

def test_contrato_respuesta_es_texto():
    modelo = ModeloSimulado()
    respuesta = modelo.generar("Contexto:\n- Dato.\nPregunta: ¿Algo?")
    assert isinstance(respuesta, str)
