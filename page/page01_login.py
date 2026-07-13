from appium.webdriver.common .appiumby  import By
import time

from appium.webdriver.webdriver import WebDriver

from utils.driver_util import AppDriverMgr
from utils.scroll_util import ScrollUtil

class LoginPage:
    def __init__(self,driver:WebDriver):
        self.driver=driver
        self.scroll=ScrollUtil(driver)

    def app_login_page(self) :
        #driver.find_element(by=By.XPATH ,value="//android.widget.EditText[@text='Username']").send_keys(username)
        #driver.find_element(by=By.XPATH ,value="//android.widget.EditText[@text='Password']").send_keys(passwd)
        self.scroll.scroll_to_element("text","problem_user")
        self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[@text='problem_user']").click()
        time.sleep(1)
        self.scroll.scroll_to_element("text","LOGIN")
        self.driver.find_element(by=By.XPATH ,value="//android.widget.TextView[@text='LOGIN']").click()

    def is_on_page(self):
        try:
            self.driver.find_element(by=By.XPATH, value="//android.widget.TextView[@text='LOGIN']")
            return True
        except:
            return False

if __name__ == '__main__':
    d=AppDriverMgr.get_driver()
    L=LoginPage(d)
    L.app_login_page()