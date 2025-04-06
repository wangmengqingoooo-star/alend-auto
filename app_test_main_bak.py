import subprocess
from time import sleep

from appium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

app_package = 'com.finshell.fin1'
app_activity = '"com.finshell.fin.activity.MainActivity"'
desired_caps = {
    "platformName": "Android",
    "platformVersion": "12",
    "appium:deviceName": "CPH2471",
    "appium:automationName": "UiAutomator2",
    "appium:appPackage": app_package,
    "appium:appActivity": app_activity,
    "appium:noReset": True
}
# 获取应用的内存使用情况
def get_memory_usage(app_package):
    command = f"adb shell dumpsys meminfo {app_package}"
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        return result.stdout
    else:
        return f"Error: {result.stderr}"

if __name__ == '__main__':
    driver = webdriver.Remote('http://localhost:4723', desired_caps)
    try:
        # 等待 TabBar 元素出现
        # wait = WebDriverWait(driver, 10)

        tabbar = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(
            (By.XPATH, '(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[4]')))

        print(tabbar)
        tabbar.click()
        sleep(3)
        driver.background_app(5)
        memory = get_memory_usage(app_package)
        print(memory)
        # driver.start_activity(app_package=app_package, app_activity=app_activity)
    finally:
        # 关闭应用
        driver.quit()
    print("ok")



