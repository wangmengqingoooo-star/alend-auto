import time
from time import sleep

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


@allure.feature("登录功能")
class TestLoginOTP:
    """验证码登录测试类"""

    @allure.story("登录功能")
    @allure.title("测试登录功能")
    @allure.description("""
        1. 点击me 去到 me 的页面
        2. 点击 click to login
        3. 输入 10 位数的手机号
        4. 点击 get opt 并 输入验证码
        """)
    def test_login_otp(self, driver):
        """验证码登录测试"""
        self.to_me_page(driver)
        self.to_login_page(driver)
        self.input_phone_number(driver, phone_number="9806240801")
        self.input_verification_code(driver, code="123456")

    @allure.step("点击去 me 页面")
    def to_me_page(self, driver):
        """点击去 me 页面"""
        logger.info("去 me 的页面")
        find_tabbar_xpath = f'(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[4]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_tabbar_xpath, wait_time=30)
        time.sleep(2)
        tabbar_el.click()
        time.sleep(2)

    @allure.step("点击去登录页面")
    def to_login_page(self, driver):
        """点击去登录页面"""
        logger.info("去登录页面")
        find_click_to_login_xpath = f'(//android.widget.TextView[@text="Click To Login"])'
        logger.info("查找去登录页面的按钮")
        click_to_login_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_click_to_login_xpath,
                                                                     wait_time=30)
        logger.info("点击去登录页面的按钮")
        click_to_login_el.click()
        time.sleep(2)

    @allure.step("输入手机号")
    def input_phone_number(self, driver, phone_number):
        """输入手机号"""
        logger.info("查找手机输入框元素")
        # 找到点击登录的xpath，并点击
        login_account_xpath = f'(// android.widget.EditText)'
        logger.info("查找手机输入框元素")
        login_account_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=login_account_xpath,
                                                                    wait_time=30)
        logger.info(f"输入手机号: {phone_number}")
        # 输入账号
        login_account_el.send_keys(phone_number)
        time.sleep(2)

    @allure.step("输入验证码")
    def input_verification_code(self, driver, code):
        """输入验证码"""
        logger.info("查找OTP的xpath，并点击")
        OTP_xpath = f'(//android.view.View[@resource-id="root"]/android.view.View[2]/android.view.View[2])'
        logger.info("查找 发送验证码的按钮")
        OTP_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=OTP_xpath, wait_time=30)
        logger.info("点击发送验证码按钮")
        OTP_el.click()
        time.sleep(2)
        # 找到OTP的xpath，并点击
        password_xpath = f'(//android.widget.Button[@text="密码输入框"])'
        logger.info("查找密码输入框")
        password_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=password_xpath, wait_time=30)
        time.sleep(3)
        logger.info("点击密码输入框")
        password_el.click()
        keyword_map = {
            '0': 7,
            '1': 8,
            '2': 9,
            '3': 10,
            '4': 11,
            '5': 12,
            '6': 13,
            '7': 14,
            '8': 15,
            '9': 16,
        }
        logger.info(f"输入验证码: {code}")
        for i in code:
            driver.press_keycode(keyword_map[i])
        sleep(3)