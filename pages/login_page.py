"""Page Object de la pantalla de login de saucedemo.com."""
import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        logger.info("Abriendo la página de login")
        self.driver.get(self.URL_BASE + "/")
        return self

    def iniciar_sesion(self, usuario, password):
        logger.info("Iniciando sesión con el usuario '%s'", usuario)
        self._escribir(self.CAMPO_USUARIO, usuario)
        self._escribir(self.CAMPO_PASSWORD, password)
        self._clic(self.BOTON_LOGIN)

    def obtener_mensaje_error(self):
        texto = self._esperar_visible(self.MENSAJE_ERROR).text
        logger.info("Mensaje de error mostrado: '%s'", texto)
        return texto
