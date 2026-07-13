from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from page.components.navigation_bar import NavigationBar

from appium.webdriver.common.appiumby import By

from utils.driver_util import AppDriverMgr


class CheckoutInfoPage:
    def __init__(self,driver):
        self.driver=driver
        self.nav=NavigationBar(self.driver)
        self.first_name_input=(By.XPATH,"//android.widget.EditText[@content-desc='test-First Name']")
        self.last_name_input=(By.XPATH,"//android.widget.EditText[@content-desc='test-Last Name']")
        self.zip_input=(By.XPATH,"//android.widget.EditText[@content-desc='test-Zip/Postal Code']")
        self.continue_btn=(By.XPATH,"//android.widget.TextView[@text='CONTINUE']")
        self.error_tip=(By.XPATH,"//android.view.ViewGroup[@content-desc='test-Error message']/android.widget.TextView")

    def go_to_cart(self):
        self.nav.go_to_cart()

    def go_to_menu(self):
        self.nav.go_to_menu()

    def get_cart_badge_count(self):
        self.nav.get_cart_badge_count()

    def is_on_page(self):
        try:
            self.driver.find_element(by=By.XPATH, value="//android.widget.TextView[@text='CHECKOUT: INFORMATION']")
            return True
        except:
            return False

    def cancel(self):
        self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[@text='CANCEL']").click()

    def continues(self):
        WebDriverWait(self.driver,10).until(
        ec.element_to_be_clickable(self.continue_btn)
        ).click()

    def clear_all(self):
        self.driver.find_element(*self.first_name_input).clear()
        self.driver.find_element(*self.last_name_input).clear()
        self.driver.find_element(*self.zip_input).clear()


    def input_first_name(self,first_name):
        self.driver.find_element(*self.first_name_input).send_keys(first_name)

    def input_last_name(self,last_name):
        self.driver.find_element(*self.last_name_input).send_keys(last_name)

    def input_zip(self,zip_):
        self.driver.find_element(*self.zip_input).send_keys(zip_)

    def get_error_text(self):
        tip=WebDriverWait(self.driver,10).until(
            ec.presence_of_element_located(self.error_tip)
        ).text

        return tip






if __name__ == '__main__':
    d=AppDriverMgr.get_driver()
    check=CheckoutInfoPage(d)
    #check.cancel()
    check.input_first_name("张三")
    check.input_last_name("牛")
    check.continues()
    print(check.get_error_text())