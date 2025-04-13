import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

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
    options = UiAutomator2Options()
    options.platform_name = 'Android'
    options.platform_version = '12'
    options.device_name = 'CPH2471'
    options.app_package = app_package
    options.app_activity = app_activity
    options.no_reset = True

    # 确保使用完整URL
    # appium_url = 'http://localhost:4723/wd/hub'

    driver = webdriver.Remote(appium_url, options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.fixture(scope="module")
def case_data():
    data = yaml_util.read_yaml('test_case.yaml')
    return data