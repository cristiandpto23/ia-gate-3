# Diario de fricción del caso modelo

Proyecto seguido: asistente-ajeno, con un README de seis líneas.
Cada fila es un momento en que me detuve o tuve que adivinar.

| Nº | Qué pasó | Qué faltaba | Sección |
|----|----------|-------------|---------|
| 1 | La carpeta tiene decenas de archivos mezclados y ninguna guía de cuál importa. | Qué hay en cada carpeta. | Estructura |
| 2 | El README solo decía "docker compose up". No supe si necesitaba Docker, qué versión de Python ni qué puertos. | Lo que hay que tener antes de empezar. | Requisitos |
| 3 | Con un entorno nuevo, pytest dijo "No module named pytest". | Los pasos de instalación. | Instalación |
| 4 | Hay dos archivos de requisitos y al instalar el de desarrollo test_gate2.py falló al recolectar por faltar la clave de Gemini. | Qué archivo instalar y qué pruebas requieren clave de API. | Instalación |
| 5 | Sin Docker no supe cómo arrancar. Lo encontré leyendo la última línea del Dockerfile. | El comando para arrancar sin contenedor. | Cómo arrancar |
| 6 | "/salud" respondió "sin clave" y no supe si era un error. | Qué debe verse cuando todo va bien. | Cómo comprobar |
| 7 | El archivo ".env.example" estaba oculto y ninguna variable estaba explicada. | Cada variable, si es secreto y su valor por omisión. | Configuración |
| 8 | No supe qué enviar a "/consultas": usé "question", dio 422 pidiendo "pregunta", y no había un ejemplo real de consulta de la clínica. | Las operaciones, el cuerpo y un ejemplo real de petición. | Descripción |
| 9 | Las respuestas dependen de fragmentos del dominio y si preguntas algo fuera de lugar dice que no lo encuentra, sin aclarar si es error o límite. | Lo que se sabe que no hace bien. | Limitaciones |
| 10 | Las respuestas salían de documentos fijos y "/salud" decía "simulado". Nada lo explicaba. | Por qué el modelo es simulado. | Decisiones |
| 11 | Con el puerto 8000 ocupado, uvicorn mostró Application startup complete y luego falló con Errno 10048. | Qué hacer cuando el puerto está ocupado. | Problemas frecuentes |
