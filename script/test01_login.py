import time

from page.page01_login import LoginPage

from utils.driver_util import AppDriverMgr


class Testlogin:
    @staticmethod
    def setup_method(self):
        AppDriverMgr.restart_app()
    @staticmethod
    def teardown_class(self):
        AppDriverMgr.restart_app()

    def test01_login_success(self,driver):
        login_page=LoginPage(driver)
        login_page.app_login_page()
        time.sleep(3)#加显示等待
        assert  "PRODUCTS" in driver.page_source

    def test_login_false(self,driver):
        login_page=LoginPage(driver)
        login_page.app_login_page()
        assert 'a' != driver.page_source

