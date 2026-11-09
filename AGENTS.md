# Instrucciones para agentes · QA Commerce Lab

App ficticia de e-commerce para practicar QA. **Los defectos sembrados son intencionales:** no corrijas la app; escribe la prueba que los detecta.

## Comandos

- Entorno: `python -m venv .venv` y `pip install -r requirements-dev.txt`
- App: `uvicorn app.main:app --reload` (documentación de la API en `/docs`)
- Pruebas: `pytest` · web: `pytest tests/web` · API: `pytest tests/api`
- Móvil: `pytest tests/mobile` (requiere el emulador encendido y `appium` corriendo; si no, se omiten)

## Reglas

- No modifiques `app/` ni `mobile/` salvo que te lo pidan explícitamente.
- El resultado esperado de cada prueba sale de `docs/requisitos.md` (cita la HU, el CA o la RN en un comentario), nunca de lo que responde la app hoy.
- Si una prueba falla por un defecto de la app, no cambies la aserción: márcala con `@pytest.mark.xfail(strict=True, reason="BUG-xx: ...")`.
- Nada de `time.sleep`: usa aserciones que esperan (`expect` en Playwright, `WebDriverWait` en Appium).
- Datos de prueba: solo sintéticos (`data/generador.py`, dominio `example.com`). Nunca datos personales reales.
- Al terminar, ejecuta las pruebas que tocaste e informa el comando y el resultado.

## Dónde está cada cosa

- `tests/web/pages/`: Page Objects web · `tests/mobile/pantallas.py`: Screen Objects de la app Android
- `tests/api/contrato.py`: `validar()` contra `/openapi.json`
- `integradora/`: estrategia, defectos y bitácora de IA del equipo
