"""Page Object del proceso de compra (paso 1, resumen y confirmación)."""
import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class CheckoutPage(BasePage):
    # Paso 1: datos del cliente
    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    # Paso 2: resumen
    LISTA = (By.CLASS_NAME, "cart_list")
    NOMBRE_ITEM = (By.CLASS_NAME, "inventory_item_name")
    BOTON_FINALIZAR = (By.ID, "finish")

    # Confirmación
    MENSAJE_CONFIRMACION = (By.CLASS_NAME, "complete-header")

    def completar_datos(self, nombre, apellido, codigo_postal):
        logger.info("Completando datos del cliente: %s %s (%s)", nombre, apellido, codigo_postal)
        self.esperar_url("/checkout-step-one.html")
        self._escribir(self.CAMPO_NOMBRE, nombre)
        self._escribir(self.CAMPO_APELLIDO, apellido)
        self._escribir(self.CAMPO_CODIGO_POSTAL, codigo_postal)

    def continuar(self):
        self._clic(self.BOTON_CONTINUAR)

    def obtener_mensaje_error(self):
        texto = self._esperar_visible(self.MENSAJE_ERROR).text
        logger.info("Mensaje de error mostrado: '%s'", texto)
        return texto

    def nombres_en_resumen(self):
        self.esperar_url("/checkout-step-two.html")
        self._esperar_presente(self.LISTA)  # espera a que la página dibuje el resumen
        return [e.text for e in self.driver.find_elements(*self.NOMBRE_ITEM)]

    def finalizar_compra(self):
        logger.info("Finalizando la compra")
        self._clic(self.BOTON_FINALIZAR)

    def obtener_mensaje_confirmacion(self):
        self.esperar_url("/checkout-complete.html")
        return self._esperar_visible(self.MENSAJE_CONFIRMACION).text
