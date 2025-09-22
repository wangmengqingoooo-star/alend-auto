import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

from util import yaml_util

app_package = 'com.finshell.fin1'
app_activity = 'com.finshell.fin.activity.MainActivity'
desired_caps = {
    "platformName": "Android",
    "platformVersion": "15",
    "appium:deviceName": "CPH2521",
    "appium:automationName": "UiAutomator2",
    "appium:appPackage": app_package,
    "appium:appActivity": app_activity,
    "appium:noReset": True
}

# appium_url = 'http://localhost:4723'


@pytest.fixture(scope="module")
def driver():
    options = UiAutomator2Options()
    options.platform_name = 'Android'
    options.platform_version = '15'
    options.device_name = 'CPH2521'
    options.app_package = app_package
    options.app_activity = app_activity
    options.no_reset = True
    options.ignore_hidden_api_policy_error = True

    # 确保使用完整URL
    appium_url = 'http://localhost:4723'

    driver = webdriver.Remote(appium_url, options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.fixture(scope="module")
def case_data():
    data = yaml_util.read_yaml('test_case.yaml')
    return data