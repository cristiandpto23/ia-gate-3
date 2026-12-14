# Servicio IA Modular con RAG — Centro Odontológico Perla del Norte (Gate 3)

Servicio RAG en Python para responder consultas de pacientes del Centro Odontológico Perla del Norte a partir de su base de conocimiento en Markdown, con citación obligatoria de fuentes, filtro anti-inyección de prompt, observabilidad estructurada con `trace_id` en disco, telemetría de latencia y costo estimado, y punto de supervisión humana con LangGraph.

## Requisitos

- Python 3.12 o superior (compatible con Python 3.10+).
- Una clave de API de Gemini (`GEMINI_API_KEY`).
- Docker y Docker Compose (`docker compose version`) con los puertos `8000` y `8080` libres.

## Configuración

Los ejemplos incluyen comandos para PowerShell en Windows y para una shell de Linux.

1. Clona el repositorio y entra en su carpeta raíz.
2. Crea y activa un entorno virtual (opcional si usas `uv`). En PowerShell:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   En Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Instala las dependencias del proyecto con `pip` (el comando es igual en PowerShell y Linux):

   ```powershell
   python -m pip install -r requirements.txt
   ```

   O con `uv`:

   ```powershell
   uv sync
   ```

4. Copia `.env.example` a `.env` y completa las variables de entorno:

   ```env
   GEMINI_API_KEY=
   ENTORNO=desarrollo
   ```

   - `GEMINI_API_KEY`: clave de API de Gemini (necesaria para responder consultas RAG; si se deja vacía, los servicios arrancan igual y `/salud` informa `"sin clave"`).
   - `ENTORNO`: entorno de ejecución (por defecto `desarrollo`).

   No compartas ni subas `.env`; está excluido de Git junto con `.venv/` y `vectorstore/`.

## Uso paso a paso

Con el entorno virtual activo y desde la raíz del proyecto:

### 1. Indexar el corpus en Chroma
Construye el índice vectorial persistido en `vectorstore/` a partir de los documentos en `data/knowledge_base/`:

```powershell
python indexar_corpus.py
```

Para actualizar incrementalmente un único archivo modificado sin reconstruir todo el índice (por ejemplo, indicando el nombre del documento dentro de `data/knowledge_base/`):

```powershell
python indexar_corpus.py <nombre_archivo>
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

## Cómo arrancar

> **Nota previa:** asegúrate de haber ejecutado `python indexar_corpus.py` al menos una vez para generar `vectorstore/` antes de construir la imagen de la API.

```bash
docker compose up -d --build
```

Cuando termine, la solución queda disponible en estas direcciones:

- API y su documentación: `http://localhost:8000/docs` (estado en `/salud`)
- Interfaz web: `http://localhost:8080` (estado en `/salud`)

## Cómo comprobar que funciona

1. `docker compose ps` debe mostrar `api` e `interfaz` en estado `healthy`.
2. Abre `http://localhost:8080`, escribe una consulta sobre los documentos de la clínica y envíala: debe aparecer una respuesta con sus fuentes.
3. Para ejecutar la verificación automática del stack (`STK-1` a `STK-7`) y la batería de `casos.py` (con los puertos `8000` y `8080` libres tras detener los contenedores):

   ```powershell
   uv run python verificar_stack.py
   ```

   Debe terminar con `"7 de 7 comprobaciones cumplidas"`.

## Cómo detener

```bash
docker compose down
```

## Problemas frecuentes

- **`Bind for 0.0.0.0:8000 failed: port is already allocated`:** Otro programa o contenedor usa el puerto. Detenlo o cambia el número de la izquierda en `ports` dentro de `compose.yaml`.
- **`/salud` indica que falta la clave:** Es normal si no definiste `GEMINI_API_KEY` en `.env`. Si ya la definiste, recrea los contenedores con `docker compose up -d`.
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
