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


@allure.feature("生活缴费")
class TestLivingPayment:
    """生活缴费测试类"""

    @allure.story("生活缴费")
    @allure.title("测试生活缴费")
    @allure.description("""
    1. 测试生活缴费页面
    2. 循环进入生活缴费页面
    """)
    @allure.tag("living_payment")
    @pytest.mark.parametrize('living_payment_page_param',
                             yaml_util.read_yaml('test_case.yaml')['loop_open_living_payment_page'])
    def test_living_payment_page(self, driver, living_payment_page_param: 'dict'):
        """循环进入生活缴费页面测试"""
        loop_count = living_payment_page_param.get('loop')
        living_payment_page_wait_time = living_payment_page_param.get('living_payment_page_wait_time')
        home_page_wait_time = living_payment_page_param.get('home_page_wait_time')
        max_scrolls = living_payment_page_param.get('find_others_view_max_scrolls')
        # //android.widget.TextView[@text="Others"]
        # region 定位 Others
        others_text_view_xpath = '//android.widget.TextView[@text="Others"]'

        for _ in range(max_scrolls):
            try:
                others_view = driver.find_element(By.XPATH, others_text_view_xpath)
                if others_view is not None and others_view.is_displayed():
                    break
            except NoSuchElementException:
                pass
            previous_source = driver.page_source
            # 执行向下滚动，增加滚动距离（从屏幕底部85%滑动到顶部15%位置）
            webdriver_util.scroll_down(driver, start_y=None, end_y=None)
            time.sleep(1)  # 等待内容加载
            current_source = driver.page_source
            if current_source == previous_source:
                logger.warning("未找到元素： others_view")
                break  # 页面未变化，无法继续滚动
        # endregion
        for n in range(loop_count):
            others_view = driver.find_element(By.XPATH, others_text_view_xpath)
            if others_view is not None and others_view.is_displayed():
                time.sleep(home_page_wait_time)
                others_view.click()
                logger.info(f"第 {n + 1} 次进入生活缴费页面")
                time.sleep(living_payment_page_wait_time)
                driver.back()