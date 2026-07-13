from appium.webdriver.common.appiumby import By

from page.components.navigation_bar import NavigationBar
from utils.driver_util import AppDriverMgr


class CheckoutCompletePage:
    def __init__(self,driver):
        self.driver=driver
        self.nav=NavigationBar(self.driver)

    def is_on_page(self):
        try:
            self.driver.find_element(by=By.XPATH, value="//android.widget.TextView[@text='CHECKOUT: COMPLETE!']")
            return True
        except:
            return False

    def go_to_cart(self):
        self.nav.go_to_cart()

    def go_to_menu(self):
        self.nav.go_to_menu()

    def get_cart_badge_count(self):
        self.nav.get_cart_badge_count()

    def back_home(self):
        self.driver.find_element(by=By.XPATH,value="//android.view.ViewGroup[@content-desc='test-BACK HOME']").click()


if __name__ == '__main__':
    driver=AppDriverMgr.get_driver()
    check=CheckoutCompletePage(driver)
    assert check.is_on_page()
    check.back_home()
