import pytest

from config import des_caps, product
from page.page01_login import LoginPage
from page.page03_cart import CartPage
from page.page05_checkout_info import CheckoutInfoPage
from page.page06_checkout_overview import CheckoutOverviewPage
from page.page08_home import HomePage
from utils.driver_util import AppDriverMgr


# scope="session"
@pytest.fixture(scope="session")
def driver():
    yield AppDriverMgr.get_driver()
    AppDriverMgr.quit_driver()

@pytest.fixture(scope="function")
def logged_in_driver(driver):
    driver.terminate_app(des_caps["appPackage"])
    driver.activate_app(des_caps["appPackage"])
    login_page=LoginPage(driver)
    login_page.app_login_page()
    return driver

@pytest.fixture(scope="function")
def cart_with_items_driver(logged_in_driver):
    home=HomePage(logged_in_driver)
    home.add_to_cart(product)
    home.go_to_cart()
    return logged_in_driver

@pytest.fixture(scope="function")
def checkout_driver(cart_with_items_driver):
    cart=CartPage(cart_with_items_driver)
    cart.checkout()
    return cart_with_items_driver

@pytest.fixture(scope="function")
def confirm_order_driver(checkout_driver):
    order=CheckoutInfoPage(checkout_driver)
    order.clear_all()
    order.input_first_name("李四")
    order.input_last_name("王五")
    order.input_zip("中国北京")
    order.continues()
    return checkout_driver

@pytest.fixture(scope="function")
def complete_order_driver(confirm_order_driver):
    confirm=CheckoutOverviewPage(confirm_order_driver)
    confirm.finish()
    return confirm_order_driver