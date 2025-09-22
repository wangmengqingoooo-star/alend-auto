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


@allure.feature("Tab栏切换")
class TestTabSwitch:
    """Tab栏切换测试类"""

    @allure.story("Tab栏切换")
    @allure.title("测试Tab栏切换")
    @allure.description("""
    1. 测试Tab栏切换
    2. 循环切换Tab栏
    """)
    @allure.tag("tab_switch")
    @pytest.mark.parametrize('loop_switch_tabbar_param',
                             yaml_util.read_yaml('test_case.yaml')['loop_switch_tabbar'])
    def test_loop_switch_tabbar(self, driver, loop_switch_tabbar_param: 'dict'):
        """循环切换Tab栏测试"""
        loop_count = loop_switch_tabbar_param.get('loop')
        tabbar_wait_time = loop_switch_tabbar_param.get('home_wait_time')
        for n in range(loop_count):
            logger.info(f"第 {n + 1} 次切换Tab栏")
            find_tabbar_xpath = f'//android.widget.GridView[@resource-id="com.finshell.fin1:id/recyclerViewTab"]/android.view.ViewGroup[{n % 4 + 1}]'
            tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_tabbar_xpath,
                                                                 wait_time=30)
            tabbar_el.click()
            time.sleep(tabbar_wait_time)