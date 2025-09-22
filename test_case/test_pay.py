import time
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from appium.webdriver.common.appiumby import AppiumBy as By
from appium import webdriver
from appium.options.android import UiAutomator2Options

from util import logger, webdriver_util
from util.input_utils import KeyInputHelper
from util.webdriver_util import find_one_element_by_xpath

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


@allure.epic("finshell_pay")
@allure.feature("功能测试")
class TestPay:
    @allure.story("查看账单功能")
    @allure.title("测试查看账单功能")
    @allure.description("1.点击Hometab跳转home页面"
                        "2.点击My Bills跳转My Bills页面"
                        "3.判断是否有Pay，如果有点击Pay；如果没有返回Home首页"
                        "4.点击pay待支付账单"
                        "5.点击pay支付账单"
                        "6.点击Understand"
                        "7.点击Proceed"
                        "8.输入密码")
    def test_Pay(self, driver):
        # 先登录指定账号
        self.login_to_account(driver)
        # 执行支付测试
        self.to_home(driver)
        self.to_myBills(driver)
        self.to_pay(driver)
        self.to_pay1(driver)
        self.to_understand(driver)
        #self.to_Proceed(driver)
        self.enter_passwd(driver)

    def to_home(self, driver):
        find_el_xpath = '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textView" and @text="Home"]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_el_xpath, wait_time=10)
        tabbar_el.click()
        logger.info("start 点击去 home 页面顶部")

    def to_pay(self, driver):
        # 检查是否存在支付按钮（金额可以是任意数字）
        pay_button_xpath = '//android.widget.TextView[contains(@text, "Pay ₹")]'
        try:
            pay_button = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=pay_button_xpath, wait_time=30)
            if pay_button:
                pay_button.click()
                logger.info("找到支付按钮，执行支付操作")
            else:
                logger.info("未找到支付按钮")
        except Exception as e:
            logger.warning(f"查找支付按钮时出错: {str(e)}")
        logger.info("点击Pay进入支付页面")

    def to_myBills(self, driver):
        # 查找My Bills标签，如果没有则下滑页面
        mybills_xpath = '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textViewRightButton" and @text="My Bills"]'
        
        for attempt in range(10):  # 最多尝试10次
            mybills_element = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=mybills_xpath, wait_time=5)
            if mybills_element:
                logger.info("找到My Bills标签，执行点击操作")
                mybills_element.click()
                logger.info("点击进入账单记录页面")
                return
            
            # 没找到，下滑页面
            logger.info(f"第{attempt + 1}次下滑页面查找My Bills标签")
            webdriver_util.scroll_down(driver)
            time.sleep(1)
        
        logger.warning("多次下滑后仍未找到My Bills标签")

    def to_pay1(self, driver):
        logger.info("点击支付订单")
        find_pay1_xpath = '//android.widget.TextView[@text="Pay"]'
        tabber_pay1 = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_pay1_xpath,wait_time=30)
        tabber_pay1.click()

    def to_understand(self, driver):
        logger.info("点击OK,I Understand")
        find_understand_xpath = '//android.widget.RelativeLayout[@content-desc="btn_linkedaccounts_proceedbutton_pay"]'
        tabber_understand = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_understand_xpath,wait_time=30)
        tabber_understand.click()

    def to_Proceed(self, driver):
        find_proceed_xpath = '//android.widget.TextView[@content-desc="msg_text" and @text="Proceed to pay"]'
        tabber_proceed = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_proceed_xpath, wait_time=30)
        tabber_proceed.click()
        logger.info("点击Proceed to pay")

    def enter_passwd(self, driver):
        # 输入六位数密码，例如：123456
        KeyInputHelper.input_numbers(driver, "123456")
        #KeyInputHelper.press_enter(driver)
        enter_xpath = '//android.widget.TableLayout[@resource-id="com.finshell.fin1:id/fragmentTelKeyboard"]/android.widget.TableRow[4]/android.widget.ImageView[2]'
        tabber_enter = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=enter_xpath)
        tabber_enter.click()
        logger.info("输入密码，确认")
    
    @allure.step("登录指定账号")
    def login_to_account(self, driver):
        """登录指定账号"""
        logger.info("开始登录指定账号")
        
        # 点击去 me 页面
        find_tabbar_xpath = f'(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[4]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_tabbar_xpath, wait_time=30)
        time.sleep(2)
        tabbar_el.click()
        time.sleep(2)
        logger.info("已点击Me选项卡")
        
        # 点击去登录页面
        find_click_to_login_xpath = f'(//android.widget.TextView[@text="Click To Login"])'
        logger.info("查找去登录页面的按钮")
        click_to_login_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_click_to_login_xpath, wait_time=30)
        logger.info("点击去登录页面的按钮")
        click_to_login_el.click()
        time.sleep(2)
        logger.info("已进入登录页面")
        
        # 输入手机号
        logger.info("查找手机输入框元素")
        login_account_xpath = f'(// android.widget.EditText)'
        logger.info("查找手机输入框元素")
        login_account_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=login_account_xpath, wait_time=30)
        logger.info("输入手机号")
        # 输入账号
        login_account_el.send_keys("7000000101")
        time.sleep(2)
        
        # 输入OTP验证码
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
        logger.info("输入验证码: 123456")
        for i in "123456":
            driver.press_keycode(keyword_map[i])
        time.sleep(3)
        logger.info("已成功登录指定账号")