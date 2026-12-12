# Ficha de Diseño Funcional

## 1. Problema de negocio
El equipo de recepción y atención de pacientes del Centro Odontológico Perla del Norte responde cerca de 90 consultas semanales (estimación) sobre horarios, convenios como Mantos Blancos e INJUV, requisitos de citas, cuidados postoperatorios y derivación de urgencias. Hoy cada consulta toma alrededor de 6 minutos buscando información repartida en seis documentos internos, y las respuestas varían según quien atienda el turno. Esto representa unas 9 horas semanales (estimación) de carga operativa y riesgo de entregar datos incorrectos sobre coberturas o protocolos clínicos. Se espera que cualquier integrante del equipo obtenga en menos de un minuto una respuesta consistente y respaldada por el documento oficial correspondiente.

## 2. Requerimientos y alcance (MVP)
### Requerimientos funcionales
- RF-01: El usuario envía una pregunta de texto sobre la clínica a un endpoint de consulta y recibe una respuesta estructurada en JSON.
- RF-02: Cada respuesta incluye al menos una fuente citada con el nombre del documento oficial correspondiente (por ejemplo, horarios.md o urgencias.md).
- RF-03: Cuando el contexto recuperado es insuficiente o contiene instrucciones sospechosas, el sistema rechaza responder sin inventar información.
- RF-04: Una persona supervisora aprueba o rechaza cambios sensibles en el prompt mediante un punto de supervisión antes de activarlos.
- RF-05: Una interfaz web muestra el historial de conversaciones para pacientes.
- RF-06: El sistema agenda y consulta citas directamente en la base de datos clínica real.
### Requerimientos no funcionales
- RNF-01: El endpoint de consulta responde en menos de 5 segundos en al menos 9 de cada 10 consultas de prueba.
- RNF-02: En los registros de las 10 consultas de prueba en auditoria.jsonl, ninguna línea contiene el texto completo de la pregunta ni datos personales, solo longitudes y conteos.
- RNF-03: El servicio levanta desde cero en un contenedor, siguiendo el README, en menos de 10 minutos.
### Alcance
Imprescindible: RF-01, RF-02, RF-03
Deseable: RF-04
Fuera de alcance: RF-05 (no hay frontend web en el programa), RF-06 (requiere sistemas y datos clínicos reales)

## 3. Arquitectura de la solución
Diagrama: docs/diagrama_arquitectura.png
- Modelo: Gemini mediante API, con la clave GEMINI_API_KEY en el Archivo .env.
- Vector store: Chroma persistido en la carpeta vectorstore/ montada como volumen con los 63 fragmentos del corpus.
- Orquestación: recuperación, filtro anti-inyección, generación con citas, logs con trace_id y aprobación humana con LangGraph.
- Exposición: Servicio FastAPI con un endpoint POST /consultas.
- Empaquetado: Contenedor Docker con el índice montado como volumen y las variables de entorno inyectadas al arrancar.

## 4. Criterios de aceptación
[PENDIENTE: se completa en el Bloque 34]

## 5. Plan de construcción por hitos
[PENDIENTE: se completa en el Bloque 34]
