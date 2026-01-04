from selenium.webdriver.common.by import By
from pages.logged_in_page import LoggedInPage


class ConfirmPage(LoggedInPage):
    TOTAL = (By.ID, "totalPrice")
    PLACE_ORDER =(By.CSS_SELECTOR, ".col-lg-4 .mb-3 a")
    SUCCESS_MESSAGE = (By.ID, "userForm")

    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = self.config['application']['base_url']

    def get_total(self):
        return int(self.get_text(self.TOTAL).lstrip("$"))

    def place_order(self):
        self.click(self.PLACE_ORDER, 1)

    def is_order_successful(self):
        text = self.get_text(self.SUCCESS_MESSAGE)
        return 'success' in text

