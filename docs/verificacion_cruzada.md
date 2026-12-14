# Verificación cruzada del despliegue

Revisor: Cristian Ahumada (autorrevisión)
Repositorio revisado: git@github.com:cristiandpto23/ia-gate-3.git (rama feature/bloque-38)
Fecha: 2026-12-14
Se siguió únicamente: README.md

## Resultado por criterio

- VC-1 (clon limpio): PASA - clonado en una carpeta nueva y sin archivos locales mediante `git clone -b feature/bloque-38 git@github.com:cristiandpto23/ia-gate-3.git prueba-limpia`, logrando construir y ejecutar todo desde cero.
- VC-2 (configuración documentada): PASA - existe `.env.example` con `GEMINI_API_KEY` y `ENTORNO`, y el `README.md` explica qué valores completar y cómo responde `/salud` si la clave queda vacía.
- VC-3 (arranque con un comando): PASA - tras ejecutar `python indexar_corpus.py`, `docker compose up -d --build` (y la comprobación `STK-2` de `verificar_stack.py`) levantó los servicios `api` e `interfaz` sin errores.
- VC-4 (servicios sanos y alcanzables): PASA - `docker compose ps` mostró `perla-del-norte-api-1` e `perla-del-norte-interfaz-1` en estado `healthy`; `http://127.0.0.1:8000/salud` respondió `{'estado': 'ok', 'entorno': 'desarrollo', 'modelo': 'configurado'}` y `http://127.0.0.1:8080/salud` respondió `{"estado": "ok", "api": "http://api:8000"}`.
- VC-5 (comportamiento verificable): PASA - `uv run python verificar_stack.py` aprobó 7 de 7 comprobaciones (`STK-1` a `STK-7`) y 12 de 12 casos en la API (`STK-6`).
- VC-6 (sin secretos y apagado limpio): PASA - `git check-ignore -v .env` confirmó la exclusión (`.gitignore:179:*.env    .env`), y tras `docker compose down` (y `STK-7`), `docker compose ps` no mostró contenedores activos del proyecto.

## Hallazgos

- Hallazgo 1 (documentación / pruebas locales): al seguir el paso 4 del `README.md` en el clon limpio tras instalar con `python -m pip install -r requirements.txt`, el comando `python -m pytest test_gate2.py -v` falló con `No module named pytest`.
  Decisión: aceptado - se mantiene `pytest` fuera de `requirements.txt` para no incluir herramientas de testing en la imagen de producción, y se documenta en el `README.md` que para pruebas locales con `pip` debe instalarse `pytest` aparte (o ejecutarse con `uv`).
