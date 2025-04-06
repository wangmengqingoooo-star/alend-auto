import pytest
from appium import webdriver

from util import yaml_util

app_package = 'com.finshell.fin1'
app_activity = 'com.finshell.fin.activity.MainActivity'
desired_caps = {
    "platformName": "Android",
    "platformVersion": "12",
    "appium:deviceName": "CPH2471",
    "appium:automationName": "UiAutomator2",
    "appium:appPackage": app_package,
    "appium:appActivity": app_activity,
    "appium:noReset": True
}

appium_url = 'http://localhost:4723'


@pytest.fixture(scope="module")
def driver():
    # 配置Appium的desired capabilities
    # 初始化Appium的driver
    driver = webdriver.Remote(appium_url, desired_caps)
    driver.implicitly_wait(10)  # 设置隐式等待时间
    yield driver  # 将driver对象传递给测试函数
    driver.quit()  # 测试完成后退出driver


@pytest.fixture(scope="module")
def case_data():
    data = yaml_util.read_yaml('test_case.yaml')
    return data