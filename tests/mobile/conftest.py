# Lab 7.1. Prepara la sesión de Appium, el servidor de prueba y un dataset
# sintético. Centraliza la espera que vuelve a buscar el elemento y la captura
# de evidencia. Los casos nativos se omiten si Appium no está disponible.

"""Fixtures para las pruebas móviles con Appium (app Android de QA Commerce Lab).

Antes de ejecutar:
  1. Emulador encendido (adb devices debe mostrarlo).
  2. Servidor de Appium corriendo: appium
  3. pytest tests/mobile

Si Appium no está corriendo, las pruebas se omiten (skip) en lugar de fallar.
La app se conecta al servidor de pruebas por 10.0.2.2, que es el localhost del equipo
visto desde el emulador.

Con varios dispositivos conectados, elijan uno con ANDROID_SERIAL (el nombre de `adb devices`):
  ANDROID_SERIAL=emulator-5554 pytest tests/mobile
En un teléfono físico, la fixture redirige el puerto del servidor con `adb reverse`
y la app usa 127.0.0.1. El teléfono necesita la depuración USB activada.
Capabilities adicionales sin tocar el código, en JSON:
  APPIUM_EXTRA='{"appium:skipServerInstallation": true}' pytest tests/mobile

Evidencias: si una prueba falla, se guardan en evidencias/<prueba>/ la captura de pantalla,
el árbol de elementos (XML) y las últimas líneas del log de Android (logcat).
Para guardar evidencia de un paso aunque la prueba pase: guardar_evidencia(driver, request, "paso").
"""
import json
import os
import re
import shutil
import subprocess
import urllib.request
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException
from selenium.webdriver.support.ui import WebDriverWait

from data.generador import generar_dataset
from tests.conftest import _post

ROOT = Path(__file__).resolve().parents[2]
APK = ROOT / "mobile" / "qa-commerce-lab.apk"
APPIUM_URL = os.environ.get("APPIUM_URL", "http://127.0.0.1:4723")
DISPOSITIVO = os.environ.get("ANDROID_SERIAL", "")
FISICO = bool(DISPOSITIVO) and not DISPOSITIVO.startswith("emulator-")
EVIDENCIAS = ROOT / "evidencias"
REPORTES = pytest.StashKey[dict]()


def _appium_disponible() -> bool:
    try:
        with urllib.request.urlopen(f"{APPIUM_URL}/status", timeout=3) as res:
            return b'"ready":true' in res.read().replace(b" ", b"")
    except OSError:
        return False


@pytest.fixture(scope="session")
def appium_listo():
    if not _appium_disponible():
        pytest.skip(f"Appium no está corriendo en {APPIUM_URL}. Arranca 'appium' y un emulador.")


@pytest.fixture
def servidor_movil(servidor) -> str:
    """URL del servidor de pruebas vista desde el dispositivo. Reinicia los datos antes de cada prueba."""
    _post(f"{servidor}/api/test/reset")
    if FISICO:
        puerto = servidor.rsplit(":", 1)[1]
        subprocess.run([_adb(), "-s", DISPOSITIVO, "reverse", f"tcp:{puerto}", f"tcp:{puerto}"], check=True)
        return servidor
    return servidor.replace("127.0.0.1", "10.0.2.2")


def _adb() -> str:
    """adb del PATH o, si no está, el del SDK de Android (ANDROID_HOME)."""
    sdk = os.environ.get("ANDROID_HOME") or os.environ.get("ANDROID_SDK_ROOT") or ""
    return shutil.which("adb") or str(Path(sdk) / "platform-tools" / "adb")


