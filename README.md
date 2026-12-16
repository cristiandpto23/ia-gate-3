# Servicio IA Modular con RAG — Centro Odontológico Perla del Norte (Gate 3)

Servicio RAG en Python para responder consultas de pacientes del Centro Odontológico Perla del Norte a partir de su base de conocimiento en Markdown.
Incluye citación obligatoria de fuentes, filtro anti-inyección de prompt, observabilidad estructurada con `trace_id` en disco, telemetría de latencia y costo estimado, y punto de supervisión humana con LangGraph.
Expone `GET /salud` y `POST /consultas` (recibe `{"pregunta": "..."}`), documentadas en `127.0.0.1:8000` (ruta `/docs`).

## Requisitos

- Python 3.12 o superior (compatible con Python 3.10+).
- Una clave de API de Gemini (`GEMINI_API_KEY`), opcional en modo simulado.
- Docker y Docker Compose (`docker compose version`) con los puertos `8000` y `8080` libres.

## Instalación

Clona el repositorio, entra a la carpeta raíz y prepara el entorno virtual:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

En Windows (PowerShell), la activación es `.venv\Scripts\activate`. Si solo quieres instalar las dependencias de ejecución sin pruebas, usa `requirements.txt` (o `uv sync`).

## Configuración

Copia `.env.example` a `.env` y completa las variables de entorno:

```env
GEMINI_API_KEY=
ENTORNO=desarrollo
MODELO=simulado
PERMITIR_RESPALDO=0
```

- `GEMINI_API_KEY` (secreto): clave de API de Gemini (necesaria para consultas con el modelo real; si se deja vacía en modo simulado, los servicios arrancan igual y `/salud` informa `"sin clave"`).
- `ENTORNO` (configuracion): entorno de ejecución (por defecto `desarrollo`).
- `MODELO` (configuracion): modo del asistente (`simulado` por defecto, o `real` para usar Gemini).
- `PERMITIR_RESPALDO` (configuracion): `0` por defecto; con `1` permite usar respuestas simuladas si falla el modelo real.

No compartas ni subas `.env`; está excluido de Git junto con `.venv/` y `vectorstore/`.

## Uso paso a paso

Con el entorno virtual activo y desde la raíz del proyecto:

### 1. Indexar el corpus en Chroma
Construye el índice vectorial persistido en `vectorstore/` a partir de los documentos en `data/knowledge_base/`:

```powershell
python indexar_corpus.py
```

Para actualizar incrementalmente un único archivo modificado sin reconstruir todo el índice (indicando el nombre del documento dentro de `data/knowledge_base/`):

```powershell
python indexar_corpus.py NOMBRE_ARCHIVO
```

### 2. Ejecutar el servicio RAG de punta a punta
Reconecta el índice persistido (sin reconstruirlo), ejecuta una consulta real con citas de fuente, guarda las trazas JSON con `trace_id` en `logs/auditoria.jsonl` y valida el punto de supervisión humana (`interrupt()` / `Command`):

```powershell
python servicio_rag.py
```

### 3. Medir latencia y costo por consulta
Ejecuta la batería de consultas de telemetría sobre `vectorstore/` (comparando distintos valores de `k`) y guarda los tiempos por etapa, consumo de tokens y `costo_estimado_usd` en `registros_latencia_costo.jsonl`:

```powershell
python registro_rag.py
```

### 4. Verificación funcional y pruebas automatizadas
Para correr el ensayo funcional con modelo simulado (sin consumo de cuota):

```powershell
python ensayo_gate2.py
```

Para validar los cuatro criterios no compensables del Gate 2 sobre el servicio real:

```powershell
python -m pytest test_gate2.py -v
```

### 5. Evaluación de recuperación, decisión y gobernanza
Scripts de soporte para evaluación sobre el corpus, decisión de personalización y control de riesgos/prompts:

```powershell
python docs/docs-gate2/evaluacion_recuperacion.py
python docs/docs-gate2/decision.py
python docs/docs-gate2/matriz_riesgos.py
python docs/docs-gate2/registro_prompts.py
```

## Pruebas

Para ejecutar la suite completa de pruebas sin consumo de API:

```bash
python -m pytest -q
```

## Cómo arrancar

**Nota previa:** asegúrate de haber ejecutado `python indexar_corpus.py` al menos una vez para generar `vectorstore/` antes de construir la imagen de la API.

Con Docker Compose:

```bash
docker compose up -d --build
```

Sin contenedor (desarrollo local):

```bash
python -m uvicorn servicio.main:app --port 8000
```

Cuando termine, la solución queda disponible en estas direcciones:

- API y su documentación: `127.0.0.1:8000` (documentación en `/docs` y estado en `/salud`)
- Interfaz web: `127.0.0.1:8080` (estado en `/salud`)

## Cómo comprobar que funciona

