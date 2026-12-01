"""Clase base con las esperas y acciones comunes a todas las páginas."""
import logging

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)

TIEMPO_ESPERA = 10  # segundos


class BasePage:
    URL_BASE = "https://www.saucedemo.com"

    def __init__(self, driver):
        self.driver = driver

    def _esperar_visible(self, localizador):
        return WebDriverWait(self.driver, TIEMPO_ESPERA).until(
            EC.visibility_of_element_located(localizador)
        )

    def _esperar_presente(self, localizador):
        return WebDriverWait(self.driver, TIEMPO_ESPERA).until(
            EC.presence_of_element_located(localizador)
        )

    def _esperar_todos_visibles(self, localizador):
        return WebDriverWait(self.driver, TIEMPO_ESPERA).until(
            EC.visibility_of_all_elements_located(localizador)
        )

    def _esperar_clickeable(self, localizador):
        return WebDriverWait(self.driver, TIEMPO_ESPERA).until(
            EC.element_to_be_clickable(localizador)
        )

    def _escribir(self, localizador, texto):
        elemento = self._esperar_visible(localizador)
        elemento.clear()
        elemento.send_keys(texto)

    def _clic(self, localizador):
        self._esperar_clickeable(localizador).click()

    def esperar_url(self, fragmento):
        """Espera a que la URL actual contenga el fragmento indicado."""
        WebDriverWait(self.driver, TIEMPO_ESPERA).until(EC.url_contains(fragmento))

    def url_actual(self):
        return self.driver.current_url
