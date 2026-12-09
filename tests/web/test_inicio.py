# S04. Comprueba la paginación del catálogo público desde el navegador.
# El seed fija 38 activos, en páginas de 20 y 18 con enlaces distintos.

"""Ejemplo de prueba web. Úsenla como modelo para las suyas."""
from playwright.sync_api import Page, expect


def test_el_catalogo_muestra_las_dos_paginas(page: Page):
    # CA-03.2 y CA-03.4. El seed fija 38 activos repartidos en 20 y 18.
    page.goto("/")
    expect(page.get_by_role("heading", name="Catálogo")).to_be_visible()
    tarjetas = page.get_by_test_id("product-card")
    expect(tarjetas).to_have_count(20)
    expect(page.locator("#results-info")).to_have_text("38 productos")

    paginacion = page.get_by_role("navigation", name="Paginación")
    expect(paginacion.get_by_text("Página 1 de 2", exact=True)).to_be_visible()
    expect(paginacion.get_by_role("button", name="Anterior")).to_be_disabled()
    primera = tarjetas.get_by_role("heading").all_inner_texts()

    paginacion.get_by_role("button", name="Siguiente").click()
    expect(paginacion.get_by_text("Página 2 de 2", exact=True)).to_be_visible()
    expect(tarjetas).to_have_count(18)
    expect(page.locator("#results-info")).to_have_text("38 productos")
    expect(paginacion.get_by_role("button", name="Siguiente")).to_be_disabled()
    segunda = tarjetas.get_by_role("heading").all_inner_texts()

    assert len(set(primera + segunda)) == 38
    assert {"Reproductor MP3 Clásico", "Laptop Nébula 13 (2023)"}.isdisjoint(primera + segunda)
