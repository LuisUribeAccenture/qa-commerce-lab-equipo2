# Lab 8.2. Reúne ejemplos didácticos para buscar oráculos, esperas y datos débiles.
# Sus casos permiten cotejar los hallazgos de los tres revisores con el código.

"""Lab 7.3 · Pruebas generadas por un agente, para revisar con su Skill.

Pasan (una se omite), pero tienen problemas. No están en tests/: pytest no las ejecuta.
Para probarlas: pytest ejemplos/pruebas_para_revisar.py
"""
import time

import pytest
from playwright.sync_api import Page

from tests.web.conftest import iniciar_sesion
from tests.web.pages.paginas import CarritoPage, ProductoPage


def test_ver_orden(api_ana):
    res = api_ana.get("/api/orders/1")
    assert res.status_code == 200


def test_agregar_al_carrito(api_ana):
    res = api_ana.post("/api/cart/items", json={"product_id": 4, "quantity": 2})
    assert res.status_code == 200
    assert res.json()["subtotal"] == res.json()["subtotal"]


def test_cantidad_maxima(api_ana):
    res = api_ana.post("/api/cart/items", json={"product_id": 4, "quantity": 11})
    assert res.status_code in (200, 400)


def test_total_del_carrito(page: Page):
    iniciar_sesion(page, "ana.garcia@example.com", "Password123")
    ProductoPage(page).abrir(4).agregar(2)
    carrito = CarritoPage(page).abrir()
    time.sleep(2)
    assert "$" in carrito.total.inner_text()


@pytest.mark.skip
def test_cupon_bienvenida(api_ana):
    api_ana.post("/api/cart/items", json={"product_id": 4, "quantity": 1})
    res = api_ana.post("/api/cart/coupon", json={"code": "BIENVENIDA10"})
    assert res.json()["discount"] == 129.9


def test_registro(api):
    res = api.post("/api/auth/register", json={
        "name": "Juan Pérez", "email": "juan.perez@gmail.com", "password": "Password123",
        "password_confirm": "Password123", "birth_date": "1990-01-01"})
    assert res.ok
