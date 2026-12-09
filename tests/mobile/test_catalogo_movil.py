# Cobertura nativa revisada en S07. Comprueba el rechazo de un login inválido,
# la búsqueda por nombre y la etiqueta y el botón del producto agotado.
# El xfail conserva el incumplimiento observado de CA-03.3.

"""Lab 6.3 · Solución: login inválido, búsqueda y producto agotado en la app Android."""
import pytest

from tests.mobile.conftest import por_descripcion, por_id
from tests.mobile.pantallas import CatalogoScreen, LoginScreen

pytestmark = pytest.mark.mobile


def test_login_con_contrasena_incorrecta(driver, servidor_movil):  # CA-02.2
    login = LoginScreen(driver)
    login.iniciar_sesion(servidor_movil, "ana.garcia@example.com", "mala1234")

    assert login.error() == "Correo o contraseña incorrectos"
    assert driver.find_elements(*por_id("catalog_info")) == []


def test_buscar_teclado(driver, servidor_movil):
    LoginScreen(driver).iniciar_sesion(servidor_movil, "ana.garcia@example.com", "Password123")

    nombres = CatalogoScreen(driver).esperar_carga().buscar("Teclado")

    assert nombres and all("Teclado" in n for n in nombres)
    assert driver.find_element(*por_id("catalog_info")).text == f"{len(nombres)} productos"


@pytest.mark.xfail(strict=True, reason="BUG: en la app, 'Agregar' sigue habilitado en un producto agotado (CA-03.3)")
def test_producto_agotado_no_se_puede_agregar(driver, servidor_movil):
    LoginScreen(driver).iniciar_sesion(servidor_movil, "ana.garcia@example.com", "Password123")

    nombres = CatalogoScreen(driver).esperar_carga().buscar("Disco SSD")

    assert nombres == ["Disco SSD Externo 1 TB"]
    assert driver.find_element(*por_id("item_status")).text == "Agotado"
    agregar = driver.find_element(*por_descripcion("Agregar Disco SSD Externo 1 TB al carrito"))
    assert not agregar.is_enabled()
