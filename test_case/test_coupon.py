import time
import allure
import pytest
from appium.options.android import UiAutomator2Options
from appium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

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

@allure.feature("优惠券")
class TestCoupon:
    """优惠券测试类"""

    @allure.story("优惠券")
    @allure.title("测试优惠券")
    @allure.description("""
    1. 测试优惠券页面
    2. 循环打开优惠券页面并进入详情页
    """)
    @allure.tag("coupon")
    @pytest.mark.parametrize('loop_open_coupon_param',
                             yaml_util.read_yaml('test_case.yaml')['loop_open_coupon'])
    def test_loop_open_coupon(self, driver, loop_open_coupon_param: 'dict'):
        """循环打开优惠券页面测试"""
        loop_count = loop_open_coupon_param.get('loop')
        if loop_count <= 0:
            return
            
        home_wait_time = loop_open_coupon_param.get('home_wait_time', 1)  # 默认等待1秒
        coupon_page_wait_time = loop_open_coupon_param.get('desktop_wait_time', 1)  # 默认等待1秒
        
        logger.info(f"循环次数: {loop_count}")
        
        # 进入优惠券页面
        coupon_tabbar = WebDriverWait(driver, 30).until(EC.visibility_of_element_located(
            (By.XPATH, '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textView" and @text="Coupon"]')))
        coupon_tabbar.click()
        time.sleep(3)
        
        # 定位优惠券分类页面
        category_page = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(
            (By.XPATH, '//android.widget.TextView[@text="Category"]')))
        category_page.click()
        time.sleep(3)
        
        # 点击Featured分类
        webdriver_util.find_one_element_by_xpath(driver, xpath='//android.widget.TextView[@text="Travel"]',
                                                 wait_time=30).click()
        time.sleep(3)
        logger.info("点击Featured分类")
        
        # 循环打开优惠券详情页
        for i in range(loop_count):
            try:
                # 点击第一张优惠券
                first_coupon = webdriver_util.find_one_element_by_xpath(
                    driver, 
                    xpath='//android.view.View[@resource-id="root"]/android.view.View[2]/android.view.View[2]',
                    wait_time=10
                )
                if first_coupon and first_coupon.is_displayed():
                    time.sleep(home_wait_time)  # 在首页等待
                    first_coupon.click()
                    logger.info(f"第 {i + 1} 次进入优惠券详情页")
                    time.sleep(coupon_page_wait_time)  # 在优惠券详情页等待
                    driver.back()  # 返回优惠券列表页
                    time.sleep(2)  # 等待页面加载
            except NoSuchElementException:
                logger.warning("未找到优惠券，测试终止")
                break
                
        # 返回首页
        driver.back()
        driver.back()
        driver.back()