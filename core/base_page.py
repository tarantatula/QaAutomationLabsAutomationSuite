"""
Base Page Object - Contains common methods for all page objects
Implements Page Object Model (POM) pattern with reusable methods
"""

import os
import yaml
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.logger import logger


class BasePage:
    """Base class for all page objects"""

    def __init__(self, driver):
        self.driver = driver
        self.config = self._load_config()
        self.wait_time = self.config['waits']['explicit_wait']
        self.wait = WebDriverWait(self.driver, self.wait_time)

    def _load_config(self):
        """Load configuration from YAML file"""
        config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.yaml')
        with open(config_path, 'r') as file:
            return yaml.safe_load(file)

    def navigate_to(self, url):
        logger.info(f"Navigating to: {url}")
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def get_page_title(self):
        return self.driver.title

    def find_element(self, locator, timeout=None):
        wait_time = timeout or self.wait_time
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_element_located(locator)
            )
            logger.debug(f"Element found: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not found within {wait_time} seconds: {locator}")
            raise

    def find_elements(self, locator, timeout=None):
        wait_time = timeout or self.wait_time
        try:
            elements = WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_all_elements_located(locator)
            )
            logger.debug(f"Found {len(elements)} elements: {locator}")
            return elements
        except TimeoutException:
            logger.error(f"Elements not found within {wait_time} seconds: {locator}")
            raise

    def find_within_element(self, element: WebElement, by_locator: tuple):
        return element.find_element(*by_locator)

    def click(self, locator, timeout=None):
        element = self.wait_for_clickable(locator, timeout)
        logger.info(f"Clicking element: {locator}")
        element.click()

    def send_keys(self, locator, text, timeout=None):
        element = self.find_element(locator, timeout)
        logger.info(f"Typing '{text}' into element: {locator}")
        element.send_keys(text)

    def get_text(self, locator, timeout=None):
        element = self.find_element(locator, timeout)
        text = element.text
        logger.debug(f"Got text '{text}' from element: {locator}")
        return text

    def get_attribute(self, locator, attribute_name, timeout=None):
        element = self.find_element(locator, timeout)
        value = element.get_attribute(attribute_name)
        logger.debug(f"Got attribute '{attribute_name}' = '{value}' from element: {locator}")
        return value

    # Wait methods
    def wait_for_element_visible(self, locator, timeout=None):
        """Wait for element to be visible"""
        wait_time = timeout or self.wait_time
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.visibility_of_element_located(locator)
            )
            logger.debug(f"Element visible: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not visible within {wait_time} seconds: {locator}")
            raise

    def wait_for_clickable(self, locator, timeout=None):
        """Wait for element to be clickable"""
        wait_time = timeout or self.wait_time
        try:
            element = WebDriverWait(self.driver, wait_time).until(
                EC.element_to_be_clickable(locator)
            )
            logger.debug(f"Element clickable: {locator}")
            return element
        except TimeoutException:
            logger.error(f"Element not clickable within {wait_time} seconds: {locator}")
            raise

    def wait_for_text_present(self, locator, text, timeout=None):
        """Wait for specific text to be present in element"""
        wait_time = timeout or self.wait_time
        try:
            WebDriverWait(self.driver, wait_time).until(
                EC.text_to_be_present_in_element(locator, text)
            )
            logger.debug(f"Text '{text}' present in element: {locator}")
            return True
        except TimeoutException:
            logger.error(f"Text '{text}' not present within {wait_time} seconds: {locator}")
            return False

    def wait_for_element_invisible(self, locator, timeout=None):
        """Wait for element to become invisible"""
        wait_time = timeout or self.wait_time
        try:
            WebDriverWait(self.driver, wait_time).until(
                EC.invisibility_of_element_located(locator)
            )
            logger.debug(f"Element invisible: {locator}")
            return True
        except TimeoutException:
            logger.error(f"Element still visible after {wait_time} seconds: {locator}")
            return False

    # Validation methods
    def is_element_displayed(self, locator, timeout=5):
        try:
            element = self.find_element(locator, timeout)
            is_displayed = element.is_displayed()
            logger.debug(f"Element displayed: {is_displayed} - {locator}")
            return is_displayed
        except (TimeoutException, NoSuchElementException):
            logger.debug(f"Element not displayed: {locator}")
            return False

    def is_element_enabled(self, locator, timeout=None):
        """Check if element is enabled"""
        element = self.find_element(locator, timeout)
        is_enabled = element.is_enabled()
        logger.debug(f"Element enabled: {is_enabled} - {locator}")
        return is_enabled

    def is_element_selected(self, locator, timeout=None):
        """Check if element is selected (for checkboxes/radio buttons)"""
        element = self.find_element(locator, timeout)
        is_selected = element.is_selected()
        logger.debug(f"Element selected: {is_selected} - {locator}")
        return is_selected

    # Action methods
    def hover_over_element(self, locator, timeout=None):
        """Hover over an element"""
        element = self.find_element(locator, timeout)
        logger.info(f"Hovering over element: {locator}")
        ActionChains(self.driver).move_to_element(element).perform()

    def scroll_to_element(self, locator, timeout=None):
        """Scroll to an element"""
        element = self.find_element(locator, timeout)
        logger.info(f"Scrolling to element: {locator}")
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def execute_script(self, script, *args):
        """Execute JavaScript"""
        logger.debug(f"Executing script: {script}")
        return self.driver.execute_script(script, *args)

    # Screenshot method
    def take_screenshot(self, filename):
        """Take screenshot and save to file"""
        screenshot_dir = self.config['screenshots']['save_path']
        os.makedirs(screenshot_dir, exist_ok=True)
        filepath = os.path.join(screenshot_dir, filename)
        self.driver.save_screenshot(filepath)
        logger.info(f"Screenshot saved: {filepath}")
        return filepath

    # Alert methods
    def accept_alert(self, timeout=5):
        """Accept browser alert"""
        try:
            alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
            alert.accept()
            logger.info("Alert accepted")
        except TimeoutException:
            logger.warning("No alert present to accept")

    def dismiss_alert(self, timeout=5):
        """Dismiss browser alert"""
        try:
            alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
            alert.dismiss()
            logger.info("Alert dismissed")
        except TimeoutException:
            logger.warning("No alert present to dismiss")