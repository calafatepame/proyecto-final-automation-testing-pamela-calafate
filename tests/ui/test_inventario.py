"""Pruebas del catálogo de productos."""
import logging

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


def test_catalogo_productos_visibles(driver, usuario_logueado):
    """El catálogo muestra productos con nombre y precio."""
    logger.info("Test catálogo: productos visibles")
    inventario = usuario_logueado

    assert inventario.cantidad_productos() > 0, "No se encontraron productos"
    assert inventario.nombre_producto(0) != "", "El primer producto no tiene nombre"
    assert inventario.precio_producto(0).startswith("$"), "El precio debería empezar con '$'"
    assert driver.title == "Swag Labs"


def test_elementos_interfaz_presentes(driver, usuario_logueado):
    """El menú y el filtro de orden están visibles."""
    logger.info("Test catálogo: elementos de interfaz")
    inventario = usuario_logueado

    assert inventario.menu_visible(), "El botón de menú no está visible"
    assert inventario.filtro_visible(), "El filtro de orden no está visible"
