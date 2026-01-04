from core.base_page import BasePage
from components.header import Header


class LoggedInPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)
