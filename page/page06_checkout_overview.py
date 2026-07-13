from appium.webdriver.common.appiumby import By

from page.components.navigation_bar import NavigationBar
from utils.driver_util import AppDriverMgr
from utils.get_all_product import get_all_product
from utils.scroll_util import ScrollUtil


class CheckoutOverviewPage:
    def __init__(self,driver):
        self.driver=driver
        self.nav=NavigationBar(self.driver)
        self.scroll=ScrollUtil(driver)

    def is_on_page(self):
        try:
            self.driver.find_element(by=By.XPATH, value="//android.widget.TextView[@text='CHECKOUT: OVERVIEW']")
            return True
        except:
            return False

    def go_to_cart(self):
        self.nav.go_to_cart()

    def go_to_menu(self):
        self.nav.go_to_menu()

    def get_cart_badge_count(self):
        self.nav.get_cart_badge_count()

    def cancel(self):
        self.scroll.scroll_to_element("text","CANCEL")
        self.driver.find_element(by=By.XPATH,value="//android.view.ViewGroup[@content-desc='test-CANCEL']").click()

    def finish(self):
        self.scroll.scroll_to_element("text","FINISH")
        self.driver.find_element(by=By.XPATH,value="//android.view.ViewGroup[@content-desc='test-FINISH']").click()

    def get_all_product(self):
        return get_all_product(self.driver)

    def get_tax(self):
        self.scroll.scroll_to_element("textContains","Tax: $")
        tax=self.driver.find_element(By.XPATH,"//android.widget.TextView[contains(@text,'Tax: $')]").text
        return float(tax.replace('Tax: $','').strip())

    def get_item_total(self):
        self.scroll.scroll_to_element("textContains","Item total")
        item_total=self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[contains(@text,'Item total')]").text
        return float(item_total.replace('Item total: $','').strip())

    def get_total(self):
        self.scroll.scroll_to_element("textContains", "Tax: $")
        tax = self.driver.find_element(By.XPATH, "//android.widget.TextView[contains(@text,'Total: $')]").text
        return float(tax.replace('Total: $', '').strip())

if __name__ == '__main__':
    driver=AppDriverMgr.get_driver()
    check=CheckoutOverviewPage(driver)
    #check.cancel()
    print(check.get_all_product())
    print(check.get_tax())
    print(check.get_total())
    check.finish()