"""Pruebas de login. Los datos vienen de data/login.json."""
import logging

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.datos import casos_parametrizados

logger = logging.getLogger(__name__)


@pytest.mark.parametrize("caso", casos_parametrizados("login.json", "validos"))
def test_login_exitoso(driver, caso):
    """Flujo positivo: con credenciales válidas se llega al catálogo."""
    logger.info("Test login exitoso con '%s'", caso["usuario"])
    login = LoginPage(driver).abrir()
    login.iniciar_sesion(caso["usuario"], caso["password"])

    inventario = InventoryPage(driver).esperar_carga()

    assert "/inventory.html" in inventario.url_actual()
    assert driver.title == "Swag Labs"
    assert inventario.obtener_titulo() == "Products"


@pytest.mark.parametrize("caso", casos_parametrizados("login.json", "invalidos"))
def test_login_invalido(driver, caso):
    """Escenario negativo: con credenciales inválidas se muestra el error y no se ingresa."""
    logger.info("Test login inválido: %s", caso["id"])
    login = LoginPage(driver).abrir()
    login.iniciar_sesion(caso["usuario"], caso["password"])

    mensaje = login.obtener_mensaje_error()

    assert caso["mensaje"] in mensaje, (
        f"Se esperaba un mensaje con '{caso['mensaje']}' y se obtuvo '{mensaje}'"
    )
    assert "/inventory.html" not in login.url_actual(), "No debería haber ingresado al catálogo"
