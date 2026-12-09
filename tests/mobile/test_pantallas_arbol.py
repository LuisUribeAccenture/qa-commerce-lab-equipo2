# Lab 7.1. Comprueba desde el doble el usuario, el contador y los importes
# del carrito. Los esperados se derivan de capturas y de CA-06.5, HU-09 y RN-08.
# El XML suministra los elementos que se leen.

"""Lab 7.1 · Comprobar los Screen Objects sin dispositivo, con el árbol de cada pantalla.

Corren en cualquier equipo con el entorno de la sesión 4: no necesitan emulador ni Appium.
Solo comprueban localizadores y lecturas; las acciones se comprueban en el emulador.
Los árboles están en mobile/pantallas/ (XML y captura de cada pantalla).
"""
from decimal import Decimal

from tests.mobile.arbol import arbol
from tests.mobile.pantallas import CarritoScreen, CatalogoScreen


def test_catalogo_muestra_al_cliente():  # ejemplo
    catalogo = CatalogoScreen(arbol("catalogo")).esperar_carga()

    assert catalogo.usuario() == "Zoé Armas"  # el cliente sintético (semilla 19)


def test_catalogo_muestra_el_contador_del_carrito():
    # CA-06.5. Las capturas muestran 0 unidades al inicio y 2 tras agregar el producto.
    assert CatalogoScreen(arbol("catalogo")).carrito() == 0
    assert CatalogoScreen(arbol("catalogo_busqueda")).carrito() == 2


def test_carrito_muestra_cantidad_y_totales():
    carrito = CarritoScreen(arbol("carrito"))
    nombre = "Producto de prueba 2 Segundo"
    cantidad = 2  # CA-07.1. Cantidad visible en carrito.png.
    precio_unitario = Decimal("10447.71")  # Precio del dataset visible en catalogo_busqueda.png.
    subtotal = precio_unitario * cantidad  # CA-09.2.
    total = subtotal  # CA-09.4. Sin descuento y con envío gratis según RN-08.

    assert carrito.cantidad(nombre) == cantidad
    assert carrito.subtotal() == f"Subtotal: ${subtotal:,.2f}"
    assert carrito.envio() == "Envío: Gratis"  # CA-09.3 y RN-08. El subtotal supera $999.00.
    assert carrito.total() == f"Total: ${total:,.2f}"
