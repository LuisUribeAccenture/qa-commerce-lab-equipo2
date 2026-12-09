# S04, ejercicios 2 y 3. Automatiza búsqueda, filtro, orden, lista vacía y agotado
# sobre el catálogo del Área B. Contrasta texto, cantidad de tarjetas y estado
# del botón con los criterios y datos base mediante aserciones de Playwright.

"""Lab 4.1 · Catálogo, búsqueda y filtros (HU-03, HU-04)."""
import re

import pytest
from playwright.sync_api import Page, expect


def precio(texto: str) -> float:
    return float(re.sub(r"[^\d.]", "", texto))


def test_buscar_por_nombre(page: Page):
    # CA-04.1 y CA-03.4. Coincidencias exactas del seed anterior a la consulta.
    page.goto("/")
    expect(page.locator("#page-info")).to_have_text("Página 1 de 2")
    page.get_by_label("Buscar").fill("Laptop")
    page.get_by_role("button", name="Buscar").click()
    tarjetas = page.get_by_test_id("product-card")
    nombres = tarjetas.get_by_role("heading")
    expect(nombres).to_have_count(4)
    assert set(nombres.all_inner_texts()) == {
        "Laptop Nébula 14",
        "Laptop Titán 16",
        "Mochila para Laptop Urban",
        "Base Refrigerante para Laptop",
    }
    expect(nombres.filter(has_text="Laptop Nébula 13 (2023)")).to_have_count(0)


def test_busqueda_sin_resultados(page: Page):  # CA-04.5
    page.goto("/?search=zzzz")
    expect(page.locator("#results-info")).to_have_text("No encontramos productos para tu búsqueda")
    expect(page.get_by_test_id("product-card")).to_have_count(0)


def test_filtrar_por_categoria(page: Page):
    # CA-04.2. El seed tiene siete productos activos de Audio.
    page.goto("/")
    expect(page.locator("#page-info")).to_have_text("Página 1 de 2")
    page.get_by_label("Categoría").select_option(label="Audio")
    page.get_by_role("button", name="Buscar").click()

    tarjetas = page.get_by_test_id("product-card")
    expect(tarjetas).to_have_count(7)
    expect(tarjetas.locator(".muted")).to_have_text(["Audio"] * 7)


def test_ordenar_por_precio_ascendente(page: Page):
    page.goto("/?sort=price_asc")
    expect(page.get_by_test_id("product-card")).to_have_count(20)
    precios = [precio(t) for t in page.locator(".price").all_inner_texts()]
    assert precios == sorted(precios)


def test_producto_agotado_no_se_puede_agregar(page: Page):  # CA-03.3
    page.goto("/?search=Disco SSD")
    tarjeta = page.get_by_test_id("product-card").filter(has_text="Disco SSD Externo 1 TB")
    expect(tarjeta.get_by_text("Agotado")).to_be_visible()
    expect(tarjeta.get_by_role("button", name=re.compile("Agregar"))).to_be_disabled()


@pytest.mark.parametrize(
    "orden,nombres,precios",
    [
        ("price_asc", ["Laptop Nébula 14", "Laptop Titán 16"], ["$18,999.00", "$32,499.00"]),
        ("price_desc", ["Laptop Titán 16", "Laptop Nébula 14"], ["$32,499.00", "$18,999.00"]),
    ],
    ids=["ascendente", "descendente"],
)
def test_busqueda_filtra_y_ordena_en_la_misma_consulta(page: Page, orden, nombres, precios):
    # CA-04.1 a CA-04.4. El seed también tiene laptops en Accesorios y una inactiva.
    page.goto("/")
    expect(page.locator("#page-info")).to_have_text("Página 1 de 2")
    page.get_by_label("Buscar").fill("Laptop")
    page.get_by_label("Categoría").select_option(label="Computación")
    page.get_by_label("Ordenar por").select_option(orden)
    page.get_by_role("button", name="Buscar").click()

    tarjetas = page.get_by_test_id("product-card")
    expect(tarjetas.get_by_role("heading")).to_have_text(nombres)
    expect(tarjetas.locator(".price")).to_have_text(precios)
    expect(tarjetas.locator(".muted")).to_have_text(["Computación", "Computación"])
