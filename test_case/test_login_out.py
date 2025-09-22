import time
import allure
import pytest
from selenium.common.exceptions import NoSuchElementException
from appium.webdriver.common.appiumby import AppiumBy as By
from appium import webdriver
from appium.options.android import UiAutomator2Options

from util import logger
from util import webdriver_util
from util import yaml_util

# 获取logger实例
logger = logger.logger(__name__)

# 应用包名
app_package = 'com.finshell.fin1'


@pytest.fixture
def driver():
    # 配置Appium启动参数
    app_package = 'com.finshell.fin1'
    app_activity = 'com.finshell.fin.activity.MainActivity'
    appium_url = 'http://localhost:4723'

    # 启动Appium会话
    options = UiAutomator2Options()
    options.platform_name = 'Android'
    options.platform_version = '15'
    options.device_name = 'CPH2521'
    options.app_package = app_package
    options.app_activity = app_activity
    options.no_reset = True
    options.chromedriver_executable = r"D:\develop\chromedriver-win64\chromedriver-win64\chromedriver.exe"
    options.ignore_hidden_api_policy_error = True

    driver = webdriver.Remote(appium_url, options=options)
    driver.implicitly_wait(10)
    
    # 启动应用
    driver.activate_app(app_package)
    logger.info("已启动应用")
    
    yield driver
    
    # 关闭应用
    try:
        driver.terminate_app(app_package)
        logger.info("已关闭应用")
    except Exception as e:
        logger.error(f"关闭应用时出错: {e}")
    
    # 安全关闭会话
    try:
        driver.quit()
    except Exception as e:
        logger.error(f"关闭驱动时出错: {e}")
    print("测试结束，已关闭驱动。")


@allure.feature("退出登录")
class TestLoginOut:
    """退出登录测试类"""

    @allure.story("退出登录功能")
    @allure.title("测试退出登录功能")
    @allure.description("""
        1. 点击Me选项卡
        2. 向下滑动页面
        3. 点击Settings
        4. 点击Sign Out
        5. 点击Exit
        """)
    def test_login_out(self, driver):
        """退出登录测试"""
        self.click_me(driver)
        self.scroll_and_click_settings(driver)
        self.click_sign_out(driver)
        self.click_exit(driver)

    @allure.step("点击Me选项卡")
    def click_me(self, driver):
        """点击Me选项卡"""
        logger.info("点击Me选项卡")
        me_xpath = '(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[4]'
        me_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=me_xpath, wait_time=30)
        if me_el:
            me_el.click()
            time.sleep(2)
            logger.info("成功点击Me选项卡")
        else:
            logger.error("未找到Me选项卡")

    @allure.step("向下滑动页面并点击Settings")
    def scroll_and_click_settings(self, driver):
        """向下滑动页面并点击Settings"""
        logger.info("向下滑动页面")
        # 向下滑动页面
        webdriver_util.scroll_down(driver)
        time.sleep(2)
        
        logger.info("点击Settings")
        settings_xpath = '//android.view.View[@resource-id="root"]/android.view.View[13]'
        settings_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=settings_xpath, wait_time=30)
        if settings_el:
            settings_el.click()
            time.sleep(2)
            logger.info("成功点击Settings")
        else:
            logger.error("未找到Settings按钮")

    @allure.step("点击Sign Out")
    def click_sign_out(self, driver):
        """点击Sign Out"""
        logger.info("点击Sign Out")
        sign_out_xpath = '//android.view.View[@resource-id="root"]/android.view.View[4]'
        sign_out_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=sign_out_xpath, wait_time=30)
        if sign_out_el:
            sign_out_el.click()
            time.sleep(2)
            logger.info("成功点击Sign Out")
        else:
            logger.error("未找到Sign Out按钮")

    @allure.step("点击Exit")
    def click_exit(self, driver):
        """点击Exit"""
        logger.info("点击Exit")
        exit_xpath = '//android.widget.TextView[@text="Exit"]'
        exit_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=exit_xpath, wait_time=30)
        if exit_el:
            exit_el.click()
            time.sleep(2)
            logger.info("成功点击Exit")
        else:
            logger.error("未找到Exit按钮")