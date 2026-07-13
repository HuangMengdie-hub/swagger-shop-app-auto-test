import time

from appium.webdriver.common.appiumby  import By

from page.components.navigation_bar import NavigationBar

from utils.scroll_util import ScrollUtil


class HomePage:
    def __init__(self,driver):
        self.driver=driver
        self.nav=NavigationBar(driver)
        self.scroll=ScrollUtil(self.driver)

    def click_product_by_name(self,product_name):
        self.scroll.scroll_to_element('text',product_name)
        self.driver.find_element(by=By.XPATH,value=f"//android.widget.TextView[@text='{product_name}']").click()

    def add_to_cart(self,product_name):
        self.scroll.scroll_to_element('text', product_name)
        self.driver .find_element(by=By.XPATH,
                                  value=f"//*[contains(@text,'{product_name}')]/../..//*[@content-desc='test-ADD TO CART']").click()
        time.sleep(1)

    def remove_from_cart(self,product_name):
        self.scroll.scroll_to_element('text', product_name)
        self.driver.find_element(by=By.XPATH,
                                 value=f"//*[contains(@text,'{product_name}')]/../..//*[@content-desc='test-REMOVE']").click()
        time.sleep(1)

    def get_product_price(self,product_name):
        self.scroll.scroll_to_element('text', product_name)
        xpath=f"//*[contains(@text,'{product_name}')]/../..//*[@content-desc='test-Price']"
        return self.driver.find_element(by=By.XPATH ,value=xpath).text

    def go_to_cart(self):
        self.nav.go_to_cart()

    def go_to_menu(self):
        self.nav.go_to_menu()

    def get_cart_badge_count(self):
        return self.nav.get_cart_badge_count()

    def switch_to_grid_view(self):
        self.driver.find_element(by=By.XPATH,value="//android.view.ViewGroup[@content-desc='test-Toggle']/android.widget.ImageView").click()

    def switch_to_list_view(self):
        self.driver.find_element(by=By.XPATH,value="//android.view.ViewGroup[@content-desc='test-Toggle']/android.widget.ImageView").click()

    def is_on_page(self):
        try:
            self.driver.find_element(by=By.XPATH,value="//android.widget.TextView[@text='PRODUCTS']")
            return True
        except:
            return False

    def _open_sort_menu(self):
        self.driver.find_element(by=By.XPATH,value=
        "//android.view.ViewGroup[@content-desc='test-Modal Selector Button']/android.view.ViewGroup/android.view.ViewGroup/android.widget.ImageView").click()

    def _select_sort_option(self,option_text):
        self.driver.find_element(by=By.XPATH,value=
        f"//android.widget.FrameLayout[@resource-id='android:id/content']/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.view.ViewGroup/../..//android.widget.TextView[@text='{option_text}']").click()

    def sort_by(self,option_text):
        self._open_sort_menu()
        time.sleep(1)
        self._select_sort_option(option_text)
        time.sleep(1)

    def get_all_goods(self,by):
        items = []
        old_size = 0
        while True:
            containers = self.driver.find_elements(by=By.XPATH,
                                              value=f'//android.view.ViewGroup[@content-desc="test-Item"]')
            for container in containers:
                try:
                    name = container.find_element(By.XPATH,
                                                  ".//*[@content-desc='test-Description']/android.widget.TextView[1]").text
                    price = container.find_element(By.XPATH,
                                                   ".//*[@content-desc='test-Price']/android.widget.TextView[1]").text
                    item_dict = ({"name": name,
                                  "price": float(price.replace('$', "")),
                                  })
                    if item_dict not in items:
                        items.append(item_dict)

                except:
                    continue

            if old_size == len(items):
                break
            old_size = len(items)
            screen_size = self.driver.get_window_size()
            start_x = screen_size['width'] * 0.5
            start_y = screen_size['height'] * 0.8
            end_y = screen_size['height'] * 0.3
            self.driver.swipe(start_x, start_y, start_x, end_y, 800)
        if by=="name":
            return [item[0] for item in items]
        elif by=="price":
            return [item[1] for item in items]
        else:
            return None

