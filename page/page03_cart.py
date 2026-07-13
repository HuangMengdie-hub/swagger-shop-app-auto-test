import time

from appium.webdriver.common.appiumby import By

from page.components.navigation_bar import NavigationBar
from utils.driver_util import AppDriverMgr
from utils.get_all_product import get_all_product
from utils.scroll_util import ScrollUtil


class CartPage:

    def __init__(self,driver):
        self.driver=driver
        self.nav=NavigationBar(self.driver)
        self.scroll=ScrollUtil(driver)


    def is_on_page(self):
        try:
            self.driver.find_element(by=By.XPATH, value="//android.widget.TextView[@text='YOUR CART']")
            return True
        except:
            return False

    def continue_shop(self):
        self.scroll.scroll_to_element("text","CONTINUE SHOPPING")
        self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[@text='CONTINUE SHOPPING']").click()


    def checkout(self):
        self.scroll.scroll_to_element("text","CHECKOUT")
        self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[@text='CHECKOUT']").click()

    def go_to_cart(self):
        self.nav.go_to_cart()

    def go_to_menu(self):
        self.nav.go_to_menu()

    def get_cart_badge_count(self):
        return self.nav.get_cart_badge_count()

    def remove_product_by_name(self,product_name):
        self.scroll.scroll_to_element("text",product_name)
        #self.driver.find_element(By.XPATH,f"//*[@text='{product_name}']/../..//*[@content-desc='test-REMOVE']").click()
        self.scroll.remove_product_by_name(product_name)

    def get_all_cart_items(self):

        return get_all_product(self.driver)




if __name__ == '__main__':
    d=AppDriverMgr.get_driver()
    check=CartPage(d)
    #check.checkout()
    #check.continue_shop()
    #check.remove_product_by_name("Sauce Labs Bolt T-Shirt")
    s=ScrollUtil(d)
    s.scroll_to_top()
    print(check.get_all_cart_items())