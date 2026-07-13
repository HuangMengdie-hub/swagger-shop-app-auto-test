import time

from appium.webdriver.common.appiumby import By

from page.components.navigation_bar import NavigationBar
from utils.driver_util import AppDriverMgr
from utils.scroll_util import ScrollUtil


class ProductDetailPage:
    def __init__(self,driver,product_name):
        self.driver=driver
        self.product_name=product_name
        self.nav=NavigationBar(self.driver)
        self.scroll=ScrollUtil(driver)

    def go_to_cart(self):
        self.nav.go_to_cart()

    def go_to_menu(self):
        self.nav.go_to_menu()

    def get_cart_badge_count(self):
        return self.nav.get_cart_badge_count()

    def back_to_products(self):
        self.driver.find_element(by=By.XPATH,value="//android.view.ViewGroup[@content-desc='test-BACK TO PRODUCTS']").click()

    def get_product_name(self):
        self.scroll.scroll_to_element("text",self.product_name)
        return self.driver.find_element(by=By.XPATH,value=f"//android.widget.TextView[@text='{self.product_name}']").text

    def get_product_price(self):
        self.scroll.scroll_to_element("description","test-Price")
        return self.driver.find_element(by=By.XPATH,value=f"//android.widget.TextView[@content-desc='test-Price']").text

    def add_to_cart(self):
        self.scroll.scroll_to_element("text","ADD TO CART")
        self.driver.find_element(by=By.XPATH,value=f"//android.view.ViewGroup[@content-desc='test-ADD TO CART']").click()
        time.sleep(1)

    def remove(self):
        self.scroll.scroll_to_element("text", "REMOVE")
        self.driver.find_element(by=By.XPATH,value="//android.view.ViewGroup[@content-desc='test-REMOVE']").click()
        time.sleep(1)

    def is_on_page(self):
        try:
            self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[@text='BACK TO PRODUCTS']")
            return True
        except:
            return False

if __name__ == '__main__':
    driver=AppDriverMgr.get_driver()
    check=ProductDetailPage(driver,"Sauce Labs Backpack")
    print(check.get_product_name())
    print(check.get_product_price())
    #check.back_to_products()
    check.add_to_cart()
    assert 1 == check.get_cart_badge_count()
    check.remove()
    check.back_to_products()

