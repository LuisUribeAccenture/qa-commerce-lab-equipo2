# Lab 7.1. El doble de Appium busca en los XML guardados por accesibilidad o ID.
# Permite verificar localizadores y lecturas sin emulador. El cambio de pantalla
# tras una acción se verifica en el flujo nativo.

"""Un doble de prueba del driver de Appium que lee el árbol de una pantalla guardado en XML.

El árbol es lo mismo que muestra Appium Inspector y lo que devuelve driver.page_source.
Los de mobile/pantallas/ se obtuvieron de la app real en un emulador:

  login.xml               pantalla de inicio de sesión
  catalogo.xml            catálogo recién abierto, con el cliente sintético
  catalogo_busqueda.xml   después de buscar "Producto de prueba 2" y agregarlo 2 veces
  carrito.xml             carrito con 2 unidades de ese producto

Sirve para comprobar sin dispositivo que los localizadores de un Screen Object existen
y que sus lecturas devuelven lo esperado. No sirve para las acciones: tocar un botón
no cambia la pantalla, así que un método que espera un cambio agota su tiempo (20 s).
Las acciones se comprueban en el emulador.

Uso:
  from tests.mobile.arbol import arbol
  catalogo = CatalogoScreen(arbol("catalogo"))
"""
from pathlib import Path
import xml.etree.ElementTree as ET

from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException

PANTALLAS = Path(__file__).resolve().parents[2] / "mobile" / "pantallas"


class ElementoDeArbol:
    """Un nodo del árbol con la parte de la interfaz de WebElement que usan los Screen Objects."""

    def __init__(self, nodo: ET.Element):
        self._nodo = nodo

    @property
    def text(self) -> str:
        return self._nodo.get("text", "")

    def get_attribute(self, nombre: str):
        return self._nodo.get({"contentDescription": "content-desc", "resourceId": "resource-id"}.get(nombre, nombre))

    def is_enabled(self) -> bool:
        return self._nodo.get("enabled") == "true"

    def is_displayed(self) -> bool:
        return self._nodo.get("displayed", "true") == "true"

    # Las acciones no hacen nada: en un árbol guardado, la pantalla no puede cambiar.
    def click(self) -> None: ...
    def clear(self) -> None: ...
    def send_keys(self, *valores) -> None: ...


class DriverDeArbol:
    """Responde find_element y find_elements buscando en el XML, como lo haría Appium."""

    def __init__(self, ruta: Path):
        self.ruta = Path(ruta)
        self._raiz = ET.parse(self.ruta).getroot()

    @property
    def page_source(self) -> str:
        return self.ruta.read_text(encoding="utf-8")

    def find_elements(self, by: str, valor: str) -> list[ElementoDeArbol]:
        if by == AppiumBy.ACCESSIBILITY_ID:
            nodos = [n for n in self._raiz.iter() if n.get("content-desc") == valor]
        elif by == AppiumBy.ID:
            nodos = [n for n in self._raiz.iter() if n.get("resource-id") == valor]
        elif by == AppiumBy.XPATH:
            # ElementTree entiende una parte de XPath: //tag, //*[@attr="valor"] y combinaciones simples
            consulta = "." + valor if valor.startswith("//") else valor
            try:
                nodos = self._raiz.findall(consulta)
            except SyntaxError:
                nodos = [] if " or " in valor else self._fallo_xpath(valor)
        else:
            raise ValueError(f"Estrategia no soportada por el doble: {by}")
        return [ElementoDeArbol(n) for n in nodos]

    def find_element(self, by: str, valor: str) -> ElementoDeArbol:
        encontrados = self.find_elements(by, valor)
        if not encontrados:
            raise NoSuchElementException(f"{by}={valor!r} no está en {self.ruta.name}")
        return encontrados[0]

    def is_keyboard_shown(self) -> bool:
        return False

    def hide_keyboard(self) -> None: ...

    @staticmethod
    def _fallo_xpath(valor):
        raise ValueError(f"XPath demasiado complejo para el doble: {valor}. Prueben con accessibility id o resource-id")


def arbol(pantalla: str) -> DriverDeArbol:
    """Driver doble con el árbol de mobile/pantallas/<pantalla>.xml."""
    return DriverDeArbol(PANTALLAS / f"{pantalla}.xml")
