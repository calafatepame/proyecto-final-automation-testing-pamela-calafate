"""Configuración compartida de pytest: navegador, capturas y reporte HTML."""
import base64
import logging
import os
import re
from datetime import datetime

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)

CARPETA_REPORTS = "reports"
os.makedirs(CARPETA_REPORTS, exist_ok=True)


def _modo_headless():
    """En GitHub Actions no hay pantalla: se activa con HEADLESS=1 (o CI=true)."""
    return os.getenv("HEADLESS") == "1" or os.getenv("CI", "").lower() == "true"


@pytest.fixture
def driver():
    """Abre Chrome antes de cada test y lo cierra siempre al terminar."""
    opciones = Options()
    if _modo_headless():
        opciones.add_argument("--headless=new")
        opciones.add_argument("--no-sandbox")
        opciones.add_argument("--disable-dev-shm-usage")
    opciones.add_argument("--window-size=1920,1080")
    # Evita el cartel de "cambiar contraseña" de Chrome, que tapa la pantalla
    opciones.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    logger.info("Abriendo navegador (headless=%s)", _modo_headless())
    navegador = webdriver.Chrome(options=opciones)
    yield navegador
    logger.info("Cerrando navegador")
    navegador.quit()


@pytest.fixture
def usuario_logueado(driver):
    """Deja al navegador logueado con standard_user, en el catálogo."""
    LoginPage(driver).abrir().iniciar_sesion("standard_user", "secret_sauce")
    return InventoryPage(driver).esperar_carga()


def _nombre_seguro(texto):
    """Reemplaza los caracteres que no sirven en un nombre de archivo ([, ], :, /...)."""
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", texto).strip("_")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Registra cada resultado y, si un test de UI falla, saca una captura.

    La captura se guarda en reports/ con el nombre del test y la fecha/hora,
    y además se incrusta en el reporte HTML.
    """
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when != "call":
        return

    logger.info("Test %s -> %s (%.2fs)", item.name, reporte.outcome.upper(), reporte.duration)

    if reporte.failed and "driver" in item.funcargs:
        navegador = item.funcargs["driver"]
        marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
        ruta = os.path.join(
            CARPETA_REPORTS, f"fallo_{_nombre_seguro(item.name)}_{marca_tiempo}.png"
        )
        navegador.save_screenshot(ruta)
        logger.error("Captura guardada en %s", ruta)

        with open(ruta, "rb") as imagen:
            contenido = base64.b64encode(imagen.read()).decode("utf-8")
        reporte.extras = getattr(reporte, "extras", []) + [extras.png(contenido, name=ruta)]
