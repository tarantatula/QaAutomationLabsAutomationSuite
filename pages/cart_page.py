from selenium.webdriver.common.by import By
from pages.logged_in_page import LoggedInPage
from utils.logger import logger
from components.cart_item import CartItem


class CartPage(LoggedInPage):
    # Locators
    SHOP_LINK = (By.CSS_SELECTOR, ".container-fluid a.btn-lg")
    CART_ITEMS = (By.CSS_SELECTOR, "#cartTable tbody tr")
    TOTAL = (By.ID, "totalPrice")
    EMPTY = (By.CSS_SELECTOR, "tbody tr h3")
    CHECKOUT_BUTTON = (By.ID, "checkoutBtn")

    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = self.config['application']['base_url']

    def navigate_to_shop(self):
        back_to_shop = self.find_element(self.SHOP_LINK)
        logger.info("Navigating to shop page")
        self.click(back_to_shop, timeout=5)
        return self

    def get_cart_items(self):
        elements = self.find_elements(self.CART_ITEMS, timeout=5)
        return [CartItem(self.driver, el) for el in elements]

    def get_cart_item_by_index(self, index):
        cart_items = self.get_cart_items()
        if index >= len(cart_items):
            raise IndexError(f"Cart item index {index} out of range")
        return cart_items[index]

    def get_first_cart_item(self):
        return self.get_cart_item_by_index(0)

    def get_cart_product_names(self):
        return [item.get_product_name() for item in self.get_cart_items()]

    def get_total(self):
        return int(self.find_element(self.TOTAL).text.lstrip("Total: $"))

    def is_cart_empty(self):
        try:
            element = self.find_element(self.EMPTY, 1)
            return "empty" in str.lower(element.text)
        except:
            return False;

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON, 1)

