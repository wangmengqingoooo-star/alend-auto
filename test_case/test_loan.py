from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

import time

import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from util import logger, webdriver_util
from util.input_utils import KeyInputHelper

logger = logger.logger(__name__)

# 应用包名
app_package = 'com.finshell.fin1'


@pytest.fixture
def driver():
    # 1. 配置Appium启动参数
    app_package = 'com.finshell.fin1'
    app_activity = 'com.finshell.fin.activity.MainActivity'
    appium_url = 'http://localhost:4723'

    # 2. 启动Appium会话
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
    
    driver.quit()
    print("测试结束，已关闭驱动。")


@allure.epic("finshell_pay")
@allure.feature("功能测试")
class TestLoan:
    @allure.story("贷款申请")
    @allure.title("测试贷款申请流程")
    @allure.description("""
        1. 启动应用
        2. 切换到WebView上下文
        3. 执行授信流程
        """)
    def test_loan_application(self, driver):
        # 先登录指定账号
        self.login_to_account(driver)
        
        # 步骤1：进入Loans页
        loans_page_xpath = '(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[3]'
        loans_page_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=loans_page_xpath, wait_time=10)
        if loans_page_el:
            loans_page_el.click()
            logger.info("已点击进入Loans页面")
            time.sleep(3)  # 等待页面加载
        else:
            logger.warning("未找到Loans页面入口")
            return
        
        # 步骤2：点击Apply Now按钮
        apply_now_xpath = '//android.widget.Button[@text="Apply Now"]'
        apply_now_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=apply_now_xpath, wait_time=10)
        if apply_now_el:
            apply_now_el.click()
            logger.info("已点击Apply Now按钮")
            time.sleep(3)  # 等待页面加载
        else:
            logger.warning("未找到Apply Now按钮")
            return
        
        # 获取所有上下文
        contexts = driver.contexts
        logger.info(f"所有上下文: {contexts}")
        
        # 切换到WebView上下文
        for context in contexts:
            if "WEBVIEW" in context:
                driver.switch_to.context(context)
                logger.info(f"已切换到WebView上下文: {context}")
                
                # 执行授信流程
                self.execute_loan_process(driver)
                
                # 切换回原生上下文
                driver.switch_to.context("NATIVE_APP")
                logger.info("已切换回原生上下文")
                break
        else:
            logger.warning("未找到WebView上下文")
    
    @allure.step("执行授信流程")
    def execute_loan_process(self, driver):
        logger.info("开始执行授信流程")
        
        # 第一页授信流程
        self.fill_first_page(driver)
        
        # 第二页授信流程
        self.fill_second_page(driver)
        
        logger.info("授信流程执行完成")
        driver.back()
    
    @allure.step("填写第一页授信信息")
    def fill_first_page(self, driver):
        logger.info("开始填写第一页授信信息")
        
        # 输入贷款金额
        loan_amount_xpath = "/html/body/div[1]/div/div/div[5]/div/div/div[1]/div[2]/div/div/div"
        loan_amount_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=loan_amount_xpath, wait_time=30)
        if loan_amount_el:
            loan_amount_el.click()
            logger.info("点击贷款金额输入框")
            time.sleep(2)  # 等待自定义键盘弹出
            
            # 使用KeyInputHelper输入金额
            KeyInputHelper.input_numbers(driver, "10000")
            logger.info("输入贷款金额: 10000")
            
            # 点击确认或完成按钮
            KeyInputHelper.press_enter(driver)
            logger.info("确认贷款金额输入")
        else:
            logger.warning("未找到贷款金额输入框")
        
        # 选择性别（默认选择男）
        gender_male_xpath = "//*[@id='root']/div/div/div[5]/div/div/div[4]/div[2]/div/div[1]"
        gender_male_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=gender_male_xpath, wait_time=30)
        if gender_male_el:
            # 尝试多种方式点击元素，避免元素被拦截
            try:
                # 先尝试普通点击
                gender_male_el.click()
                logger.info("选择性别: 男")
            except Exception as e:
                logger.warning(f"普通点击失败: {e}")
                try:
                    # 尝试使用JavaScript点击
                    driver.execute_script("arguments[0].click();", gender_male_el)
                    logger.info("使用JavaScript选择性别: 男")
                except Exception as e2:
                    logger.warning(f"JavaScript点击失败: {e2}")
                    # 尝试滚动到元素位置再点击
                    driver.execute_script("arguments[0].scrollIntoView(true);", gender_male_el)
                    time.sleep(1)
                    gender_male_el.click()
                    logger.info("滚动后选择性别: 男")
        else:
            logger.warning("未找到性别选择按钮")
        
        # 输入名字
        first_name_xpath = "//*[@id='firstName']"
        first_name_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=first_name_xpath, wait_time=30)
        if first_name_el:
            first_name_el.clear()
            first_name_el.send_keys("sun")
            logger.info("输入名字: sun")
        else:
            logger.warning("未找到名字输入框")
        
        # 输入姓氏
        last_name_xpath = "//*[@id='lastName']"
        last_name_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=last_name_xpath, wait_time=30)
        if last_name_el:
            last_name_el.clear()
            last_name_el.send_keys("sun")
            logger.info("输入姓氏: sun")
        else:
            logger.warning("未找到姓氏输入框")
        
        # 输入生日
        birthday_xpath = "//*[@id='root']/div/div/div[5]/div/div/div[5]/div[2]/div/div[2]"
        birthday_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=birthday_xpath, wait_time=30)
        if birthday_el:
            # 尝试多种方式点击元素，避免元素被拦截
            try:
                # 先尝试普通点击
                birthday_el.click()
                logger.info("点击生日输入框")
            except Exception as e:
                logger.warning(f"普通点击失败: {e}")
                try:
                    # 尝试使用JavaScript点击
                    driver.execute_script("arguments[0].click();", birthday_el)
                    logger.info("使用JavaScript点击生日输入框")
                except Exception as e2:
                    logger.warning(f"JavaScript点击失败: {e2}")
                    # 尝试滚动到元素位置再点击
                    driver.execute_script("arguments[0].scrollIntoView(true);", birthday_el)
                    time.sleep(1)
                    birthday_el.click()
                    logger.info("滚动后点击生日输入框")
            
            # 点击确认按钮
            confirm_xpath = "/html/body/div[5]/div[2]/button"
            confirm_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=confirm_xpath, wait_time=10)
            if confirm_el:
                # 尝试多种方式点击元素，避免元素被拦截
                try:
                    # 先尝试普通点击
                    confirm_el.click()
                    logger.info("点击生日确认按钮")
                except Exception as e:
                    logger.warning(f"普通点击失败: {e}")
                    try:
                        # 尝试使用JavaScript点击
                        driver.execute_script("arguments[0].click();", confirm_el)
                        logger.info("使用JavaScript点击生日确认按钮")
                    except Exception as e2:
                        logger.warning(f"JavaScript点击失败: {e2}")
                        # 尝试滚动到元素位置再点击
                        driver.execute_script("arguments[0].scrollIntoView(true);", confirm_el)
                        time.sleep(1)
                        confirm_el.click()
                        logger.info("滚动后点击生日确认按钮")
            else:
                logger.warning("未找到生日确认按钮")
        else:
            logger.warning("未找到生日输入框")
        
        # 输入PAN卡号
        pan_card_xpath = "//*[@id='panCardNum']"
        pan_card_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=pan_card_xpath, wait_time=30)
        if pan_card_el:
            pan_card_el.clear()
            pan_card_el.send_keys("qwert1234q")
            logger.info("输入PAN卡号: qwert1234q")
        else:
            logger.warning("未找到PAN卡号输入框")
        time.sleep(1)
        
        # 输入月收入
        monthly_income_xpath = "/html/body/div[1]/div/div/div[5]/div/div/div[7]/div[2]/div/div/div"
        monthly_income_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=monthly_income_xpath, wait_time=30)
        if monthly_income_el:
            # 尝试多种方式点击元素，避免元素被拦截
            try:
                # 先尝试普通点击
                monthly_income_el.click()
                logger.info("点击月收入输入框")
            except Exception as e:
                logger.warning(f"普通点击失败: {e}")
                try:
                    # 尝试使用JavaScript点击
                    driver.execute_script("arguments[0].click();", monthly_income_el)
                    logger.info("使用JavaScript点击月收入输入框")
                except Exception as e2:
                    logger.warning(f"JavaScript点击失败: {e2}")
                    # 尝试滚动到元素位置再点击
                    driver.execute_script("arguments[0].scrollIntoView(true);", monthly_income_el)
                    time.sleep(1)
                    monthly_income_el.click()
                    logger.info("滚动后点击月收入输入框")
            
            time.sleep(1)  # 等待自定义键盘弹出
            
            # 使用KeyInputHelper输入月收入
            KeyInputHelper.input_numbers(driver, "15000")
            logger.info("输入月收入: 15000")
            
            # 点击确认或完成按钮
            KeyInputHelper.press_enter(driver)
            logger.info("确认月收入输入")
        else:
            logger.warning("未找到月收入输入框")
        
        # 输入邮箱
        email_xpath = "//*[@id='email']"
        email_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=email_xpath, wait_time=30)
        if email_el:
            email_el.clear()
            email_el.send_keys("test920@email.com")
            logger.info("输入邮箱: test920@email.com")
        else:
            logger.warning("未找到邮箱输入框")
        
        # 点击Next按钮
        next_button_xpath = "//*[@id='root']/div/div/div[6]/div[1]"
        next_button_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=next_button_xpath, wait_time=30)
        if next_button_el:
            # 尝试多种方式点击元素，避免元素被拦截
            try:
                # 先尝试普通点击
                next_button_el.click()
                logger.info("点击Next按钮")
            except Exception as e:
                logger.warning(f"普通点击失败: {e}")
                try:
                    # 尝试使用JavaScript点击
                    driver.execute_script("arguments[0].click();", next_button_el)
                    logger.info("使用JavaScript点击Next按钮")
                except Exception as e2:
                    logger.warning(f"JavaScript点击失败: {e2}")
                    # 尝试滚动到元素位置再点击
                    driver.execute_script("arguments[0].scrollIntoView(true);", next_button_el)
                    time.sleep(1)
                    next_button_el.click()
                    logger.info("滚动后点击Next按钮")
            time.sleep(3)  # 等待页面跳转
        else:
            logger.warning("未找到Next按钮")
        
        logger.info("第一页授信信息填写完成")
    
    @allure.step("填写第二页授信信息")
    def fill_second_page(self, driver):
        logger.info("开始填写第二页授信信息")
        
        # 输入PIN码
        pin_code_xpath = "//*[@id='pinCode_number_input']"
        pin_code_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=pin_code_xpath, wait_time=30)
        if pin_code_el:
            # 尝试多种方式点击元素，避免元素被拦截
            try:
                # 先尝试普通点击
                pin_code_el.click()
                logger.info("点击PIN码输入框")
            except Exception as e:
                logger.warning(f"普通点击失败: {e}")
                try:
                    # 尝试使用JavaScript点击
                    driver.execute_script("arguments[0].click();", pin_code_el)
                    logger.info("使用JavaScript点击PIN码输入框")
                except Exception as e2:
                    logger.warning(f"JavaScript点击失败: {e2}")
                    # 尝试滚动到元素位置再点击
                    driver.execute_script("arguments[0].scrollIntoView(true);", pin_code_el)
                    time.sleep(1)
                    pin_code_el.click()
                    logger.info("滚动后点击PIN码输入框")
            time.sleep(1)  # 等待自定义键盘弹出
            
            # 使用KeyInputHelper输入PIN码
            KeyInputHelper.input_numbers(driver, "110011")
            logger.info("输入PIN码: 110011")
            
            # 点击确认或完成按钮
            KeyInputHelper.press_enter(driver)
            logger.info("确认PIN码输入")
        else:
            logger.warning("未找到PIN码输入框")
        
        # 选择就业类型
        employment_type_xpath = "/html/body/div[1]/div/div/div[5]/div[1]/div/div[4]/div[2]/div/div[2]"
        employment_type_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=employment_type_xpath, wait_time=30)
        if employment_type_el:
            # 尝试多种方式点击元素，避免元素被拦截
            try:
                # 优先使用JavaScript点击
                driver.execute_script("arguments[0].click();", employment_type_el)
                logger.info("使用JavaScript点击就业类型选择框")
            except Exception as e:
                logger.warning(f"JavaScript点击失败: {e}")
                try:
                    # 尝试普通点击
                    employment_type_el.click()
                    logger.info("点击就业类型选择框")
                except Exception as e2:
                    logger.warning(f"普通点击失败: {e2}")
                    # 尝试滚动到元素位置再点击
                    driver.execute_script("arguments[0].scrollIntoView(true);", employment_type_el)
                    time.sleep(1)
                    employment_type_el.click()
                    logger.info("滚动后点击就业类型选择框")
        else:
            logger.warning("未找到就业类型选择框")
        
        # 选择薪资发放方式
        pay_code_xpath = "//*[@id='payCode']"
        pay_code_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=pay_code_xpath, wait_time=30)
        if pay_code_el:
            # 尝试多种方式点击元素，避免元素被拦截
            try:
                # 优先使用JavaScript点击
                driver.execute_script("arguments[0].click();", pay_code_el)
                logger.info("使用JavaScript点击薪资发放方式选择框")
            except Exception as e:
                logger.warning(f"JavaScript点击失败: {e}")
                try:
                    # 尝试普通点击
                    pay_code_el.click()
                    logger.info("点击薪资发放方式选择框")
                except Exception as e2:
                    logger.warning(f"普通点击失败: {e2}")
                    # 尝试滚动到元素位置再点击
                    driver.execute_script("arguments[0].scrollIntoView(true);", pay_code_el)
                    time.sleep(1)
                    pay_code_el.click()
                    logger.info("滚动后点击薪资发放方式选择框")
        else:
            logger.warning("未找到薪资发放方式选择框")
        
        # 点击Submit按钮
        submit_button_xpath = "//*[@id='root']/div/div/div[6]/div[1]"
        submit_button_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=submit_button_xpath, wait_time=30)
        if submit_button_el:
            # 尝试多种方式点击元素，避免元素被拦截
            try:
                # 优先使用JavaScript点击
                driver.execute_script("arguments[0].click();", submit_button_el)
                logger.info("使用JavaScript点击Submit按钮")
            except Exception as e:
                logger.warning(f"JavaScript点击失败: {e}")
                try:
                    # 尝试普通点击
                    submit_button_el.click()
                    logger.info("点击Submit按钮")
                except Exception as e2:
                    logger.warning(f"普通点击失败: {e2}")
                    # 尝试滚动到元素位置再点击
                    driver.execute_script("arguments[0].scrollIntoView(true);", submit_button_el)
                    time.sleep(1)
                    submit_button_el.click()
                    logger.info("滚动后点击Submit按钮")
            time.sleep(3)  # 等待提交完成
        else:
            logger.warning("未找到Submit按钮")
        
        logger.info("第二页授信信息填写完成")
    
    @allure.step("登录指定账号")
    def login_to_account(self, driver):
        """登录指定账号"""
        logger.info("开始登录指定账号")
        
        # 点击去 me 页面
        find_tabbar_xpath = f'(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[4]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_tabbar_xpath, wait_time=30)
        time.sleep(2)
        tabbar_el.click()
        time.sleep(2)
        logger.info("已点击Me选项卡")
        
        # 点击去登录页面
        find_click_to_login_xpath = f'(//android.widget.TextView[@text="Click To Login"])'
        logger.info("查找去登录页面的按钮")
        click_to_login_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_click_to_login_xpath, wait_time=30)
        logger.info("点击去登录页面的按钮")
        click_to_login_el.click()
        time.sleep(2)
        logger.info("已进入登录页面")
        
        # 输入手机号
        logger.info("查找手机输入框元素")
        login_account_xpath = f'(// android.widget.EditText)'
        logger.info("查找手机输入框元素")
        login_account_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=login_account_xpath, wait_time=30)
        logger.info("输入手机号")
        # 输入账号
        login_account_el.send_keys("9800911007")
        time.sleep(2)
        
        # 输入OTP验证码
        logger.info("查找OTP的xpath，并点击")
        OTP_xpath = f'(//android.view.View[@resource-id="root"]/android.view.View[2]/android.view.View[2])'
        logger.info("查找 发送验证码的按钮")
        OTP_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=OTP_xpath, wait_time=30)
        logger.info("点击发送验证码按钮")
        OTP_el.click()
        time.sleep(2)
        # 找到OTP的xpath，并点击
        password_xpath = f'(//android.widget.Button[@text="密码输入框"])'
        logger.info("查找密码输入框")
        password_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=password_xpath, wait_time=30)
        time.sleep(3)
        logger.info("点击密码输入框")
        password_el.click()
        keyword_map = {
            '0': 7,
            '1': 8,
            '2': 9,
            '3': 10,
            '4': 11,
            '5': 12,
            '6': 13,
            '7': 14,
            '8': 15,
            '9': 16,
        }
        logger.info("输入验证码: 123456")
        for i in "123456":
            driver.press_keycode(keyword_map[i])
        time.sleep(3)
        logger.info("已成功登录指定账号")
        time.sleep(2)