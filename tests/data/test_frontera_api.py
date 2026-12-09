# Lab 3.2. Parametriza paginación, aviso de stock y búsqueda con datos propios.
# Verifica tamaños e IDs, prueba los tres rechazos de registro con fecha fija
# y limita el xfail de BUG-06 al aviso que falta en un detalle válido con cero.

"""Pruebas de frontera contra la API usando los datos de data/frontera.py (Lab 3.2).

Una prueba que falla por un defecto real de la aplicación NO se modifica para que pase:
se reporta el defecto y la prueba se marca como fallo esperado (xfail) con la referencia.
"""
from datetime import date

import pytest

from app.routes import auth
from data import frontera
from data.generador import FECHA_REFERENCIA, cargar_en_app, generar_invalidos

ADDRESS = {"street": "Calle 1", "neighborhood": "Centro", "city": "Monterrey", "state": "Nuevo León",
           "postal_code": "64000", "phone": "8112345678"}


def ids(casos):
    return [c[2] for c in casos]


# ---------- Área A · Cuentas ----------
@pytest.mark.parametrize("password,valido,desc", frontera.contrasenas(), ids=ids(frontera.contrasenas()))
def test_registro_contrasena(client, password, valido, desc):
    res = client.post("/api/auth/register", json={
        "name": "Cliente Prueba", "email": "frontera@example.com", "password": password,
        "password_confirm": password, "birth_date": "1990-01-01"})
    assert res.status_code == (201 if valido else 400)
    if not valido:
        assert "password" in res.json()["errors"]


@pytest.mark.parametrize("nacimiento,valido,desc", frontera.fechas_nacimiento(), ids=ids(frontera.fechas_nacimiento()))
def test_registro_mayoria_de_edad(client, nacimiento, valido, desc):
    res = client.post("/api/auth/register", json={
        "name": "Cliente Prueba", "email": "edad@example.com", "password": "Password123",
        "password_confirm": "Password123", "birth_date": nacimiento})
    assert res.status_code == (201 if valido else 400)


# ---------- Área C · Carrito ----------
CASOS_CANTIDAD = [
    pytest.param(*c, marks=pytest.mark.xfail(strict=True, reason="BUG-01: la API acepta 11 unidades (RN-05)"))
    if c[0] == 11 else c
    for c in frontera.cantidades()
]


@pytest.mark.parametrize("cantidad,valido,desc", CASOS_CANTIDAD, ids=ids(frontera.cantidades()))
def test_cantidad_en_carrito(auth_client, cantidad, valido, desc):
    # Producto 4 (Teclado Mecánico Kappa) tiene 35 unidades: el stock no interfiere
    res = auth_client.post("/api/cart/items", json={"product_id": 4, "quantity": cantidad})
    assert res.status_code == (200 if valido else 400)


# ---------- Área D · Checkout ----------
@pytest.mark.parametrize("cp,valido,desc", frontera.codigos_postales(), ids=ids(frontera.codigos_postales()))
def test_checkout_codigo_postal(auth_client, cp, valido, desc):
    auth_client.post("/api/cart/items", json={"product_id": 4, "quantity": 1})
    res = auth_client.post("/api/orders", json={"address": {**ADDRESS, "postal_code": cp}})
    assert res.status_code == (201 if valido else 400)


@pytest.mark.parametrize("tel,valido,desc", frontera.telefonos(), ids=ids(frontera.telefonos()))
def test_checkout_telefono(auth_client, tel, valido, desc):
    auth_client.post("/api/cart/items", json={"product_id": 4, "quantity": 1})
    res = auth_client.post("/api/orders", json={"address": {**ADDRESS, "phone": tel}})
    assert res.status_code == (201 if valido else 400)


# ---------- Área B · Catálogo ----------
@pytest.mark.parametrize("caso,valida,desc", frontera.paginas(), ids=ids(frontera.paginas()))
def test_paginacion_catalogo(client, caso, valida, desc):
    total, pagina_inicial, tamanios = caso
    prefijo = "Catálogo Frontera B"
    productos = [{"name": f"{prefijo} {i + 1}", "price": 100} for i in range(total)]
    productos.append({"name": f"{prefijo} inactivo", "price": 100, "active": False})
    creados = cargar_en_app({"products": productos}, client)["products"]

    if not valida:
        res = client.get("/api/products", params={"search": prefijo, "page": pagina_inicial})
        assert res.status_code == 422
        assert res.json()["detail"][0]["loc"] == ["query", "page"]
        return

    vistos = []
    for pagina, tamanio in enumerate(tamanios, start=pagina_inicial):
        res = client.get("/api/products", params={
            "search": prefijo, "page": pagina, "sort": "price_asc",
        })
        assert res.status_code == 200
        datos = res.json()
        assert (datos["page"], datos["page_size"], datos["total"]) == (pagina, 20, total)
        assert len(datos["items"]) == tamanio
        vistos.extend(producto["id"] for producto in datos["items"])

    assert sorted(vistos) == sorted(creados[:-1])


class AvisoStockCeroOmitido(AssertionError):
    """El detector de BUG-06 recibió un detalle válido con stock cero y sin aviso."""


casos_existencias = [
    pytest.param(
        stock, aviso, desc,
        marks=pytest.mark.xfail(
            strict=True,
            raises=AvisoStockCeroOmitido,
            reason="BUG-06: CA-05.2 incluye el stock 0 en el detalle",
        ),
    ) if stock == 0 else (stock, aviso, desc)
    for stock, aviso, desc in frontera.existencias()
]


@pytest.mark.parametrize("stock,aviso,desc", casos_existencias, ids=ids(frontera.existencias()))
def test_detalle_ultimas_unidades(client, stock, aviso, desc):
    creado = cargar_en_app({"products": [{
        "name": "Taza Frontera B", "price": 100, "stock": stock,
    }]}, client)["products"][0]

    res = client.get(f"/api/products/{creado}")

    assert res.status_code == 200
    datos = res.json()
    assert datos["stock"] == stock
    if stock == 0:
        assert datos["available"] is False
        if datos["low_stock"] is False:
            raise AvisoStockCeroOmitido("El detalle omitió el aviso con stock 0")
    assert datos["low_stock"] is aviso


@pytest.mark.parametrize("consulta,coincide,desc", frontera.busquedas(), ids=ids(frontera.busquedas()))
def test_busqueda_por_nombre(client, consulta, coincide, desc):
    creado = cargar_en_app({"products": [{
        "name": "Taza Frontera B", "description": "Cerámica Frontera B", "price": 100,
    }]}, client)["products"][0]

    res = client.get("/api/products", params={"search": consulta})

    assert res.status_code == 200
    datos = res.json()
    assert [producto["id"] for producto in datos["items"]] == ([creado] if coincide else [])
    assert datos["total"] == int(coincide)


# ---------- Desafío · Clientes inválidos ----------
class FechaDeRegistro(date):
    @classmethod
    def today(cls):
        return FECHA_REFERENCIA


@pytest.mark.parametrize(
    "campo,datos",
    zip(("password", "birth_date", "email"), generar_invalidos(seed=42), strict=True),
    ids=("sin-numero", "menor-de-edad", "correo-mal-formado"),
)
def test_registro_rechaza_clientes_invalidos(client, monkeypatch, campo, datos):
    # CA-01.3 a CA-01.5, RN-02 y RN-03.
    monkeypatch.setattr(auth, "date", FechaDeRegistro)
    solicitud = {**datos, "password_confirm": datos["password"]}

    res = client.post("/api/auth/register", json=solicitud)

    assert res.status_code == 400
    assert set(res.json()["errors"]) == {campo}
    assert "token" not in res.json()
