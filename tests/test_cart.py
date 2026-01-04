import pytest
from utils.logger import logger


def verify_cart_items(self, cart_items, cart_total):
    expected_cart_total = 0
    for cart_item in cart_items:
        expected_cart_item_total = cart_item.get_product_quantity() * cart_item.get_product_price()
        cart_product_total = cart_item.get_product_total()
        assert expected_cart_item_total == cart_product_total, f"Cart Product Total ({cart_product_total}) " \
                                                               f"should amount to {expected_cart_item_total} "
        expected_cart_total += cart_product_total
    assert expected_cart_total == cart_total, f"Cart total ({cart_total}) " \
                                              f"should be the same as the sum of the Cart Products Total " \
                                              f"{expected_cart_total} "


@pytest.mark.cart
@pytest.mark.critical
class TestShoppingCart:

    def test_add_single_product_to_cart(self, shop_page, cart_page):
        logger.info("TEST: Add single product to Cart")
        # Add product from the first category to cart
        shop_page.navigate_to_mens_wear()
        product_name = shop_page.add_product_to_cart_by_index(0)
        assert shop_page.header.get_cart_count() == 1, "Cart should contain exactly 1 item after adding " \
                                                       "a single product"
        # Verify the selected product in the cart
        shop_page.header.open_cart_page()
        assert "cart" in cart_page.get_current_url(), "Should be redirected to cart page after opening cart"
        cart_item = cart_page.get_first_cart_item()
        assert cart_item.get_product_name() == product_name, f"Cart product name '{cart_item.get_product_name()}'" \
                                                             f" should match added product '{product_name}'"
        assert cart_item.get_product_quantity() == 1, f"Product quantity should be '1' but got" \
                                                      f" '{cart_item.get_product_quantity()}'"

    def test_add_multiple_products_to_cart(self, shop_page, cart_page):
        logger.info("TEST: Add multiple product to Cart")
        # Add 4 different products to cart
        product_names = []
        shop_page.navigate_to_mens_wear()
        product_names.append(shop_page.add_random_product_to_cart())
        shop_page.navigate_to_womens_wear()
        product_names.append(shop_page.add_random_product_to_cart())
        shop_page.navigate_to_kids_wear()
        product_names.append(shop_page.add_random_product_to_cart())
        shop_page.navigate_to_electronics()
        product_names.append(shop_page.add_random_product_to_cart())
        # Verify counts and product names
        assert shop_page.header.get_cart_count() == len(product_names), \
            f"Cart count {shop_page.header.get_cart_count()} should match number of added products" \
            f" {len(product_names)}"
        shop_page.header.open_cart_page()
        cart_items = cart_page.get_cart_items()

        assert len(cart_items) == len(product_names), f"Number of cart items {len(cart_items)}" \
                                                      f" should match number of added products {len(product_names)}"
        cart_product_names = [item.get_product_name() for item in cart_items]
        assert cart_product_names == product_names, f"Cart products {cart_product_names} should match added products" \
                                                    f" {product_names}"

    def test_cart_calculations_accuracy(self, shop_page, cart_page):
        logger.info("TEST: Cart calculations accuracy")
        # Add the same product 3 times
        shop_page.navigate_to_electronics()
        for i in range(3):
            product_name = shop_page.add_product_to_cart_by_index(0)
        assert shop_page.header.get_cart_count() == 1, f"Cart count {shop_page.header.get_cart_count()} " \
                                                       f"should match number of added products 1"
        # Verify existence in cart
        shop_page.header.open_cart_page()
        cart_item = cart_page.get_first_cart_item()
        assert cart_item.get_product_name() == product_name, f"Cart product name ({cart_item.get_product_name()}) " \
                                                             f"should match the added product {product_name}"
        # Verify quantity in cart
        cart_item_quantity = int(cart_item.get_product_quantity())
        cart_item_price = cart_item.get_product_price()
        cart_item_total = cart_item.get_product_total()
        cart_page.get_total()
        expected_total = cart_item_quantity * cart_item_price
        assert cart_item_total == expected_total, f"Cart product total ({cart_item_total}) should be {expected_total}"
        cart_total = cart_page.get_total()
        assert cart_total == expected_total, f"Cart total ({cart_total}) should match the cart item total" \
                                             f" {cart_item_total}"

    def test_update_cart_quantity(self, shop_page, cart_page):
        logger.info("TEST: Update cart quantity")
        # Adding product to cart
        shop_page.navigate_to_mens_wear()
        shop_page.add_product_to_cart_by_index(0)
        assert shop_page.header.get_cart_count() == 1, f"Cart count {shop_page.header.get_cart_count()} " \
                                                       f"should match number of added products - 1"
        # Adding second product to cart
        shop_page.navigate_to_mens_wear()
        shop_page.add_product_to_cart_by_index(1)
        assert shop_page.header.get_cart_count() == 2, f"Cart count {shop_page.header.get_cart_count()} " \
                                                       f"should match number of added products - 2"
        # Verifying quantity
        shop_page.header.open_cart_page()
        first_cart_item = cart_page.get_first_cart_item()
        cart_item_quantity = int(first_cart_item.get_product_quantity())
        assert cart_item_quantity == 1, f"Cart Product Quantity {cart_item_quantity}" \
                                        "should match number of added products - 1"
        # Setting new quantity (5) for the first product and verifying calculations
        first_cart_item.set_product_quantity(5)
        cart_items = cart_page.get_cart_items()
        verify_cart_items(self, cart_items, cart_page.get_total())

    def test_remove_item_from_cart(self, shop_page, cart_page):
        logger.info("TEST: Remove item from cart")
        # Add 2 products
        shop_page.navigate_to_womens_wear()
        for i in range(2):
            product = shop_page.get_product_by_index(i)
            product.add_to_cart()
        # Verify cart calculations
        shop_page.header.open_cart_page()
        cart_items = cart_page.get_cart_items()
        verify_cart_items(self, cart_items, cart_page.get_total())
        assert not cart_page.is_cart_empty(), "Cart should have items before removal"
        # Remove one item from cart and verify calculations
        cart_items[0].remove_item()
        cart_items = cart_page.get_cart_items()
        assert len(cart_items) == cart_page.header.get_cart_count()
        verify_cart_items(self, cart_items, cart_page.get_total())
        # Remove the final item and verify
        cart_items[0].remove_item()
        assert cart_page.is_cart_empty(), "Cart should be empty after removing item"
        assert cart_page.get_total() == 0, f"Cart total {cart_page.get_total()}  should be zero"

    @pytest.mark.smoke
    def test_proceed_to_checkout_and_complete_purchase(self, shop_page, cart_page, checkout_page, confirm_page):
        logger.info("TEST: Proceed to checkout from cart")
        # Add product to cart
        shop_page.navigate_to_mens_wear()
        shop_page.add_random_product_to_cart()
        shop_page.header.open_cart_page()
        cart_total = cart_page.get_total()
        # Verify the redirection to checkout
        cart_page.proceed_to_checkout()
        current_url = checkout_page.get_current_url()
        assert "checkout" in current_url, \
            f"Should navigate to checkout page, current URL: {current_url}"
