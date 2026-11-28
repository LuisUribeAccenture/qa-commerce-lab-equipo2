"""Lab 7.1 · Comprobar los Screen Objects sin dispositivo, con el árbol de cada pantalla.

Corren en cualquier equipo con el entorno de la sesión 4: no necesitan emulador ni Appium.
Solo comprueban localizadores y lecturas; las acciones se comprueban en el emulador.
Los árboles están en mobile/pantallas/ (XML y captura de cada pantalla).
"""
from tests.mobile.arbol import arbol
from tests.mobile.pantallas import CatalogoScreen


def test_catalogo_muestra_al_cliente():  # ejemplo
    catalogo = CatalogoScreen(arbol("catalogo")).esperar_carga()

    assert catalogo.usuario() == "Zoé Armas"  # el cliente sintético (semilla 19)


# TODO Lab 7.1: el contador del carrito en "catalogo" y en "catalogo_busqueda".
# TODO Lab 7.1: las lecturas de CarritoScreen en "carrito": cantidad, subtotal, envío y total.
#   El esperado sale de la captura mobile/pantallas/carrito.png y del precio del dataset.
