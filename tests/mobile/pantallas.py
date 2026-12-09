# Lab 7.1. Completa los Screen Objects de catálogo y carrito a partir del árbol
# Android. Prioriza identificadores accesibles y vuelve a localizar elementos
# mientras espera que cambien el contador o el total.

"""Screen Objects de la app Android: el patrón Page Object aplicado a pantallas móviles.

Cada clase expone lo que el usuario hace y ve en una pantalla y esconde los localizadores.
Las acciones que llaman a la API esperan a que la pantalla cambie con esperar(), que vuelve
a buscar los elementos en cada intento (nunca guarda referencias que pueden quedar obsoletas).
"""
import re

from tests.mobile.conftest import esperar, ocultar_teclado, por_descripcion, por_id


def pesos(valor: float) -> str:
    """Formato de dinero de la app: $1,299.00"""
    return f"${valor:,.2f}"


def texto(d, localizador) -> str:
    """Lectura directa: para usar dentro de las condiciones de esperar()."""
    return d.find_element(*localizador).text


def elemento(d, localizador):
    """Espera a que el elemento exista (y cierra el aviso del sistema si aparece)."""
    return esperar(d, lambda drv: drv.find_element(*localizador))


def leer(d, localizador) -> str:
    return elemento(d, localizador).text


def escribir(d, localizador, valor: str) -> None:
    elemento(d, localizador).clear()
    elemento(d, localizador).send_keys(valor)


class LoginScreen:
    def __init__(self, driver):
        self.driver = driver

    def iniciar_sesion(self, servidor: str, email: str, password: str) -> None:
        escribir(self.driver, por_descripcion("Servidor"), servidor)
        escribir(self.driver, por_descripcion("Correo electrónico"), email)
        escribir(self.driver, por_descripcion("Contraseña"), password)
        ocultar_teclado(self.driver)
        elemento(self.driver, por_descripcion("Entrar")).click()

    def error(self) -> str:
        """Espera a que aparezca el mensaje de error y lo devuelve."""
        return esperar(self.driver, lambda d: texto(d, por_id("login_error")) or None)


class CatalogoScreen:
    def __init__(self, driver):
        self.driver = driver

    def esperar_carga(self) -> "CatalogoScreen":
        esperar(self.driver, lambda d: texto(d, por_id("catalog_info")).endswith("productos"))
        return self

    def usuario(self) -> str:
        return leer(self.driver, por_id("catalog_user"))

    def buscar(self, consulta: str) -> list[str]:
        """Busca y devuelve los nombres de los productos que aparecen."""
        antes = leer(self.driver, por_id("catalog_info"))
        escribir(self.driver, por_descripcion("Buscar producto"), consulta)
        ocultar_teclado(self.driver)
        elemento(self.driver, por_descripcion("Buscar")).click()

        def resultados(d):
            if texto(d, por_id("catalog_info")) == antes:
                return None
            # La tupla permite devolver una lista vacía sin que esperar() reintente.
            return ([e.text for e in d.find_elements(*por_id("item_name"))],)

        nombres, = esperar(self.driver, resultados)
        return nombres

    @staticmethod
    def _leer_contador(etiqueta: str) -> int:
        contador = re.fullmatch(r"Carrito \(([0-9]+)\)", etiqueta)
        if contador is None:
            raise ValueError(f"Formato inesperado del contador del carrito: {etiqueta!r}")
        return int(contador[1])

    def carrito(self) -> int:
        return self._leer_contador(leer(self.driver, por_descripcion("Carrito")))

    def agregar(self, nombre: str) -> None:
        boton_carrito = por_descripcion("Carrito")
        antes = self.carrito()
        elemento(self.driver, por_descripcion(f"Agregar {nombre} al carrito")).click()
        esperar(self.driver, lambda d: self._leer_contador(texto(d, boton_carrito)) > antes)

    def abrir_carrito(self) -> "CarritoScreen":
        elemento(self.driver, por_descripcion("Carrito")).click()
        esperar(self.driver, lambda d: texto(d, por_descripcion("Subtotal")).startswith("Subtotal: $"))
        return CarritoScreen(self.driver)


class CarritoScreen:
    def __init__(self, driver):
        self.driver = driver

    def _cantidad_visible(self, d, nombre: str) -> int | None:
        # Cada fila expone un nombre y una cantidad, en el mismo orden.
        nombres = d.find_elements(*por_id("cart_item_name"))
        cantidades = d.find_elements(*por_id("cart_item_qty"))
        if len(nombres) != len(cantidades):
            return None
        for producto, cantidad in zip(nombres, cantidades):
            if producto.text == nombre:
                return int(cantidad.text)
        return None

    def cantidad(self, nombre: str) -> int:
        return esperar(self.driver, lambda d: self._cantidad_visible(d, nombre))

    def subtotal(self) -> str:
        return leer(self.driver, por_descripcion("Subtotal"))

    def envio(self) -> str:
        return leer(self.driver, por_descripcion("Envío"))

    def total(self) -> str:
        return leer(self.driver, por_descripcion("Total"))

    def aumentar(self, nombre: str) -> None:
        self._cambiar_cantidad("Aumentar", nombre)

    def disminuir(self, nombre: str) -> None:
        self._cambiar_cantidad("Disminuir", nombre)

    def _cambiar_cantidad(self, accion: str, nombre: str) -> None:
        antes = self.cantidad(nombre)
        subtotal_anterior = self.subtotal()
        elemento(self.driver, por_descripcion(f"{accion} {nombre}")).click()

        def cambio(d):
            cantidad = self._cantidad_visible(d, nombre)
            if cantidad is None:
                # Al quitar la última unidad desaparece la fila y se actualiza el subtotal.
                return (
                    accion == "Disminuir" and antes == 1
                    and texto(d, por_descripcion("Subtotal")) != subtotal_anterior
                )
            return cantidad != antes

        esperar(self.driver, cambio)
