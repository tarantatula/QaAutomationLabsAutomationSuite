from selenium.webdriver.common.by import By
from pages.logged_in_page import LoggedInPage
from utils.logger import logger
from components.product_item import ProductItem
import random


class ShopPage(LoggedInPage):
    # Links
    MENS_WEAR = "mens-wear.php"
    WOMENS_WEAR = "womens-wear.php"
    KIDS_WEAR = "kids-wear.php"
    ELECTRONICS = "electronics.php"

    PRODUCT_ITEMS = (By.CSS_SELECTOR, "#product-list > div")
    PRODUCT_ITEM = (By.CSS_SELECTOR, ".product-item")

    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = self.config['application']['base_url']
        self.selected_item_index = 0

    def navigate_to_mens_wear(self):
        mens_wear_url = f"{self.base_url}{self.MENS_WEAR}"
        logger.info(f"Navigating to: {mens_wear_url}")
        self.driver.get(mens_wear_url)

    def navigate_to_womens_wear(self):
        womens_wear_url = f"{self.base_url}{self.WOMENS_WEAR}"
        logger.info(f"Navigating to: {womens_wear_url}")
        self.driver.get(womens_wear_url)

    def navigate_to_kids_wear(self):
        kids_wear_url = f"{self.base_url}{self.KIDS_WEAR}"
        logger.info(f"Navigating to: {kids_wear_url}")
        self.driver.get(kids_wear_url)

    def navigate_to_electronics(self):
        electronics_url = f"{self.base_url}{self.ELECTRONICS}"
        logger.info(f"Navigating to: {electronics_url}")
        self.driver.get(electronics_url)

    def get_products(self):
        elements = self.find_elements(self.PRODUCT_ITEMS, timeout=5)
        return [ProductItem(self.driver, el) for el in elements]

    def get_product_by_index(self, index: int) -> ProductItem:
        products = self.get_products()
        if index >= len(products):
            raise IndexError(f"Product index {index} out of range")
        return products[index]

    def add_product_to_cart_by_index(self, index):
        product = self.get_product_by_index(index)
        name = product.get_name()
        product.add_to_cart()
        return name

    def add_random_product_to_cart(self):
        products = self.get_products()
        if not products:
            raise Exception("No products found on the page")
        product = random.choice(products)
        name = product.get_name()
        product.add_to_cart()

        return name
