from appium.webdriver.common.appiumby import By

from utils.driver_util import AppDriverMgr


class MenuPage:

    def __init__(self,driver):
        self.driver=driver

    def is_on_page(self):
        try:
            self.driver.find_element(by=By.XPATH, value="//android.widget.TextView[@text='ALL ITEMS']")
            return True
        except:
            return False

    def close(self):
        self.driver.find_element(by=By.XPATH,value="//android.view.ViewGroup[@content-desc='test-Close']/android.widget.ImageView").click()

    def all_items(self):
        self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[@text='ALL ITEMS']").click()

    def logout(self):
        self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[@text='LOGOUT']").click()


if __name__ == '__main__':
    driver=AppDriverMgr.get_driver()
    check=MenuPage(driver)
    check.close()
    #check.logout()
    #check.all_items()
