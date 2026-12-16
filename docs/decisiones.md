# Decisiones de arquitectura

Cada decisión dice qué se decidió, por qué, qué se descartó y qué cuesta. El README las resume; aquí está el detalle.

## D-01 Modelo simulado por omisión, y falla a la vista

- **Estado:** vigente
- **Contexto:** Las pruebas y las demostraciones locales no pueden depender de un servicio externo ni exponer `GEMINI_API_KEY`, y un modelo caído no debe contestar con otro sin avisar.
- **Decisión:** `MODELO` vale `simulado` por omisión. Cuando se configura `MODELO=real` sin una clave válida o disponible, el servicio falla de forma explícita y `/salud` informa el modo activo y el estado de la clave.
- **Alternativas descartadas:** Caer siempre al modo simulado en silencio: oculta fallos reales y entrega respuestas que nadie pidió. Exigir siempre el modelo real: impide levantar y probar el proyecto sin clave.
- **Costo:** Quien pide el modelo real sin tener la clave configurada recibe un error en lugar de una respuesta generada.

## D-02 Base de conocimiento en Markdown e índice local en Chroma

- **Estado:** vigente
- **Contexto:** Los documentos de la clínica deben poder consultarse por significado y persistirse en `vectorstore/` para no reconstruir embeddings en cada arranque del servicio.
- **Decisión:** Los manuales viven en `data/knowledge_base/` en formato Markdown y se indexan en `vectorstore/` mediante Chroma para reutilizar el índice local.
- **Alternativas descartadas:** Reconstruir los embeddings en cada inicio: aumenta el tiempo de arranque y el consumo de cuota. Usar solo búsqueda literal sin vector store: no captura variantes semánticas en español ni escala bien al crecer la base.
- **Costo:** Si cambian los documentos de la clínica hay que reindexar `vectorstore/`, y la recuperación sigue atada al idioma español de los documentos (ver LIM-01).

## D-03 Validación estricta y defensa en capas

- **Estado:** vigente
- **Contexto:** La entrada del usuario no es de fiar, un filtro único se evade con facilidad y una instrucción en el prompt no garantiza que el modelo obedezca.
- **Decisión:** El servicio valida la entrada en `/consultas` con Pydantic, aplica un filtro anti-inyección de prompt y registra trazas estructuradas con `trace_id` en `logs/auditoria.jsonl`.
- **Alternativas descartadas:** Confiar solo en instrucciones dentro del prompt: el modelo puede ignorarlas ante ataques. Usar únicamente validación de esquema sin filtro ni auditoría: deja pasar órdenes disfrazadas y dificulta rastrear incidentes.
- **Costo:** Las reglas léxicas no detectan órdenes disfrazadas con guiones ni afirmaciones sutiles sin respaldo; lo declaran LIM-02, LIM-03 y LIM-04, con revisión manual periódica.

## D-04 Separación de servicios en contenedores

- **Estado:** vigente
- **Contexto:** La interfaz web (`interfaz/`) es una pieza de presentación y no debe tener acceso directo al modelo ni a la clave de API.
- **Decisión:** `servicio/` (API) e `interfaz/` (web) corren en contenedores separados mediante `compose.yaml`, comunicándose por la red interna.
- **Alternativas descartadas:** Empaquetar todo en una sola imagen: la interfaz heredaría acceso al entorno y a la clave del modelo. Servir una página estática desde la API: no ejercita la comunicación entre servicios ni aísla responsabilidades.
- **Costo:** Hay dos imágenes que construir y mantener, y el arranque de la interfaz depende de que la API esté sana.

## D-05 Documentación de la API generada y comprobada

- **Estado:** vigente
- **Contexto:** Una referencia de API escrita a mano se desactualiza sin que nadie lo note cuando cambian las rutas, los esquemas o los mensajes de error.
- **Decisión:** `docs/api.md` se genera ejecutando ejemplos reales contra el servicio mediante `generar_api_md.py`, y `python generar_api_md.py --comprobar` falla si el documento está desactualizado.
- **Alternativas descartadas:** Mantener `docs/api.md` a mano: termina divergiendo del comportamiento real. Depender solo de `/docs` de FastAPI: no muestra ejemplos ejecutables por entorno ni respuestas reales de casos de borde.
- **Costo:** Cada operación nueva exige un ejemplo en `ejemplos_api.py`, y las notas específicas de uso (como la tabla de `/salud` o los comandos de PowerShell) se mantienen en `generar_api_md.py`.
