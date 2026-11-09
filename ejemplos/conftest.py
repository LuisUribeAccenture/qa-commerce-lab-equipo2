"""Reutiliza las fixtures de tests/ para poder ejecutar los ejemplos."""
from tests.api.conftest import api, api_ana  # noqa: F401
from tests.conftest import servidor  # noqa: F401
from tests.web.conftest import base_url, reiniciar_app  # noqa: F401
