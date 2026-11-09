"""Lab 7.1 · Flujo de compra en la app nativa con Screen Objects y datos sintéticos."""
import pytest

from tests.mobile.pantallas import CatalogoScreen, LoginScreen

pytestmark = pytest.mark.mobile


def test_cliente_sintetico_inicia_sesion(driver, servidor_movil, cliente_sintetico_movil):  # ejemplo
    LoginScreen(driver).iniciar_sesion(servidor_movil, cliente_sintetico_movil["email"],
                                       cliente_sintetico_movil["password"])

    catalogo = CatalogoScreen(driver).esperar_carga()
    assert catalogo.usuario() == cliente_sintetico_movil["name"]


# TODO Lab 7.1: el flujo completo con el producto 2 del dataset (stock 5):
#   iniciar sesión → buscarlo → agregarlo 2 veces → abrir el carrito →
#   verificar cantidad, subtotal, envío y total con un oráculo propio (HU-07, RN-08) →
#   aumentar la cantidad y verificar el nuevo total.
