"""Page Object del catálogo de productos (/inventory.html)."""
import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class InventoryPage(BasePage):
    TITULO = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_PRODUCTO = (By.CLASS_NAME, "inventory_item_price")
    BOTON_AGREGAR = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    ICONO_CARRITO = (By.CLASS_NAME, "shopping_cart_link")
    BOTON_MENU = (By.ID, "react-burger-menu-btn")
    FILTRO_ORDEN = (By.CLASS_NAME, "product_sort_container")

    def esperar_carga(self):
        self.esperar_url("/inventory.html")
        return self

    def obtener_titulo(self):
        return self._esperar_visible(self.TITULO).text

    def obtener_productos(self):
        return self._esperar_todos_visibles(self.PRODUCTOS)

    def cantidad_productos(self):
        return len(self.obtener_productos())

    def nombre_producto(self, indice=0):
        producto = self.obtener_productos()[indice]
        return producto.find_element(*self.NOMBRE_PRODUCTO).text

    def precio_producto(self, indice=0):
        producto = self.obtener_productos()[indice]
        return producto.find_element(*self.PRECIO_PRODUCTO).text

    def agregar_producto(self, indice=0):
        """Agrega al carrito el producto que está en la posición indicada."""
        nombre = self.nombre_producto(indice)
        logger.info("Agregando al carrito: '%s'", nombre)
        producto = self.obtener_productos()[indice]
        producto.find_element(*self.BOTON_AGREGAR).click()
        return nombre

    def cantidad_en_carrito(self):
        """Número que muestra el ícono del carrito (0 si no hay badge)."""
        badges = self.driver.find_elements(*self.CONTADOR_CARRITO)
        return int(badges[0].text) if badges else 0

    def ir_al_carrito(self):
        logger.info("Yendo al carrito")
        self._clic(self.ICONO_CARRITO)

    def menu_visible(self):
        return self._esperar_visible(self.BOTON_MENU).is_displayed()

    def filtro_visible(self):
        return self._esperar_visible(self.FILTRO_ORDEN).is_displayed()
