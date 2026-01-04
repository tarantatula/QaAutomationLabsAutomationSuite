from core.base_page import BasePage
from selenium.webdriver.common.by import By
from utils.logger import logger


class Header(BasePage):

    CART_ICON = (By.ID, "cartdesk")
    CART_COUNTER = (By.ID, "cartCount")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "button#logoutBtn")

    def __init__(self, driver):
        super().__init__(driver)

    def open_cart_page(self):

        self.click(self.CART_ICON)

    def get_cart_count(self):
        return int(self.get_text(self.CART_COUNTER))

    def is_logged_in(self):
        try:
            return self.is_element_displayed(self.LOGOUT_BUTTON, 2)
        except Exception as e:
            logger.debug(f"Login check failed: {str(e)}")
            return False

    def logout(self):
        if self.is_logged_in():
            logger.info("Logging out")
            self.click(self.LOGOUT_BUTTON)
        else:
            logger.warning("Cannot logout - user not logged in")
