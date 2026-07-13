from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

from config import command_execute, des_caps


class AppDriverMgr:
    """
    app驱动类
    """
    app_driver_instance = None
    @classmethod
    def get_driver(cls):
        if cls.app_driver_instance is not None:
            return cls.app_driver_instance
        else:
            option = UiAutomator2Options().load_capabilities(des_caps)
            cls.app_driver_instance = webdriver.Remote(command_executor=command_execute , options=option)
            cls.app_driver_instance .implicitly_wait(10)
            return cls.app_driver_instance

    @classmethod
    def quit_driver(cls):
        if cls.app_driver_instance is not None:
            time.sleep(3)
            cls.app_driver_instance.quit()
            cls.app_driver_instance = None
        else:
            pass

    @classmethod
    def restart_app(cls):
        """
        重新启动app
        :return:
        """
        if cls.app_driver_instance:
            cls.app_driver_instance .terminate_app(des_caps["appPackage"])
            cls.app_driver_instance .activate_app(des_caps["appPackage"])
        else:
            pass




if __name__ == '__main__':
    driver = AppDriverMgr.get_driver()
    print(f"Session ID: {driver.session_id}")