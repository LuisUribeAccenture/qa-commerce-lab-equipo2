"""Lab 7.2 · El mismo flujo en mobile web: Playwright emulando un Pixel 7.

La emulación ajusta el viewport, el user agent, el toque y la escala de pantalla.
El navegador sigue siendo el Chromium de escritorio: no reemplaza probar en un teléfono real.
"""
import pytest
from playwright.sync_api import Page, expect

from tests.web.pages.paginas import LoginPage

DISPOSITIVO = "Pixel 7"


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, playwright):
    return {**browser_context_args, **playwright.devices[DISPOSITIVO]}


def test_login_en_el_telefono(page: Page, cliente_sintetico):  # ejemplo
    LoginPage(page).abrir().iniciar_sesion(cliente_sintetico["email"], cliente_sintetico["password"])

    expect(page).to_have_url("/")
    assert page.viewport_size["width"] < 760  # se aplica el diseño para pantallas chicas
    expect(page.locator("#user-name")).to_have_text(cliente_sintetico["name"])


# TODO Lab 7.2: el mismo flujo del Lab 7.1 con los Page Objects de tests/web/pages:
#   agregar 2 unidades del producto 2 del dataset → carrito → verificar subtotal, envío y total.
