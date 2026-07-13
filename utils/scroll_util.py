import time

from appium.webdriver.common.appiumby import AppiumBy

from appium.webdriver.common.appiumby  import By
class ScrollUtil:
    def __init__(self,driver):
        self.driver=driver

    def scroll_to_element(self,by,value):
        """
        通用滚动方法：调用方自己决定用
        :param by: "text","textContains,"className","description"等
        :param value: 对应的值
        :return:
        """
        if by == "text":
            selector=f'new UiSelector().text("{value}")'
        elif by == "textContains":
            selector=f'new UiSelector().textContains("{value}")'
        elif by=="className":
            selector=f'new UiSelector().className("{value}")'
        elif by == "description":
            selector=f'new UiSelector().description("{value}")'
        else:
            raise ValueError(f"不支持的查找方式：{by}")

        self.driver.find_element(
            by=AppiumBy.ANDROID_UIAUTOMATOR,
            value=f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView({selector})'
        )

    def swipe_up(self,duration=500):
        """
        向上滑动（从屏幕下半部滑向上半部 ）
        :param duration:
        :return:
        """
        size = self.driver.get_window_size()
        start_y = size['height'] * 0.8
        end_y = size['height'] * 0.2
        start_x = size['width'] * 0.5
        self.driver.swipe(start_x, start_y, start_x, end_y, duration)

    def swipe_down(self, duration=500):
        """
        向下滑动
        :param duration:
        :return:
        """
        size = self.driver.get_window_size()
        start_y = size['height'] * 0.2
        end_y = size['height'] * 0.8
        start_x = size['width'] * 0.5
        self.driver.swipe(start_x, start_y, start_x, end_y, duration)

    def remove_product_by_name(self, product_name, max_swipe_times=5):
        count = 0
        while count < max_swipe_times:
            try:
                # 尝试找 商品名对应的Remove按钮
                remove_xpath = f"//android.widget.TextView[@text='{product_name}']/../..//*[@content-desc='test-REMOVE']"
                remove_ele = self.driver.find_element(By.XPATH, remove_xpath)
                # 找到了直接点击
                remove_ele.click()
                return
            except:
                # 没找到，就往上滑一页
                # 通用屏幕滑动：不用写固定坐标，拿屏幕宽高自动算
                size = self.driver.get_window_size()
                start_x = size['width'] * 0.5
                start_y = size['height'] * 0.7
                end_y = size['height'] * 0.3
                self.driver.swipe(start_x, start_y, start_x, end_y, 600)
                count += 1

    def scroll_to_top(self, max_swipe=5):
        # 获取屏幕尺寸
        size = self.driver.get_window_size()
        mid_x = size['width'] * 0.5
        # 滑动起点偏下，终点偏上，往上翻页
        start_y = size['height'] * 0.25
        end_y = size['height'] * 0.75

        for _ in range(max_swipe):
            self.driver.swipe(mid_x, start_y, mid_x, end_y, 600)
            time.sleep(0.6)

