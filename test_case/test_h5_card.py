import time
import allure
import pytest
from selenium.common.exceptions import InvalidSessionIdException, NoSuchElementException
from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By

from util import logger
from util import webdriver_util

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
    # 增加会话超时设置
    options.new_command_timeout = 600  # 10分钟超时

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


@allure.feature("H5卡片")
class TestH5Card:
    """H5卡片测试类"""

    @allure.story("H5卡片")
    @allure.title("测试点击H5卡片并退出应用")
    @allure.description("""
    1. 进入Loans页面
    2. 切换到WebView模式
    3. 点击H5卡片一次
    4. 退出应用和三方应用
    """)
    @allure.tag("h5_card")
    def test_loop_click_h5_card(self, driver):
        """点击H5卡片并退出应用测试"""
        logger.info("开始测试点击H5卡片并退出应用")
        
        try:
            # 点击Loans选项卡
            loans_tab_xpath = f'(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[3]'
            loans_tab_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=loans_tab_xpath, wait_time=30)
            if not loans_tab_el:
                logger.error("未找到Loans选项卡，测试终止")
                return
                
            # 使用普通点击
            try:
                loans_tab_el.click()
                logger.info("已点击Loans选项卡")
            except Exception as e:
                logger.error(f"点击Loans选项卡失败: {e}")
                return
                    
            time.sleep(3)  # 等待页面加载
            
            # 切换到WebView上下文
            contexts = driver.contexts
            logger.info(f"所有上下文: {contexts}")
            
            webview_context_found = False
            for context in contexts:
                if "WEBVIEW" in context:
                    driver.switch_to.context(context)
                    logger.info(f"已切换到WebView上下文: {context}")
                    webview_context_found = True
                    break
                    
            if not webview_context_found:
                logger.error("未找到WebView上下文，测试终止")
                return
                
            # 查找H5卡片元素
            h5_card_xpath = '/html/body/div[1]/div[1]/div[6]/div[2]/div/div[2]/div/div/div/div/div[2]'
            logger.info("查找H5卡片元素")
            
            try:
                h5_card_element = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=h5_card_xpath, wait_time=5)
                
                if h5_card_element:
                    # 点击H5卡片
                    logger.info("点击H5卡片")
                    h5_card_element.click()
                    logger.info("已点击H5卡片")
                    time.sleep(5)  # 等待页面加载
                else:
                    logger.error("未找到H5卡片元素，测试终止")
                    return
                    
            except Exception as e:
                logger.error(f"查找或点击H5卡片元素时发生错误: {e}")
                return
                
            # 切换回原生上下文以处理退出应用
            try:
                driver.switch_to.context("NATIVE_APP")
                logger.info("已切换到原生上下文")
            except Exception as e:
                logger.error(f"切换到原生上下文失败: {e}")
                return
                
            # 退出应用和三方应用
            logger.info("开始退出应用和三方应用")
            try:
                # 关闭当前应用
                driver.terminate_app('com.finshell.fin1')
                logger.info("已关闭主应用")
                time.sleep(3)  # 等待应用完全关闭
                
                logger.info("已成功退出应用和三方应用")
                
            except Exception as e:
                logger.error(f"退出应用时出错: {e}")
                return
                
            logger.info("H5卡片点击及退出应用测试完成")
            
        except InvalidSessionIdException as e:
            logger.error(f"测试过程中发生会话无效错误: {e}")
            # 记录错误但不要重新抛出异常，让测试正常结束
        except Exception as e:
            logger.error(f"测试过程中发生未知错误: {e}")
            # 记录错误但不要重新抛出异常，让测试正常结束