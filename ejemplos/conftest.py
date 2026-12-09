# Lab 8.2. Hace disponibles las fixtures de la suite para los ejemplos del curso.
# La revisión en paralelo examinó el alcance de esos imports y la preparación que reutilizan.

"""Reutiliza las fixtures de tests/ para poder ejecutar los ejemplos."""
from tests.api.conftest import api, api_ana  # noqa: F401
from tests.conftest import servidor  # noqa: F401
from tests.web.conftest import base_url, reiniciar_app  # noqa: F401
