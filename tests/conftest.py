import pytest
import os
import yaml
from core.driver_factory import DriverFactory
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.shop_page import ShopPage
from pages.checkout_page import CheckoutPage
from pages.confirm_page import ConfirmPage
from utils.logger import logger


def pytest_configure(config):
    # Create necessary directories
    os.makedirs('reports', exist_ok=True)
    os.makedirs('logs', exist_ok=True)
    os.makedirs('reports/screenshots', exist_ok=True)
    logger.info("=" * 80)
    logger.info("TEST EXECUTION STARTED")
    logger.info("=" * 80)


def pytest_unconfigure(config):
    logger.info("=" * 80)
    logger.info("TEST EXECUTION COMPLETED")
    logger.info("=" * 80)


@pytest.fixture(scope="function")
def driver():
    logger.info("Setting up WebDriver")
    factory = DriverFactory()
    driver_instance = factory.get_driver()

    yield driver_instance

    # Teardown
    logger.info("Tearing down WebDriver")
    factory.quit_driver()


@pytest.fixture(scope="function")
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture(scope="function")
def shop_page(logged_in_driver):
    return ShopPage(logged_in_driver)


@pytest.fixture(scope="function")
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture(scope="function")
def checkout_page(driver):
    return CheckoutPage(driver)


@pytest.fixture(scope="function")
def confirm_page(driver):
    return ConfirmPage(driver)


@pytest.fixture(scope="function")
def logged_in_driver(driver, login_page):
    logger.info("Logging in user for test")
    login_page.navigate_to_login_page()
    login_page.login_with_valid_credentials()

    # Verify login was successful
    assert login_page.header.is_logged_in(), "Login failed in logged_in_driver fixture"
    yield driver
    try:
        login_page.logout()
    except Exception as e:
        logger.warning(f"Logout failed in fixture: {str(e)}")


@pytest.fixture(scope="function")
def config():
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.yaml')
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)


@pytest.fixture(scope="function")
def test_data(config):
    return config.get('test_data', {})

@pytest.fixture(autouse=True)
def log_test_info(request):
    test_name = request.node.name
    logger.info(f"{'=' * 60}")
    logger.info(f"STARTING TEST: {test_name}")
    logger.info(f"{'=' * 60}")

    yield

    logger.info(f"{'=' * 60}")
    logger.info(f"COMPLETED TEST: {test_name}")
    logger.info(f"{'=' * 60}")