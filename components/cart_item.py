from selenium.webdriver import Keys
from core.base_page import BasePage
from selenium.webdriver.common.by import By


class CartItem(BasePage):
    PRODUCT_NAME = (By.CSS_SELECTOR, "td:nth-of-type(1)")
    PRICE = (By.CSS_SELECTOR, "td:nth-of-type(2)")
    QUANTITY = (By.CLASS_NAME, "qty")
    TOTAL = (By.CSS_SELECTOR, "td:nth-of-type(4)")
    TRASH = (By.CLASS_NAME, "fa-trash")

    def __init__(self, driver, root_element):
        super().__init__(driver)
        self.root = root_element

    def get_product_name(self):
        return self.find_within_element(self.root, self.PRODUCT_NAME).text

    def get_product_price(self):
        return int(self.find_within_element(self.root, self.PRICE).text.lstrip("$"))

    def get_product_quantity(self):
        return int(self.find_within_element(self.root, self.QUANTITY).get_attribute("value"))

    def get_product_total(self):
        return int(self.find_within_element(self.root, self.TOTAL).text.lstrip("$"))

    def set_product_quantity(self, quantity):
        quantity_element = self.find_element(self.QUANTITY)
        quantity_element.click()  # brings the caret to the end of the line
        number_of_characters = len(quantity_element.get_attribute("value"))
        for _ in range(number_of_characters):  # special handling for <input type="number">
            quantity_element.send_keys(Keys.BACKSPACE)
        self.send_keys(self.QUANTITY, str(quantity), timeout=2)
        quantity_element = self.find_element(self.QUANTITY)
        quantity_element.send_keys(Keys.ENTER)  # submits the value

    def remove_item(self):
        self.click(self.TRASH, timeout=2)
