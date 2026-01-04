import pytest
from utils.logger import logger


@pytest.mark.checkout
@pytest.mark.critical
class TestCheckout:

    @pytest.fixture(autouse=True)
    def setup_cart(self, shop_page, cart_page):
        logger.info("Setup: Adding product to cart for checkout test")
        shop_page.navigate_to_mens_wear()
        shop_page.add_random_product_to_cart()
        shop_page.header.open_cart_page()
        cart_page.proceed_to_checkout()
        self.cart_page_total = cart_page.get_total()

    def test_checkout_with_valid_billing_details(self, checkout_page, confirm_page):
        logger.info("TEST: Checkout with valid billing details")
        # Verify the same total value on cart and checkout page
        checkout_total = checkout_page.get_total()
        assert self.cart_page_total == checkout_total, f"Total in checkout ({checkout_total})" \
                                                       f" should be the same as in the cart - {self.cart_page_total}"
        # Fills the necessary fields and complete the order
        checkout_page.fill_billing_details()
        checkout_page.click_continue()
        current_url = confirm_page.get_current_url()
        confirm_page_total = confirm_page.get_total()
        assert "confirm" in current_url, \
            f"Should navigate to checkout page, current URL: {current_url}"
        assert checkout_total == confirm_page_total, f"Confirmation total ({confirm_page_total})" \
                                                     f" should be the same as in checkout - {checkout_total}"

    @pytest.mark.smoke
    def test_successful_order(self, checkout_page, confirm_page, shop_page, cart_page):
        logger.info("TEST: placement of order")
        checkout_page.fill_billing_details()
        checkout_page.click_continue()
        confirm_page.place_order()
        assert confirm_page.is_order_successful(), "Order should be successful"

    def test_checkout_validation_with_empty_required_fields(self, checkout_page):
        logger.info("TEST: Checkout validation with empty fields")

        ''' to be implemented! '''

        logger.info("Form validation working for empty required fields")

    def test_order_review_displays_correct_items(self, checkout_page, cart_page):
        logger.info("TEST: Order review displays correct items")
        checkout_page.click_continue()
        ''' to be implemented! '''

        logger.info(f"Order review shows  product(s), total: ")
