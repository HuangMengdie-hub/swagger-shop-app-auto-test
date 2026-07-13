from page.page01_login import LoginPage
from page.page03_cart import CartPage
from page.page04_menu import MenuPage
from page.page08_home import HomePage


class TestMenu:
    def test_home_go_to_cart(self,logged_in_driver):
        home=HomePage(logged_in_driver)
        home.go_to_cart()
        cart=CartPage(logged_in_driver)
        assert cart.is_on_page()

    def test_home_go_to_menu(self,logged_in_driver):
        home=HomePage(logged_in_driver)
        home.go_to_menu()
        menu=MenuPage(logged_in_driver)
        assert menu.is_on_page()
        menu.all_items()
        assert home.is_on_page()
        home.go_to_menu()
        menu.close()
        assert home.is_on_page()
        home.go_to_menu()
        menu.logout()
        login=LoginPage(logged_in_driver)
        assert login.is_on_page()


