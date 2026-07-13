import time


from page.page05_checkout_info import CheckoutInfoPage
from page.page06_checkout_overview import CheckoutOverviewPage
from page.page07_checkout_complete import CheckoutCompletePage
from page.page08_home import HomePage
from utils.get_all_product import get_all_product


class TestCheckout:
    def test_empty_firstname_error(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        check.clear_all()
        check.input_last_name("三")
        check.input_first_name("")
        check.input_zip("中国北京")
        check.continues()
        time.sleep(1)
        alert=check.get_error_text()
        assert "First Name" in alert

    def test_empty_lastname_error(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        check.clear_all()
        check.input_first_name("张")
        check.input_zip("中国北京")
        check.continues()
        alert=check.get_error_text()
        assert "Last Name" in alert

    def test_empty_zip_error(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        check.clear_all()
        check.input_first_name("张")
        check.input_last_name("三")
        check.continues()
        alert=check.get_error_text()
        assert "Postal Code" in alert

    def test_only_firstname_error(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        check.clear_all()
        check.input_first_name("张")
        check.continues()
        alert=check.get_error_text()
        assert "Last Name" in alert

    def test_only_lastname_error(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        check.clear_all()
        check.input_last_name("三")
        check.input_first_name("")
        check.continues()
        alert=check.get_error_text()
        assert "First Name" in alert

    def test_only_zip_error(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        check.clear_all()
        check.input_zip("中国北京")
        check.continues()
        alert=check.get_error_text()
        assert "First Name" in alert

    def test_all_null_error(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        check.clear_all()
        check.continues()
        alert=check.get_error_text()
        assert "First Name" in alert

    def test_success(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        check.clear_all()
        check.input_first_name("张")
        check.input_last_name("张三")
        check.input_zip("中国北京")
        check.continues()
        overview=CheckoutOverviewPage(checkout_driver)
        assert overview.is_on_page()

    def test_cancel(self,checkout_driver):
        check=CheckoutInfoPage(checkout_driver)
        home=HomePage(checkout_driver)
        check.cancel()
        assert home.is_on_page()

    def test_confirm_item_total_price(self,confirm_order_driver):
        confirm=CheckoutOverviewPage(confirm_order_driver)
        item=get_all_product(confirm_order_driver)
        except_item_total = confirm.get_item_total()
        actual_item_total=0
        for i in item:
            actual_item_total+=i.get('price')*i.get('qty')
        assert except_item_total == actual_item_total

    def test_confirm_total_price(self,confirm_order_driver):
        confirm = CheckoutOverviewPage(confirm_order_driver)
        actual_total=confirm.get_item_total()+confirm.get_tax()
        except_total=confirm.get_total()
        assert except_total == actual_total

    def test_cancel_from_confirm_to_home(self,confirm_order_driver):
        confirm=CheckoutOverviewPage(confirm_order_driver)
        home=HomePage(confirm_order_driver)
        confirm.cancel()
        assert home.is_on_page()

    def test_finish_order(self,confirm_order_driver):
        confirm=CheckoutOverviewPage(confirm_order_driver)
        complete=CheckoutCompletePage(confirm_order_driver)
        confirm.finish()
        assert complete.is_on_page()

    def test_complete_page_back_home(self,complete_order_driver):
        complete=CheckoutCompletePage(complete_order_driver)
        home=HomePage(complete_order_driver)
        complete.back_home()
        assert home.is_on_page()

