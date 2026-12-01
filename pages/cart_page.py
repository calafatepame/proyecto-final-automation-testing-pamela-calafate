"""Page Object del carrito (/cart.html)."""
import logging

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import TIEMPO_ESPERA, BasePage

logger = logging.getLogger(__name__)


class CartPage(BasePage):
    LISTA = (By.CLASS_NAME, "cart_list")
    ITEMS = (By.CLASS_NAME, "cart_item")
    NOMBRE_ITEM = (By.CLASS_NAME, "inventory_item_name")
    BOTON_QUITAR = (By.CSS_SELECTOR, "button[data-test^='remove']")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def esperar_carga(self):
        self.esperar_url("/cart.html")
        return self

    def nombres_en_carrito(self):
        """Lista con los nombres de los productos que hay en el carrito."""
        self.esperar_carga()
        self._esperar_presente(self.LISTA)  # espera a que la página dibuje el carrito
        return [
            item.find_element(*self.NOMBRE_ITEM).text
            for item in self.driver.find_elements(*self.ITEMS)
        ]

    def quitar_primer_producto(self):
        logger.info("Quitando el primer producto del carrito")
        self._clic(self.BOTON_QUITAR)

    def esperar_carrito_vacio(self):
        """Espera a que desaparezcan todos los productos del carrito."""
        WebDriverWait(self.driver, TIEMPO_ESPERA).until(
            lambda d: len(d.find_elements(*self.ITEMS)) == 0
        )

    def ir_al_checkout(self):
        logger.info("Yendo al checkout")
        self._clic(self.BOTON_CHECKOUT)
