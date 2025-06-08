import time

import allure
import pytest
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from util import logger, webdriver_util
from util import yaml_util

# from appium.webdriver.extensions.screen_recorder import ScreenRecorder

logger = logger.logger(__name__)


@allure.epic("finshell_pay")
@allure.feature("功能测试")
class TestHome:
    #     @pytest.mark.parametrize('loop_start_app_param', yaml_util.read_yaml('test_case.yaml')['loop_start_app'])
    #     def test_loop_start_app(self, driver, loop_start_app_param: 'dict'):
    #         for i in range(loop_start_app_param.get('loop')):
    #             logger.info(f'第 {i + 1} 次桌面')
    #             driver.background_app(loop_start_app_param.get('desktop_wait_time'))
    #             logger.info(f'第 {i + 1} 次回到应用程序')
    #             time.sleep(loop_start_app_param.get('desktop_wait_time'))
    #
    #     @pytest.mark.parametrize('loop_open_coupon_param', yaml_util.read_yaml('test_case.yaml')['loop_open_coupon'])
    #     def test_loop_open_coupon(self, driver, loop_open_coupon_param: 'dict'):
    #         loop_count = loop_open_coupon_param.get('loop')
    #         if loop_count <= 0:
    #             return
    #         logger.info(f"循环次数: {loop_count}")
    #         coupon_tabbar = WebDriverWait(driver, 30).until(EC.visibility_of_element_located(
    #             (By.XPATH, '(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[2]')))
    #         # 去优惠券页面，点击Coupon_tab
    #         coupon_tabbar.click()
    #         time.sleep(3)
    #         # 定位去优惠券分类页面
    #         category_page = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(
    #             (By.XPATH, '//android.view.View[@resource-id="root"]/android.view.View[3]/android.view.View[4]')))
    #         category_page.click()
    #         time.sleep(3)
    #         # 点击Featured分类
    #         webdriver_util.find_one_element_by_xpath(driver, xpath='//android.widget.TextView[@text="Featured"]',
    #                                                  wait_time=30).click()
    #         time.sleep(3)
    #         logger.info("点击Featured分类")
    #         # 点击explore_travel_element分类
    #         explore_travel_element = webdriver_util.find_one_element_by_xpath(driver,
    #                                                                           xpath='//android.view.View[@resource-id="root"]/android.view.View[2]',
    #                                                                           wait_time=30)
    #         logger.info("explore_travel_element: " + str(explore_travel_element))
    #         explore_travel_element.click()
    #         logger.info("点击explore_travel_element分类 完成")
    #         time.sleep(5)
    #         # 点击优惠券
    #         # //android.view.View[@resource-id="root"]/android.view.View[2]/android.view.View[2]
    #
    #         logger.info("点击第一张优惠券 完成")
    #         time.sleep(5)
    #         driver.back()
    #         webdriver_util.find_one_element_by_xpath(driver,
    #                                                  xpath='//android.view.View[@resource-id="root"]/android.view.View[2]/android.view.View[3]',
    #                                                  wait_time=30).click()
    #         logger.info("点击第二张优惠券 完成")
    #         time.sleep(5)
    #         # 点击返回按钮
    #         driver.back()
    #         # 点击返回按钮
    #         driver.back()
    #         '''
    #         els:'list' =  webdriver_util.find_element_list_by_xpath(driver,xpath='//android.view.View[@resource-id="root"]/android.view.View[2]',wait_time=30)
    #         els = els[1:]
    #         logger.info(f"优惠券数量: {len(els)}")
    #         for el in els:
    #             logger.info("el: " + str(el))
    #             el.click()
    #             time.sleep(5)
    #             driver.back()
    #         '''
    #
    #         '''
    #         category_page = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(
    #             (By.XPATH, '//android.view.View[@resource-id="root"]/android.view.View[3]/android.view.View[4]')))
    #         category_page.click()
    #         #android.view.View[@resource-id="root"]/android.view.View[3]/android.view.View[4]
    #         #       # //android.view.View[@resource-id='root']//android.widget.TextView[contains(@text, 'test')]
    #         category_list: list[WebElement] = WebDriverWait(driver, 20).until(EC.visibility_of_all_elements_located(
    #             (By.XPATH, "//android.view.View[@resource-id='root']/android.widget.TextView")))
    #         current_loop_count = 0
    #         category_list_len = len(category_list)
    #         assert category_list_len > 0, "没有优惠券类别"
    #         category_list_index = 0
    #         while current_loop_count < loop_count:
    #             while category_list_index < category_list_len:
    #                 current_category = category_list[category_list_index]
    #                 category_list_index += 1
    #                 current_category.click()
    #                 logger.info(f"当前选择的分类: {current_category.text}")
    #                 coupon_list: list[WebElement] = WebDriverWait(driver, 20).until(EC.visibility_of_all_elements_located(
    #                     (By.XPATH, "//android.view.View[@resource-id='root']/android.view.View")))
    #                 coupon_list = coupon_list[2:]
    #                 logger.info(f"当前分类下的优惠券数量: {len(coupon_list)}")
    #                 for coupon in coupon_list:
    #                     coupon_image = coupon.find_element(By.CLASS_NAME, "android.widget.Image")
    #                     coupon_text = coupon.find_element(By.CLASS_NAME, "android.widget.TextView")
    #                     logger.info(f"当前选择的优惠券: {coupon_text.text}")
    #                     coupon_image.click()
    #                     time.sleep(3)
    #                     #
    #                     # //android.view.View[@resource-id="root"]/android.view.View[1]
    #                     # coupon_list_page_top_view = WebDriverWait(driver, 20).until(EC.visibility_of_element_located(
    #                     #     (By.XPATH, '//android.view.View[@resource-id="root"]/android.view.View[1]')))
    #                     # coupon_aside_box: WebElement = WebDriverWait(driver, 20).until(EC.visibility_of_element_located(
    #                     #     (By.XPATH, '//android.view.View[@resource-id="root"]/android.view.View[2]')))
    #                     driver.swipe(0, 432, 0, 100, 2000)
    #                     current_loop_count += 1
    #                     if current_loop_count >= loop_count:
    #                         break
    #                 if current_loop_count >= loop_count:
    #                     break
    #             if current_loop_count < loop_count:
    #                 category_list_index = 0
    #         # for category in category_list:
    #         #     logger.info(f"category: {category.text}")
    #         #     time.sleep(2)
    #         #     category.click()
    # '''
    #
    #     def test_scroll(self, driver):
    #         driver.swipe(0, 432, 0, 0, 2000)
    #         pass
    #
    #     @pytest.mark.parametrize('loop_switch_tabbar_param', yaml_util.read_yaml('test_case.yaml')['loop_switch_tabbar'])
    #     def test_loop_switch_tabbar(self, driver, loop_switch_tabbar_param: 'dict'):
    #         tabbar_count = loop_switch_tabbar_param.get('tabbar_count')
    #         loop_count = loop_switch_tabbar_param.get('loop')
    #         current_click_tabbar_index = loop_switch_tabbar_param.get('first_click_tabbar_index')
    #         every_switch_wait_time = loop_switch_tabbar_param.get('every_switch_wait_time')
    #         if current_click_tabbar_index is None:
    #             current_click_tabbar_index = 1
    #         logger.info(f"循环切换tabbar,共有 {tabbar_count} 个 tabbar, 共计循环 {loop_count} 次")
    #         home_wait_time = loop_switch_tabbar_param.get('home_wait_time')
    #         logger.info(f"等待 {home_wait_time} s 后开始点击测试")
    #         time.sleep(home_wait_time)
    #         for current_loop_index in range(loop_count):
    #             # region 如果确保弹窗不出现， 可注释这几行代码
    #             # accept_btn_xpath = '//android.widget.RelativeLayout[@resource-id="com.finshell.fin1:id/rlPagePrivacyBtn"]'
    #             # accept_btn = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=accept_btn_xpath,
    #             #                                                       wait_time=0)
    #             # if accept_btn:
    #             #     logger.info("点击授权")
    #             #     accept_btn.click()
    #             #
    #             # with_draw_xpath = '//android.widget.Button[@text="Withdraw"]'
    #             # with_draw_window = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=with_draw_xpath,
    #             #                                                             wait_time=0)
    #             # if with_draw_window:
    #             #     logger.info("关闭 with_draw")
    #             #     x_xpath = '//android.widget.TextView[@text="×"]'
    #             #     x_btn = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=x_xpath,
    #             #                                                      wait_time=0)
    #             #     x_btn.click()
    #             # endregion
    #
    #             if current_click_tabbar_index > tabbar_count:
    #                 current_click_tabbar_index = 1
    #             find_tabbar_xpath = f'//android.widget.GridView[@resource-id="com.finshell.fin1:id/recyclerViewTab"]/android.view.ViewGroup[{current_click_tabbar_index}]'
    #             tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_tabbar_xpath,
    #                                                                  wait_time=30)
    #             tabbar_el.click()
    #             logger.info(f"第 {current_loop_index + 1} 次点击")
    #             time.sleep(every_switch_wait_time)
    #             current_click_tabbar_index += 1
    #         desktop_wait_time = loop_switch_tabbar_param.get('desktop_wait_time')
    #         logger.info(f"返回桌面 {desktop_wait_time} s")
    #         driver.background_app(desktop_wait_time)
    #
    #     def test_hello(self, driver):
    #         driver.background_app(3)
    #
    #     # 生活缴费测试
    #     @pytest.mark.parametrize('loop_open_living_payment_page_param',
    #                              yaml_util.read_yaml('test_case.yaml')['loop_open_living_payment_page'])
    #     def test_living_payment_page(self, driver, loop_open_living_payment_page_param: 'dict'):
    #         find_tabbar_xpath = f'//android.widget.GridView[@resource-id="com.finshell.fin1:id/recyclerViewTab"]/android.view.ViewGroup[1]'
    #         tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_tabbar_xpath,
    #                                                              wait_time=30)
    #         tabbar_el.click()
    #         max_scrolls = loop_open_living_payment_page_param.get('find_others_view_max_scrolls')
    #         loop_count = loop_open_living_payment_page_param.get('loop')
    #         living_payment_page_wait_time = loop_open_living_payment_page_param.get('living_payment_page_wait_time')
    #         home_page_wait_time = loop_open_living_payment_page_param.get('home_page_wait_time')
    #         # region 定位 others
    #         # 定位 others 时的最大滚动次数
    #         others_text_view_xpath = '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textView" and @text="Others"]'
    #         for _ in range(max_scrolls):
    #             try:
    #                 others_view = driver.find_element(By.XPATH, others_text_view_xpath)
    #                 if others_view is not None and others_view.is_displayed():
    #                     break
    #             except NoSuchElementException:
    #                 pass
    #             previous_source = driver.page_source
    #             # 执行向下滚动
    #             webdriver_util.scroll_down(driver)
    #             time.sleep(1)  # 等待内容加载
    #             current_source = driver.page_source
    #             if current_source == previous_source:
    #                 logger.warning("未找到元素： others_view")
    #                 break  # 页面未变化，无法继续滚动
    #         # endregion
    #         for n in range(loop_count):
    #             others_view = driver.find_element(By.XPATH, others_text_view_xpath)
    #             if others_view is not None and others_view.is_displayed():
    #                 time.sleep(home_page_wait_time)
    #                 others_view.click()
    #                 logger.info(f"第 {n + 1} 次进入生活缴费页面")
    #                 time.sleep(living_payment_page_wait_time)
    #                 driver.back()
    #
    # h5点击测试
    # @pytest.mark.parametrize('loop_click_h5_card_param',
    #                          yaml_util.read_yaml('test_case.yaml')['loop_click_h5_card'])
    # def test_loop_click_h5_card(self, driver, loop_click_h5_card_param: 'dict'):
    #     find_tabbar_xpath = f'//android.widget.GridView[@resource-id="com.finshell.fin1:id/recyclerViewTab"]/android.view.ViewGroup[3]'
    #     tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_tabbar_xpath,
    #                                                          wait_time=30)
    #     tabbar_el.click()
    #     max_scrolls = loop_click_h5_card_param.get('find_referrals_view_max_scrolls')
    #     loop_count = loop_click_h5_card_param.get('loop')
    #     h5_page_wait_time = loop_click_h5_card_param.get('h5_page_wait_time')
    #     home_page_wait_time = loop_click_h5_card_param.get('home_page_wait_time')
    #     # //android.widget.TextView[@text="Referrals"]
    #     # region 定位 Referrals
    #     referrals_text_view_xpath = '//android.widget.TextView[@text="Referrals"]'
    #
    #     for _ in range(max_scrolls):
    #         try:
    #             referrals_view = driver.find_element(By.XPATH, referrals_text_view_xpath)
    #             if referrals_view is not None and referrals_view.is_displayed():
    #                 referrals_view_y = referrals_view.location['y']
    #                 if referrals_view_y > 100:
    #                     # 执行向下滚动
    #                     webdriver_util.scroll_down(driver, start_x=referrals_view.location['x'] / 2,
    #                                                end_x=referrals_view.location['x'] / 2, end_y=referrals_view_y * 0.5,
    #                                                duration=1000)
    #                 referrals_view.click()
    #                 break
    #         except NoSuchElementException:
    #             pass
    #         previous_source = driver.page_source
    #         # 执行向下滚动
    #         webdriver_util.scroll_down(driver)
    #         time.sleep(1)  # 等待内容加载
    #         current_source = driver.page_source
    #         if current_source == previous_source:
    #             logger.warning("未找到元素： referrals_view")
    #             break  # 页面未变化，无法继续滚动
    #     # endregion
    #     h5_card_list_xpath = '//android.view.View[@resource-id="root"]/android.view.View/android.view.View'
    #     h5_card_list = webdriver_util.find_element_list_by_xpath(driver=driver, xpath=h5_card_list_xpath, wait_time=5)
    #     logger.info(f"查找到的 h5_card 数量 : {len(h5_card_list)}")
    #     if len(h5_card_list) > 0:
    #         n = 1
    #         while n <= loop_count:
    #             if n > loop_count:
    #                 break
    #             current_h5_card_index = 1
    #             while current_h5_card_index <= len(h5_card_list):
    #                 # current_h5_card_xpath = f'//android.view.View[@resource-id="root"]/android.view.View/android.view.View[{current_h5_card_index}]/android.widget.TextView[@text="Apply"]'
    #
    #                 # (// android.widget.TextView[@ text="Apply"])[1]
    #                 current_h5_card_xpath = f'(//android.widget.TextView[@text="Apply"])[{current_h5_card_index}]'
    #                 h5_card_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=current_h5_card_xpath,
    #                                                                       wait_time=5)
    #                 time.sleep(home_page_wait_time)
    #                 previous_source = driver.page_source
    #                 h5_card_el.click()
    #                 logger.info(f"第 {n} 次进入h5页面")
    #                 time.sleep(h5_page_wait_time)
    #                 while True:
    #                     current_source = driver.page_source
    #                     if previous_source == current_source:
    #                         break
    #                     driver.back()
    #                 current_h5_card_index += 1
    #                 n += 1
    #                 if n > loop_count:
    #                     break

    @allure.story("页面滚动")
    @allure.title("测试页面滚动")
    @allure.description("""
    1. 测试页面从顶部滚动到底模
    2. 测试的页面包含 首页，优惠券页面，贷超三个页面
    """)
    @allure.tag("home", "coupon", "loan")
    def test_to_page_bottom(self, driver):
        self.to_home_bottom(driver)
        self.to_coupon_bottom(driver)
        self.to_loan_bottom(driver)

    @allure.step("测试首页的页面滚动")
    def to_home_bottom(self, driver):
        logger.info("start 点击去 home 页面顶部")
        find_el_xpath = '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textView" and @text="Home"]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_el_xpath, wait_time=30)
        tabbar_el.click()
        self.scroll_page_to_bottom(driver)
        logger.info("end 滑动到 home 页面底部")

    @allure.step("测试优惠券的页面滚动")
    def to_coupon_bottom(self, driver):
        logger.info("start 点击去 coupon 页面顶部")
        find_el_xpath = '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textView" and @text="Coupons"]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_el_xpath, wait_time=30)
        tabbar_el.click()
        self.scroll_page_to_bottom(driver)
        logger.info("end 滑动到 coupon 页面底部")

    @allure.step("测试贷超的页面滚动")
    def to_loan_bottom(self, driver):
        logger.info("start 点击去 loan 页面顶部")
        find_el_xpath = '//android.widget.TextView[@resource-id="com.finshell.fin1:id/textView" and @text="Loans"]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_el_xpath, wait_time=30)
        tabbar_el.click()
        self.scroll_page_to_bottom(driver)
        logger.info("end 滑动到 loan 页面底部")

    def scroll_page_to_bottom(self, driver):
        while True:
            previous_source = driver.page_source
            # 执行向下滚动
            webdriver_util.scroll_down(driver)
            time.sleep(1)  # 等待内容加载
            current_source = driver.page_source
            if current_source == previous_source:
                logger.info("已到达页面底部")
                break

    @allure.story("登录功能")
    @allure.title("测试登录功能")
    @allure.description("""
        1. 点击me 去到 me 的页面
        2. 点击 click to login
        3. 输入 10 位数的手机号
        4. 点击 get opt 并 输入验证码
        """)
    def test_login_otp(self, driver):
        self.to_me_page(driver)
        self.to_login_page(driver)
        self.input_phone_number(driver, phone_number="9806240801")
        self.input_verification_code(driver, code="123456")

    @allure.step("点击去 me 页面")
    def to_me_page(self, driver):
        logger.info("去 me 的页面")
        find_tabbar_xpath = f'(//android.widget.ImageView[@resource-id="com.finshell.fin1:id/imageView"])[4]'
        tabbar_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_tabbar_xpath, wait_time=30)
        time.sleep(2)
        tabbar_el.click()
        time.sleep(2)

    @allure.step("点击去登录页面")
    def to_login_page(self, driver):
        logger.info("去登录页面")
        find_click_to_login_xpath = f'(//android.widget.TextView[@text="Click To Login"])'
        logger.info("查找去登录页面的按钮")
        click_to_login_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=find_click_to_login_xpath,
                                                                     wait_time=30)
        logger.info("点击去登录页面的按钮")
        click_to_login_el.click()
        time.sleep(2)

    @allure.step("输入手机号")
    def input_phone_number(self, driver, phone_number):
        logger.info("查找手机输入框元素")
        # 找到点击登录的xpath，并点击
        login_account_xpath = f'(// android.widget.EditText)'
        logger.info("查找手机输入框元素")
        login_account_el = webdriver_util.find_one_element_by_xpath(driver=driver, xpath=login_account_xpath,
                                                                    wait_time=30)
        logger.info(f"输入手机号: {phone_number}")
        # 输入账号
        login_account_el.send_keys(phone_number)
        time.sleep(2)

    @allure.step("输入验证码")
    def input_verification_code(self, driver, code):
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
        logger.info(f"输入验证码: {code}")
        for i in code:
            driver.press_keycode(keyword_map[i])
