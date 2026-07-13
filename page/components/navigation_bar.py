from appium .webdriver.common.appiumby  import By


class NavigationBar:
    def __init__(self,driver):
        self.driver=driver

    def get_cart_badge_count(self):
        try:
            badge=self.driver .find_element(by=By.XPATH ,value=f"//*[@content-desc='test-Cart']//android.widget.TextView").text
            return int(badge)
        except:
            return 0

    def go_to_cart(self):
        self.driver.find_element(by=By.XPATH,value=f"//android.view.ViewGroup[@content-desc='test-Cart']/android.view.ViewGroup/android.widget.ImageView").click()

    def go_to_menu(self):
        self.driver.find_element(by=By.XPATH ,value="//android.view.ViewGroup[@content-desc='test-Menu']/android.view.ViewGroup/android.widget.ImageView").click()