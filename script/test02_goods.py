import pytest

from conftest import logged_in_driver
from page.page02_product_detail import ProductDetailPage
from page.page03_cart import CartPage
from page.page08_home import HomePage


class TestGoods:

    def test_homepage_add_goods_to_cart(self,logged_in_driver):
        add=HomePage(logged_in_driver)
        sum=add.get_cart_badge_count()
        add.add_to_cart("Sauce Labs Backpack")
        assert add.get_cart_badge_count() == sum+1

    def test_homepage_click_goods_by_name(self,logged_in_driver):
        click=HomePage(logged_in_driver)
        click.click_product_by_name("Sauce Labs Backpack")
        detail=ProductDetailPage(logged_in_driver,"Sauce Labs Backpack")
        assert detail.is_on_page()


    def test_homepage_remove_from_cart(self,logged_in_driver):
        remove=HomePage(logged_in_driver)
        remove.add_to_cart("Sauce Labs Backpack")
        sum=remove.get_cart_badge_count()
        remove.remove_from_cart("Sauce Labs Backpack")
        assert sum-1 == remove.get_cart_badge_count()


    def test_homepage_get_product_price(self,logged_in_driver):
        price=HomePage(logged_in_driver)
        assert "$29.99" == price.get_product_price("Sauce Labs Backpack")

    # def test_switch_to_grid_view(self,logged_in_driver):
    #     switch_to_grid_view=HomePage(logged_in_driver)
    #     switch_to_grid_view.switch_to_list_view()
    #     switch_to_grid_view.switch_to_grid_view()
    #
    # def test_switch_to_list_view(self,logged_in_driver):
    #     switch_to_list_view=HomePage(logged_in_driver)
    #     switch_to_list_view.switch_to_list_view()

    @pytest.mark.parametrize("sort_type,expect_func",[
        ("Name (A to Z)",lambda names:names==sorted(names)),
        ("Name (Z to A)",lambda names:names==sorted(names,reverse=True)),
        ("Price (low to high)",lambda prices:prices==sorted(prices)),
        ("Price (high to low)",lambda prices:prices==sorted(prices,reverse=True))
    ])
    def test_sort_by(self,logged_in_driver,sort_type,expect_func):
        sort=HomePage(logged_in_driver)
        sort.switch_to_list_view()
        sort.sort_by(sort_type)
        if "Price" in sort_type :
            values=sort.get_all_goods("price")
        else:
            values=sort.get_all_goods("name")

        assert expect_func(values)

    def test_product_detail_go_to_cart(self,logged_in_driver):
        go=ProductDetailPage(logged_in_driver,"Sauce Labs Backpack")
        home=HomePage(logged_in_driver)
        sum=home.get_cart_badge_count()
        go.go_to_cart()
        assert sum+1 == home.get_cart_badge_count()

    def test_product_detail_remove_product(self,logged_in_driver):
        go = ProductDetailPage(logged_in_driver, "Sauce Labs Backpack")
        home = HomePage(logged_in_driver)
        sum = home.get_cart_badge_count()
        go.go_to_cart()
        go.remove()
        assert sum == home.get_cart_badge_count()

    def test_is_clickable_back_button_of_detail_page(self,logged_in_driver):
        go=ProductDetailPage(logged_in_driver, "Sauce Labs Backpack")
        home = HomePage(logged_in_driver)
        home.click_product_by_name("Sauce Labs Backpack")
        go.back_to_products()
        assert home.is_on_page()