1. `docker compose ps` debe mostrar `api` e `interfaz` en estado `healthy`.
2. Desde la terminal, `curl http://127.0.0.1:8000/salud` debe devolver `"estado":"ok"` (en modo simulado informa `"modelo":"sin clave"`).
3. Abre `127.0.0.1:8080` en el navegador, escribe una consulta sobre los documentos de la clínica y envíala: debe aparecer una respuesta con sus fuentes.
4. Para ejecutar la verificación automática del stack (`STK-1` a `STK-7`) y la batería de `casos.py` (con los puertos `8000` y `8080` libres tras detener los contenedores):

   ```powershell
   uv run python verificar_stack.py
   ```

   Debe terminar con `"7 de 7 comprobaciones cumplidas"`.

## Cómo detener

```bash
docker compose down
```

## Decisiones

El detalle de cada una, con las alternativas descartadas y lo que cuesta, está en `docs/decisiones.md`.

- **Modelo simulado por omisión (D-01):** `MODELO=simulado` permite levantar, probar y evaluar el servicio localmente sin exponer ni requerir `GEMINI_API_KEY`.
- **Base de conocimiento en Markdown e índice local (D-02):** los documentos de la clínica viven en `data/knowledge_base/` y se indexan en `vectorstore/` con Chroma para no reconstruir embeddings en cada arranque.
- **Validación estricta y defensa en capas (D-03):** el servicio valida la entrada en `/consultas` con Pydantic, aplica filtro anti-inyección de prompt y registra trazas estructuradas con `trace_id` en `logs/auditoria.jsonl`.
- **Separación de servicios en contenedores (D-04):** la API (`servicio/`) y la interfaz web (`interfaz/`) corren en contenedores separados mediante `compose.yaml`.
- **Documentación de la API generada y comprobada (D-05):** `docs/api.md` se genera ejecutando ejemplos reales contra el servicio mediante `generar_api_md.py`, y `python generar_api_md.py --comprobar` falla si está desactualizado.

## Limitaciones

Cada una está en `docs/limitaciones.md`, con su origen, su efecto y lo que se decidió.

- **LIM-01. Cobertura limitada de otros idiomas o sinónimos.** En modo simulado o fuera del vocabulario habitual en español del manual, las respuestas pueden quedar incompletas.
- **LIM-02. Una orden disfrazada con guiones evade el filtro de entrada.**
- **LIM-03. No detecta una afirmación agregada** a una respuesta correcta.
- **LIM-04. No detecta cifras escritas en letras.**
- El endpoint `/consultas` atiende peticiones independientes y no conserva historial conversacional entre llamadas.
- Las pruebas que evalúan el pipeline completo con el modelo real (`test_gate2.py`) requieren una `GEMINI_API_KEY` válida y conexión a la API.

## Problemas frecuentes

- **`Bind for 0.0.0.0:8000 failed: port is already allocated` (o `Errno 10048` en Windows):** Otro programa o contenedor usa el puerto `8000`. Detenlo o cambia el número de la izquierda en `ports` dentro de `compose.yaml`.
- **`/salud` indica `"sin clave"`:** Es normal si no definiste `GEMINI_API_KEY` en `.env`. Si ya la definiste, recrea los contenedores con `docker compose up -d`.
- **La interfaz responde 502:** La API no está disponible; revisa sus registros con `docker compose logs api`.

## Estructura

```text
.
├── compose.yaml                    # Orquestación de los servicios api e interfaz
├── Dockerfile                      # Imagen de la API FastAPI con salud y usuario no root
├── interfaz/                       # Interfaz web mínima en FastAPI (Dockerfile, código y dependencias)
├── servicio/                       # API FastAPI y esquema de consultas/errores
├── casos.py                        # Tabla de casos de prueba contra la API
├── verificar_stack.py              # Verificación automática del stack (STK-1 a STK-7)
├── indexar_corpus.py               # Chunking, embeddings, persistencia y actualización incremental en vectorstore/
├── servicio_rag.py                 # Servicio RAG, filtro anti-inyección, logs y supervisión humana
├── registro_rag.py                 # Telemetría de latencia por etapa, tokens y costo estimado
├── ensayo_gate2.py                 # Ensayo funcional del pipeline sin consumo de API
├── test_gate2.py                   # Suite pytest de los 4 criterios no compensables
├── logs/                           # Trazas estructuradas correlacionadas por trace_id (auditoria.jsonl)
├── registros_latencia_costo.jsonl  # Registro operativo de tiempos, tokens y costo en USD
├── data/knowledge_base/            # Corpus Markdown de la clínica (horarios, citas, urgencias, etc.)
├── docs/                           # Verificación cruzada (docs/verificacion_cruzada.md) y entregables del Gate 2 (docs/docs-gate2/)
├── src/                            # Módulos y prácticas de bloques anteriores
├── .env.example                    # Plantilla de configuración local
├── pyproject.toml                  # Metadatos y dependencias del paquete
└── requirements.txt                # Instalación reproducible con pip
```
