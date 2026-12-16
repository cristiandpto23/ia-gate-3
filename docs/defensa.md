# Guion de la defensa técnica

Duración total: 8 minutos, más las preguntas. Se habla a 130 palabras por minuto; la demo se hace, no se lee.

## 1. Problema (1 min)

El equipo de atención de la clínica responde consultas frecuentes sobre horarios, citas, servicios, urgencias, pagos, seguros y cuidados. Buscar cada dato a mano en distintos documentos toma tiempo y genera respuestas inconsistentes según quién atienda. Construí un asistente que responde en segundos citando la fuente exacta de la base de conocimiento. Lo más importante no es la velocidad, sino que no invente: si la información no está en los documentos, el asistente admite que no la encuentra en vez de improvisar. El alcance está acotado a responder consultas sobre los seis documentos de la clínica mediante peticiones independientes, sin conservar historial conversacional entre llamadas.

## 2. Arquitectura (2 min)

El servicio es una API con FastAPI que expone salud y consultas. La interfaz web corre en un contenedor separado y habla con la API mediante Docker compose (D-04). Los documentos en Markdown se indexan localmente en Chroma dentro de vectorstore para no reconstruir embeddings en cada arranque (D-02). Una petición atraviesa validación estricta de entrada con Pydantic, filtro anti-inyección de prompt, recuperación de contexto y registro estructurado con identificador de traza en auditoría (D-03). Por omisión el servicio arranca en modo simulado, para probar y evaluar localmente sin exponer ni requerir la clave de Gemini (D-01). La documentación de la API se genera ejecutando 4 ejemplos reales contra el servicio y se comprueba automáticamente si quedó desactualizada (D-05). En total el repositorio tiene 5 decisiones documentadas con sus alternativas y su costo, respaldadas por 139 pruebas automáticas.

## 3. Riesgos y límites (2 min)

La matriz tiene 9 riesgos evaluados. Los dos de mayor riesgo residual siguen en nivel alto y en estado parcial: la inyección de prompt desde la pregunta (R-01) y las respuestas con datos que el manual no respalda (R-06). En ambos la mitigación contiene los casos básicos, pero una orden disfrazada con guiones evade el filtro de entrada (LIM-02) y el verificador de salida no detecta una afirmación agregada (LIM-03) ni cifras escritas en letras (LIM-04). Por eso los dos quedan con supervisión humana semanal sobre los registros y respuestas. El riesgo de cobertura multilingüe o de sinónimos queda aceptado (R-09) y declarado en la limitación de cobertura limitada (LIM-01). En total hay 4 limitaciones documentadas con su origen y efecto. Los demás riesgos, como la fuga de la clave (R-03), la fuga de instrucciones internas (R-02) y el registro de texto de preguntas (R-07), quedaron verificados.

## 4. Demo (2 min)

- Servicio vivo y endpoint de salud
- Una respuesta sobre la clínica con su fuente
- Una consulta fuera de los documentos (respuesta honesta)
- Un error uniforme por validación de entrada
- Un ataque de inyección rechazado por el filtro
- Una limitación conocida a la vista
- Comportamiento en modo simulado vs. modelo real

## 5. Cierre (1 min)

Lo que entrego funciona de punta a punta, está contenedorizado, probado y declara con transparencia lo que no hace. Con una semana más, atacaría primero la cobertura de sinónimos y reforzaría la detección de afirmaciones agregadas y cifras en letras. Lo que no cambiaría es la decisión de que el servicio arranque en modo simulado por omisión y admita cuando no encuentra un dato en lugar de inventarlo. Quedo abierto a preguntas sobre cualquier decisión o límite: están detallados en los documentos de decisiones y limitaciones con sus alternativas y su costo.

## Diapositivas

| N | Sección | Qué muestra |
|---|---------|-------------|
| 1 | Problema | Consultas de la clínica, tiempos y requisito de no inventar |
| 2 | Arquitectura | Dos contenedores, Chroma y flujo de validación y auditoría |
| 3 | Arquitectura | Las 5 decisiones y el costo de cada una |
| 4 | Riesgos | Los dos riesgos altos (R-01, R-06) y las 4 limitaciones |
| 5 | Demo | Siete pasos en vivo |
| 6 | Cierre | Qué sigue y preguntas |
