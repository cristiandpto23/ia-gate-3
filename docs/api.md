# Referencia de la API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: http://127.0.0.1:8000

## GET /salud

Comprobar el servicio.

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |

**Campos de la respuesta**

| Campo | Significado |
|-------|-------------|
| `estado` | `ok` cuando el servicio esta listo para responder. |
| `modelo_activo` | Modo en ejecucion (`simulado` o `real`). |
| `entorno` | Entorno configurado (`desarrollo`, `pruebas`, `produccion`). |
| `modelo` | Indica si el modelo real esta configurado (`configurado` o `sin_clave`). |

**Ejemplos**

#### E-01. El servicio esta listo

```bash
curl -s http://127.0.0.1:8000/salud
```

En Windows PowerShell:

```powershell
python -c "import httpx2; r = httpx2.get('http://127.0.0.1:8000/salud'); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "estado": "ok",
  "modelo_activo": "simulado",
  "entorno": "desarrollo",
  "modelo": "configurado"
}
```

## POST /consultas

Consultar información de la clínica.

Devuelve la respuesta basada en los documentos de la clínica y sus fuentes.

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|-------|-------|-------------|
| `pregunta` | minimo 3 a 500 caracteres | Pregunta del paciente o usuario sobre la clínica, entre 3 y 500 caracteres. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | Entrada invalida. |

**Ejemplos**

#### E-02. Una pregunta que el manual responde

```bash
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Cual es el horario de atencion?"}'
```

En Windows PowerShell:

```powershell
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': 'Cual es el horario de atencion?'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "respuesta": "La atención regular es de lunes a viernes de 10:00 a 13:00 y de 15:00 a 19:00 horas (cerrado en horario de almuerzo de 13:00 a 15:00). Ubicación: Av. Bernardo O'Higgins 1932, depto. 201, Antofagasta. Las citas se agendan al teléfono/WhatsApp +56 9 4066 4999 (lun-vie 10:00-13:00 y 15:00-19:00). La evaluación inicial para pacientes nuevos cuesta $10.000 CLP (gratis con convenio Mantos Blancos). Cambios y cancelaciones requieren al menos 24 horas de anticipación.",
  "fuentes": [
    "horarios.md",
    "citas.md"
  ]
}
```

#### E-03. Una pregunta que el manual no cubre

```bash
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Reparan bicicletas?"}'
```

En Windows PowerShell:

```powershell
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': 'Reparan bicicletas?'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "respuesta": "No encuentro esa información en los documentos de la clínica.",
  "fuentes": []
}
```

#### E-04. Falta el campo pregunta

```bash
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"question": "horario de atencion"}'
```

En Windows PowerShell:

```powershell
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'question': 'horario de atencion'}); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "pregunta",
      "problema": "Field required"
    }
  ]
}
```

## Formato de los errores

Todos los errores tienen la misma forma:

| Campo | Descripcion |
|-------|-------------|
| `codigo` | Código estable del error. |
| `mensaje` | Explicación legible del error. |
| `campos` | Detalle por campo, si aplica. |
