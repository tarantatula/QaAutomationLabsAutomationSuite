from selenium.webdriver.common.by import By
from core.base_page import BasePage


class ProductItem(BasePage):

    NAME = (By.CSS_SELECTOR, ".text-center a")
    PRICE = (By.CSS_SELECTOR, ".text-center h5")
    ADD_TO_CART = (By.CSS_SELECTOR, "button.addToCart")

    def __init__(self, driver, root_element):
        super().__init__(driver)
        self.root = root_element

    def get_name(self):
        return self.find_within_element(self.root, self.NAME).text

    def get_price(self):
        return self.find_within_element(self.root, self.PRICE).text

    def add_to_cart(self):
        self.find_within_element(self.root, self.ADD_TO_CART).click()