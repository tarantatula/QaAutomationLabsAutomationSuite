import os
import yaml
from selenium import webdriver
from utils.logger import logger


class DriverFactory:

    def __init__(self):
        self.driver = None
        self.config = self._load_config()

    def _load_config(self):
        config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.yaml')
        with open(config_path, 'r') as file:
            return yaml.safe_load(file)

    def get_driver(self):
        options = webdriver.ChromeOptions()
        if bool(self.config['browser']['headless']):
            options.add_argument("--headless=new")
        else:
            options.add_argument('--start-maximized')
        options.add_argument('--disable-features=PasswordLeakDetection')
        options.add_argument('--disable-blink-features=PasswordLeakDetection')
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.notifications": 1,
            "profile.password_manager_leak_detection": False  # Disables leak detection
        })
        self.driver = webdriver.Chrome(options=options)
        self._configure_driver()
        return self.driver

    def _configure_driver(self):
        if self.driver:
            # Set timeouts
            self.driver.implicitly_wait(self.config['waits']['implicit_wait'])
            self.driver.set_page_load_timeout(self.config['waits']['page_load_timeout'])
            # Ensure window is maximized
            self.driver.maximize_window()
            logger.info("Window maximized")

    def quit_driver(self):
        if self.driver:
            self.driver.quit()
            self.driver = None
            logger.info("Browser closed")