"""S04 · Ficha de un producto propio con últimas unidades."""

from urllib.parse import urlencode

import pytest
from playwright.sync_api import Page, expect

from tests.conftest import _post


@pytest.fixture
def producto_ultimas_unidades(servidor):
    producto = {
        "name": "Taza QA del catálogo",
        "description": "Taza sintética de cerámica",
        "price": 120.00,
        "category": "Hogar",
        "stock": 3,
    }
    [producto_id] = _post(f"{servidor}/api/test/seed", {"products": [producto]})["products"]
    return producto_id, producto


def test_tarjeta_y_detalle_muestran_los_datos_del_producto(
    page: Page, producto_ultimas_unidades,
):
    # CA-03.1, CA-05.1 y CA-05.2. Los esperados salen del fixture y de §4.1.
    producto_id, producto = producto_ultimas_unidades
    nombre = producto["name"]
    precio = f'${producto["price"]:,.2f}'
    imagen_hogar = "/static/img/4.svg"

    page.goto("/?" + urlencode({"search": nombre}))
    tarjeta = page.get_by_test_id("product-card")
    expect(tarjeta).to_have_count(1)
    enlace = tarjeta.get_by_role("link", name=nombre, exact=True)
    expect(enlace).to_be_visible()
    expect(tarjeta.get_by_text(precio, exact=True)).to_be_visible()
    expect(tarjeta.get_by_role("button", name=f"Agregar {nombre} al carrito")).to_be_enabled()
    imagen = tarjeta.locator("img")
    expect(imagen).to_have_attribute("src", imagen_hogar)
    expect(imagen).not_to_have_js_property("naturalWidth", 0)

    enlace.click()
    expect(page).to_have_url(f"/productos/{producto_id}")
    detalle = page.locator("#product")
    expect(detalle.get_by_role("heading", name=nombre, exact=True)).to_be_visible()
    expect(detalle.get_by_text(producto["description"], exact=True)).to_be_visible()
    expect(detalle.get_by_text(precio, exact=True)).to_be_visible()
    expect(detalle.get_by_text(producto["category"], exact=True)).to_be_visible()
    expect(detalle.get_by_text(f'Disponibles: {producto["stock"]}', exact=True)).to_be_visible()
    expect(detalle.get_by_text("¡Últimas unidades!", exact=True)).to_be_visible()
    imagen = detalle.locator("img")
    expect(imagen).to_have_attribute("src", imagen_hogar)
    expect(imagen).not_to_have_js_property("naturalWidth", 0)