@pytest.fixture
def cliente_sintetico_movil(servidor_movil, servidor) -> dict:
    """Un cliente y 3 productos del generador del Lab 3 (semilla 19), cargados después del reinicio."""
    dataset = generar_dataset(seed=19, clientes=1, productos=3)
    creados = _post(f"{servidor}/api/test/seed", dataset)
    productos = [{**p, "id": i} for p, i in zip(dataset["products"], creados["products"])]
    return {**dataset["users"][0], "productos": productos}


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Guarda el resultado de cada fase para que la fixture driver sepa si la prueba falló."""
    rep = yield
    item.stash.setdefault(REPORTES, {})[rep.when] = rep
    return rep


def guardar_evidencia(d, request, paso: str) -> Path:
    """Captura de pantalla, árbol de elementos y logcat en evidencias/<prueba>/<paso>.*"""
    carpeta = EVIDENCIAS / re.sub(r"[^\w.-]", "_", request.node.name)
    carpeta.mkdir(parents=True, exist_ok=True)
    d.get_screenshot_as_file(str(carpeta / f"{paso}.png"))
    (carpeta / f"{paso}.xml").write_text(d.page_source, encoding="utf-8")
    serie = ["-s", DISPOSITIVO] if DISPOSITIVO else []
    try:
        log = subprocess.run([_adb(), *serie, "logcat", "-d", "-t", "300"], capture_output=True, text=True,
                             encoding="utf-8", errors="replace").stdout
        (carpeta / f"{paso}_logcat.txt").write_text(log, encoding="utf-8")
    except OSError:
        pass  # sin adb no hay logcat; la captura y el árbol ya se guardaron
    return carpeta


@pytest.fixture
def driver(appium_listo, request):
    opts = UiAutomator2Options()
    opts.platform_name = "Android"
    opts.automation_name = "UiAutomator2"
    opts.app = str(APK)
    opts.app_package = "mx.tec.qacl"
    opts.app_activity = ".LoginActivity"
    opts.no_reset = False  # datos de la app limpios en cada prueba
    opts.set_capability("appium:ignoreHiddenApiPolicyError", True)  # algunos fabricantes bloquean ese ajuste
    if DISPOSITIVO:
        opts.udid = DISPOSITIVO
    for nombre, valor in json.loads(os.environ.get("APPIUM_EXTRA", "{}")).items():
        opts.set_capability(nombre, valor)
    d = webdriver.Remote(APPIUM_URL, options=opts)
    d.implicitly_wait(0)
    if opts.no_reset:  # sin limpiar datos, la app puede seguir en la pantalla de la prueba anterior
        d.terminate_app("mx.tec.qacl")
        d.activate_app("mx.tec.qacl")
    cerrar_aviso_sistema(d)
    yield d
    llamada = request.node.stash.get(REPORTES, {}).get("call")
    if llamada is not None and llamada.failed:
        guardar_evidencia(d, request, "falla")
    d.quit()


def esperar(d, condicion, segundos: int = 20):
    """Espera explícita que tolera los cambios de pantalla.

    En cada intento cierra el aviso del sistema si apareció y evalúa la condición desde cero.
    La condición debe buscar los elementos dentro (lambda d: d.find_element(...)), no recibir
    un elemento encontrado antes: si la pantalla se redibuja, esa referencia queda obsoleta
    (StaleElementReferenceException).
    """
    def intento(drv):
        cerrar_aviso_sistema(drv)
        return condicion(drv)
    return WebDriverWait(d, segundos, ignored_exceptions=[NoSuchElementException, StaleElementReferenceException]).until(intento)


def ocultar_teclado(d) -> None:
    """En un teléfono real, el teclado en pantalla puede tapar el botón que sigue."""
    try:
        if d.is_keyboard_shown():
            d.hide_keyboard()
    except WebDriverException:
        pass


def cerrar_aviso_sistema(d) -> None:
    """Cierra el aviso 'System UI isn't responding' que a veces muestra el emulador."""
    for boton in d.find_elements(AppiumBy.XPATH, '//*[@text="Wait" or @text="Esperar"]'):
        boton.click()


def por_descripcion(texto: str):
    return (AppiumBy.ACCESSIBILITY_ID, texto)


def por_id(nombre: str):
    return (AppiumBy.ID, f"mx.tec.qacl:id/{nombre}")
