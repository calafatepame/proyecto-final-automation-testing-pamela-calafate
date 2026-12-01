"""Pruebas del carrito de compras."""
import logging

from pages.cart_page import CartPage

logger = logging.getLogger(__name__)


def test_agregar_producto_al_carrito(driver, usuario_logueado):
    """Al agregar un producto, el contador sube a 1 y el producto aparece en el carrito."""
    logger.info("Test carrito: agregar producto")
    inventario = usuario_logueado

    nombre = inventario.agregar_producto(0)
    assert inventario.cantidad_en_carrito() == 1, "El contador del carrito debería ser 1"

    inventario.ir_al_carrito()
    carrito = CartPage(driver)

    assert "/cart.html" in carrito.url_actual()
    assert carrito.nombres_en_carrito() == [nombre]


def test_quitar_producto_del_carrito(driver, usuario_logueado):
    """Si se quita el producto agregado, el carrito queda vacío."""
    logger.info("Test carrito: quitar producto")
    inventario = usuario_logueado

    inventario.agregar_producto(0)
    inventario.ir_al_carrito()
    carrito = CartPage(driver)
    assert len(carrito.nombres_en_carrito()) == 1

    carrito.quitar_primer_producto()
    carrito.esperar_carrito_vacio()

    assert carrito.nombres_en_carrito() == [], "El carrito debería quedar vacío"
