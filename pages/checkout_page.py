from selenium.webdriver.common.by import By
from pages.logged_in_page import LoggedInPage


class CheckoutPage(LoggedInPage):
    # Form locators
    FIRST_NAME = (By.ID, "firstname")
    LAST_NAME = (By.ID, "lastname")
    EMAIL = (By.ID, "email")
    PHONE = (By.ID, "phone")
    ADDRESS = (By.ID, "address")
    STATE = (By.ID, "states")
    CITY = (By.ID, "city")
    PIN_CODE = (By.ID, "pincode")

    # Page controls
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL = (By.ID, "totalPrice")

    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = self.config['application']['base_url']

    def get_total(self):
        return int(self.get_text(self.TOTAL).lstrip("$"))

    def fill_first_name(self, text):
        self.send_keys(self.FIRST_NAME, text, 1)

    def fill_last_name(self, text):
        self.send_keys(self.LAST_NAME, text, 1)

    def fill_email(self, text):
        self.send_keys(self.EMAIL, text, 1)

    def fill_mobile_number(self, text):
        self.send_keys(self.PHONE, text, 1)

    def fill_address(self, text):
        self.send_keys(self.ADDRESS, text, 1)

    def fill_state(self, text):
        self.send_keys(self.STATE, text, 1)

    def fill_city(self, text):
        self.send_keys(self.CITY, text, 1)

    def fill_pin_code(self, text):
        self.send_keys(self.PIN_CODE, text, 1)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON,1)

    def fill_billing_details(self):
        self.fill_first_name("fake_first_name")
        self.fill_last_name("fake_last_name")
        self.fill_email("fake@email.com")
        self.fill_mobile_number("5543124123")
        self.fill_address("fake address 10")
        self.fill_state("fake_state")
        self.fill_city("fake_city")
        self.fill_pin_code("3423423")

