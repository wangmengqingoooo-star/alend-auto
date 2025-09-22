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


@allure.feature("页面滚动")
class TestPageScroll:
    """页面滚动测试类"""

    @allure.story("页面滚动")
    @allure.title("测试页面滚动")
    @allure.description("""
    1. 测试页面从顶部滚动到底模
    2. 测试的页面包含 首页，优惠券页面，贷超三个页面
    """)
    @allure.tag("home", "coupon", "loan")
    def test_to_page_bottom(self, driver):
        """测试页面滚动到底部"""
        self.to_home_bottom(driver)
        self.to_coupon_bottom(driver)
        self.to_loan_bottom(driver)

    @allure.step("测试首页的页面滚动")
    def to_home_bottom(self, driver):
        """测试首页的页面滚动"""
        logger.info("start 点击去 home 页面顶部")
        find_el_xpath = '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textView" and @text="Home"]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_el_xpath, wait_time=30)
        tabbar_el.click()
        self.scroll_page_to_bottom(driver)
        logger.info("end 滑动到 home 页面底部")

    @allure.step("测试Game页面滚动")
    def to_coupon_bottom(self, driver):
        """测试优惠券的页面滚动"""
        logger.info("start 点击去 Game 页面顶部")
        find_el_xpath = '//android.widget.GridView[@resource-id="com.finshell.fin1:id/recyclerViewTab"]/android.view.ViewGroup[2]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_el_xpath, wait_time=30)
        tabbar_el.click()
        self.scroll_page_to_bottom(driver)
        logger.info("end 滑动到 coupon 页面底部")

    @allure.step("测试贷超的页面滚动")
    def to_loan_bottom(self, driver):
        """测试贷超的页面滚动"""
        logger.info("start 点击去 loan 页面顶部")
        find_el_xpath = '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textView" and @text="Loans"]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_el_xpath, wait_time=30)
        tabbar_el.click()
        self.scroll_page_to_bottom(driver)
        logger.info("end 滑动到 loan 页面底部")

    def scroll_page_to_bottom(self, driver):
        """滚动页面到底部"""
        while True:
            previous_source = driver.page_source
            # 执行向下滚动
            webdriver_util.scroll_down(driver)
            time.sleep(1)  # 等待内容加载
            current_source = driver.page_source
            if current_source == previous_source:
                logger.info("已到达页面底部")
                break