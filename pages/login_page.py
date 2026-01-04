from selenium.webdriver.common.by import By
from pages.logged_in_page import LoggedInPage
from utils.logger import logger


class LoginPage(LoggedInPage):
    # Locators
    MY_ACCOUNT_LINK = (By.LINK_TEXT, "My account")
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "loginBtn")
    ERROR_MESSAGE = (By.ID, "errorMsg")
    LOGOUT_BUTTON = (By.ID, "logoutBtn")

    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = self.config['application']['base_url']

    def navigate_to_login_page(self):
        logger.info("Navigating to login page")
        self.navigate_to(self.base_url)
        return self

    def enter_username(self, username):
        logger.info(f"Entering username: {username}")
        self.send_keys(self.EMAIL_INPUT, username)
        return self

    def enter_password(self, password):
        logger.info("Entering password")
        self.send_keys(self.PASSWORD_INPUT, password)
        return self

    def click_login_button(self):
        logger.info("Clicking login button")
        self.click(self.LOGIN_BUTTON)
        return self

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        return self

    def login_with_valid_credentials(self):
        """Login using valid credentials from config"""
        credentials = self.config['credentials']['valid_user']
        return self.login(credentials['email'], credentials['password'])

    def login_with_invalid_credentials(self):
        """Login using invalid credentials from config"""
        credentials = self.config['credentials']['invalid_user']
        return self.login(credentials['email'], credentials['password'])

    def get_error_message(self):
        logger.info("Retrieving error message")
        try:
            return self.get_text(self.ERROR_MESSAGE, timeout=5)
        except Exception as e:
            logger.warning(f"No error message found: {str(e)}")
            return ""

    def is_error_displayed(self):
        return self.is_element_displayed(self.ERROR_MESSAGE, timeout=5)
