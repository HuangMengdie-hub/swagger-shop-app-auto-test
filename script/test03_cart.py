import time

from config import product
from page.page03_cart import CartPage
from page.page05_checkout_info import CheckoutInfoPage
from page.page08_home import HomePage


class TestCart:
    def test_remove_item(self,cart_with_items_driver):
        cart=CartPage(cart_with_items_driver)
        before=cart.get_cart_badge_count()
        cart.remove_product_by_name(product)
        time.sleep(1)
        after=cart.get_cart_badge_count()
        assert after == (before-1)

    def test_back_home(self,cart_with_items_driver):
        cart = CartPage(cart_with_items_driver)
        home=HomePage(cart_with_items_driver)
        cart.continue_shop()
        assert home.is_on_page()

    def test_go_to_checkout_page(self,cart_with_items_driver):
        cart = CartPage(cart_with_items_driver)
        check=CheckoutInfoPage(cart_with_items_driver)
        cart.checkout()
        assert check.is_on_page()
