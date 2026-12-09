# S07. Usa el inicio de sesión sintético y la apertura del catálogo como
# comprobación mínima del entorno nativo antes de probar el flujo del carrito.

"""Ejemplo de prueba móvil: inicio de sesión y catálogo. Úsenla como modelo para las suyas."""
import pytest

from tests.mobile.conftest import por_id
from tests.mobile.pantallas import CatalogoScreen, LoginScreen

pytestmark = pytest.mark.mobile


def test_login_muestra_el_catalogo(driver, servidor_movil):
    LoginScreen(driver).iniciar_sesion(servidor_movil, "ana.garcia@example.com", "Password123")

    # esperar_carga espera a que responda la API y la pantalla cambie
    catalogo = CatalogoScreen(driver).esperar_carga()
    assert driver.find_element(*por_id("catalog_info")).text == "38 productos"
    assert catalogo.usuario() == "Ana García"
