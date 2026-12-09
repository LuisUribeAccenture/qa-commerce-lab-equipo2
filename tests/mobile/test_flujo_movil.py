# Lab 7.1. Prepara el flujo nativo con el segundo producto sintético, lo agrega
# dos veces y comprueba cantidad, subtotal, envío y total. Guarda evidencia
# y verifica el recálculo tras aumentar la cantidad.

"""Lab 7.1 · Flujo de compra en la app nativa con Screen Objects y datos sintéticos."""
import pytest

from tests.mobile.conftest import guardar_evidencia
from tests.mobile.pantallas import CatalogoScreen, LoginScreen, pesos

pytestmark = pytest.mark.mobile


def test_cliente_sintetico_inicia_sesion(driver, servidor_movil, cliente_sintetico_movil):  # ejemplo
    LoginScreen(driver).iniciar_sesion(servidor_movil, cliente_sintetico_movil["email"],
                                       cliente_sintetico_movil["password"])

    catalogo = CatalogoScreen(driver).esperar_carga()
    assert catalogo.usuario() == cliente_sintetico_movil["name"]


def test_flujo_de_compra(driver, servidor_movil, cliente_sintetico_movil, request):
    cliente = cliente_sintetico_movil
    producto = cliente["productos"][1]
    nombre = producto["name"]
    precio = producto["price"]

    LoginScreen(driver).iniciar_sesion(servidor_movil, cliente["email"], cliente["password"])
    catalogo = CatalogoScreen(driver).esperar_carga()
    assert catalogo.usuario() == cliente["name"]  # CA-06.1. El cliente debe estar autenticado.

    resultados = catalogo.buscar("Producto de prueba 2")
    assert nombre in resultados

    # CA-06.3 y CA-06.5. Las dos altas se acumulan en el contador de unidades.
    catalogo.agregar(nombre)
    assert catalogo.carrito() == 1
    catalogo.agregar(nombre)
    assert catalogo.carrito() == 2

    carrito = catalogo.abrir_carrito()
    # CA-09.2, RN-08 y CA-09.4. El flujo no aplica ningún cupón.
    subtotal = 2 * precio
    envio = 0 if subtotal > 999 else 99
    envio_esperado = "Gratis" if envio == 0 else pesos(envio)

    assert carrito.cantidad(nombre) == 2  # CA-06.3.
    assert carrito.subtotal() == f"Subtotal: {pesos(subtotal)}"
    assert carrito.envio() == f"Envío: {envio_esperado}"
    assert carrito.total() == f"Total: {pesos(subtotal + envio)}"
    guardar_evidencia(driver, request, "carrito_dos_unidades")

    carrito.aumentar(nombre)
    assert carrito.cantidad(nombre) == 3  # CA-07.1 y RN-05.

    # CA-07.4 y RN-08. El cambio de cantidad recalcula el total y el envío.
    nuevo_subtotal = 3 * precio
    nuevo_envio = 0 if nuevo_subtotal > 999 else 99
    assert carrito.total() == f"Total: {pesos(nuevo_subtotal + nuevo_envio)}"
