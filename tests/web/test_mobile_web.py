# Lab 7.2. Ejecuta el smoke del catálogo y el flujo de carrito con el perfil
# iPhone 13 en Chromium. Los totales salen de la semilla 19 y RN-08.
# Las capturas de cada ejecución se guardan en la salida de pytest.

"""Lab 7.2 · El mismo flujo en mobile web: Playwright emulando un iPhone 13.

La emulación ajusta el viewport, el user agent, el toque y la escala de pantalla.
El navegador sigue siendo el Chromium de escritorio: no reemplaza probar en un teléfono real.
"""
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from data.generador import generar_productos
from tests.web.conftest import iniciar_sesion
from tests.web.pages.paginas import CarritoPage, LoginPage, ProductoPage

DISPOSITIVO = "iPhone 13"


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, playwright):
    return {**browser_context_args, **playwright.devices[DISPOSITIVO]}


def test_login_en_el_telefono(page: Page, cliente_sintetico):  # ejemplo
    LoginPage(page).abrir().iniciar_sesion(cliente_sintetico["email"], cliente_sintetico["password"])

    expect(page).to_have_url("/")
    assert page.viewport_size["width"] < 760  # se aplica el diseño para pantallas chicas
    expect(page.locator("#user-name")).to_have_text(cliente_sintetico["name"])


def test_smoke_catalogo_en_mobile_web(page: Page, pytestconfig):
    # CA-04.1, CA-03.3 y verificación parcial de RNF-05.
    page.goto("/")
    expect(page.get_by_role("heading", name="Catálogo")).to_be_visible()
    expect(page.get_by_test_id("product-card")).to_have_count(20)
    assert page.viewport_size["width"] < 760

    page.get_by_role("searchbox", name="Buscar").fill("Disco SSD")
    page.get_by_role("button", name="Buscar").click()
    tarjeta = page.get_by_test_id("product-card")
    expect(tarjeta).to_have_count(1)
    nombre = "Disco SSD Externo 1 TB"
    expect(tarjeta.get_by_role("link", name=nombre, exact=True)).to_be_visible()
    expect(tarjeta.get_by_text("Agotado", exact=True)).to_be_visible()
    expect(tarjeta.get_by_role("button", name=f"Agregar {nombre} al carrito")).to_be_disabled()

    captura = Path(pytestconfig.getoption("--output")) / "mobile_web_catalogo.png"
    page.screenshot(path=captura, full_page=True)


def test_flujo_de_compra_en_mobile_web(page: Page, cliente_sintetico, pytestconfig):
    iniciar_sesion(page, cliente_sintetico["email"], cliente_sintetico["password"])
    ProductoPage(page).abrir(cliente_sintetico["product_ids"][1]).agregar(2)
    carrito = CarritoPage(page).abrir()

    # CA-09.2 a CA-09.4 y RN-08. El flujo no aplica cupones.
    precio_unitario = generar_productos(3, seed=19)[1]["price"]
    subtotal = 2 * precio_unitario
    envio = 0 if subtotal > 999 else 99
    envio_esperado = "Gratis" if envio == 0 else f"${envio:,.2f}"

    expect(carrito.subtotal).to_have_text(f"${subtotal:,.2f}")
    expect(carrito.envio).to_have_text(envio_esperado)
    expect(carrito.total).to_have_text(f"${subtotal + envio:,.2f}")

    captura = Path(pytestconfig.getoption("--output")) / "mobile_web_carrito.png"
    page.screenshot(path=captura, full_page=True)
