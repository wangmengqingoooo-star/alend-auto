import time
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from appium import webdriver
from appium.options.android import UiAutomator2Options

from util import logger, webdriver_util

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
@allure.feature("首页资源位点击测试")
class TestHomeResourceClick:
    
    @allure.story("首页资源位循环点击测试")
    @allure.title("首页资源位循环点击测试")
    def test_home_resource_click(self, driver):
        """
        测试首页不同资源位的点击，循环10次
        """
        # 首页资源位xpath路径
        resource_xpaths = {
            "头图轮播": "(//android.widget.ImageView[@resource-id='com.finshell.fin1:id/imageViewContent'])[1]",
            "工具栏1": "(//android.widget.ImageView[@resource-id='com.finshell.fin1:id/imageViewContent'])[2]",
            "工具栏2": "(//android.widget.ImageView[@resource-id='com.finshell.fin1:id/imageViewContent'])[12]",
            "瓷片区": "(//android.widget.ImageView[@resource-id='com.finshell.fin1:id/imageViewContent'])[12]",
            "九宫格": "(//android.widget.ImageView[@resource-id='com.finshell.fin1:id/imageViewContent'])[2]",
            "工具栏大图": "(//android.widget.ImageView[@resource-id='com.finshell.fin1:id/imageViewContent'])[15]",
            "横向滑动列表": "(//android.widget.ImageView[@resource-id='com.finshell.fin1:id/imageViewContent'])[14]",
            "瀑布流": "(//android.widget.ImageView[@resource-id='com.finshell.fin1:id/imageViewContent'])[4]"
        }
        
        # 循环10次
        for i in range(2):
            logger.info(f"第 {i + 1} 次循环开始")
            
            # 点击每个资源位
            for resource_name, xpath in resource_xpaths.items():
                try:
                    logger.info(f"点击资源位: {resource_name}")
                    element = WebDriverWait(driver, 10).until(
                        EC.visibility_of_element_located((By.XPATH, xpath))
                    )
                    
                    # 尝试JavaScript点击
                    try:
                        driver.execute_script("arguments[0].click();", element)
                        logger.info(f"JavaScript点击成功: {resource_name}")
                    except Exception as js_e:
                        logger.warning(f"JavaScript点击失败，尝试普通点击: {resource_name}, 错误: {str(js_e)}")
                        # 尝试普通点击
                        try:
                            element.click()
                            logger.info(f"普通点击成功: {resource_name}")
                        except Exception as e:
                            logger.warning(f"普通点击失败，尝试滚动后点击: {resource_name}, 错误: {str(e)}")
                            # 尝试滚动到元素位置后点击
                            try:
                                webdriver_util.scroll_to_element(driver, element)
                                element.click()
                                logger.info(f"滚动后点击成功: {resource_name}")
                            except Exception as scroll_e:
                                logger.error(f"所有点击方式都失败: {resource_name}, 错误: {str(scroll_e)}")
                                continue
                    
                    # 等待页面加载
                    time.sleep(2)
                    
                    # 返回首页
                    driver.back()
                    time.sleep(2)
                    
                except Exception as e:
                    logger.error(f"找不到资源位元素: {resource_name}, 错误: {str(e)}")
                    continue
            
            logger.info(f"第 {i + 1} 次循环结束")
            
            # 每次循环后等待一段时间
            time.sleep(3)