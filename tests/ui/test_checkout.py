"""Pruebas del flujo completo de compra. Los datos vienen de data/checkout.json."""
import logging

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.datos import casos_parametrizados

logger = logging.getLogger(__name__)


def _llegar_al_checkout(driver, inventario):
    """Agrega el primer producto y avanza hasta el formulario de datos del cliente."""
    nombre = inventario.agregar_producto(0)
    inventario.ir_al_carrito()
    carrito = CartPage(driver)
    carrito.esperar_carga()
    carrito.ir_al_checkout()
    return nombre, CheckoutPage(driver)


@pytest.mark.parametrize("caso", casos_parametrizados("checkout.json", "completos"))
def test_checkout_completo(driver, usuario_logueado, caso):
    """Flujo completo: login -> agregar producto -> carrito -> checkout -> confirmación."""
    logger.info("Test checkout completo: %s", caso["id"])
    nombre, checkout = _llegar_al_checkout(driver, usuario_logueado)

    checkout.completar_datos(caso["nombre"], caso["apellido"], caso["codigo_postal"])
    checkout.continuar()

    assert nombre in checkout.nombres_en_resumen(), "El producto no aparece en el resumen"

    checkout.finalizar_compra()

    assert checkout.obtener_mensaje_confirmacion() == "Thank you for your order!"


@pytest.mark.parametrize("caso", casos_parametrizados("checkout.json", "incompletos"))
def test_checkout_datos_incompletos(driver, usuario_logueado, caso):
    """Escenario negativo: con un dato obligatorio vacío no se puede avanzar."""
    logger.info("Test checkout incompleto: %s", caso["id"])
    _, checkout = _llegar_al_checkout(driver, usuario_logueado)

    checkout.completar_datos(caso["nombre"], caso["apellido"], caso["codigo_postal"])
    checkout.continuar()

    mensaje = checkout.obtener_mensaje_error()

    assert caso["mensaje"] in mensaje, (
        f"Se esperaba '{caso['mensaje']}' y se obtuvo '{mensaje}'"
    )
    assert "/checkout-step-one.html" in checkout.url_actual()
