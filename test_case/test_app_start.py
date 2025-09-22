import time
import allure
import pytest
from util import logger
from util import yaml_util

# 获取logger实例
logger = logger.logger(__name__)

# 应用包名
app_package = 'com.finshell.fin1'

@allure.feature("应用启动")
class TestAppStart:
    """应用启动测试类"""

    @allure.story("应用启动")
    @allure.title("测试应用启动")
    @allure.description("""
    1. 测试应用启动
    2. 循环启动应用
    """)
    @allure.tag("start_app")
    @pytest.mark.parametrize('loop_start_app_param',
                             yaml_util.read_yaml('test_case.yaml')['loop_start_app'])
    def test_loop_start_app(self, driver, loop_start_app_param: 'dict'):
        """循环启动应用测试"""
        loop_count = loop_start_app_param.get('loop')
        home_wait_time = loop_start_app_param.get('home_wait_time')
        desktop_wait_time = loop_start_app_param.get('desktop_wait_time')
        for n in range(loop_count):
            logger.info(f"第 {n + 1} 次启动应用")
            driver.activate_app(app_package)
            time.sleep(home_wait_time)  # 在首页等待
            driver.terminate_app(app_package)
            time.sleep(desktop_wait_time)  # 在桌面等待