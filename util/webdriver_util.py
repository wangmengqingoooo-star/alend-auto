from util import logger
from appium.webdriver.webdriver import WebDriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logger.logger(__name__)


def find_one_element_by_xpath(driver: WebDriver = None, el: WebElement = None, xpath: str = None, wait_time: int = 10) -> WebElement | None:
    """
        在指定的上下文中，通过给定的 XPath 表达式查找单个元素，
        如果元素在等待时间内可见则返回该元素，否则返回 None。

        参数:
            driver (WebDriver): WebDriver 实例，用于定位元素。如果未提供 el，则必须提供 driver。
            el (WebElement): 父元素，作为查找的上下文；如果提供，则在该元素的范围内查找子元素。
            xpath (str): XPath 表达式，用于定位目标元素。
            wait_time (int): 最大等待时间（单位：秒）。若 wait_time 为 0 或 None，则不等待直接查找。

        返回:
            WebElement | None: 找到的目标元素；如果未找到，则返回 None。

        逻辑说明:
            1. 首先判断 xpath 参数是否为空，如果为空则记录警告并返回 None。
            2. 如果未提供父元素（即 el 为 None）：
                - 当 wait_time 为 0 或 None 时，直接调用 driver.find_element 定位目标元素；
                - 否则，使用 WebDriverWait 等待目标元素可见，超时则抛出 TimeoutException。
            3. 如果提供了父元素，则直接在该父元素内使用相对 XPath 查找子元素。
            4. 捕获 NoSuchElementException 和 TimeoutException 异常，记录日志后返回 None。
        """
    if not xpath:
        logger.warning("xpath 参数为空")
        return None

    try:
        if el is None:
            # 如果未提供父元素，则在整个页面中查找目标元素
            if not wait_time or wait_time == 0:
                # 当不需要等待时，直接查找元素
                return driver.find_element(By.XPATH, xpath)
            # 否则，等待指定时间内目标元素变为可见
            return WebDriverWait(driver, wait_time).until(
                EC.visibility_of_element_located((By.XPATH, xpath))
            )
        else:
            # 如果提供了父元素，则在该元素内查找目标子元素
            # 注意：建议使用相对 XPath（一般以 .// 开头）
            return el.find_element(By.XPATH, xpath)
    except (NoSuchElementException, TimeoutException) as e:
        logger.warning(f"未查询到元素: {xpath}")
        return None


def find_element_list_by_xpath(driver: WebDriver = None, el: WebElement = None, xpath: str = None, wait_time: int = 10) -> list[WebElement]:
    """
    在指定的上下文中，通过给定的 XPath 表达式查找多个元素，
    如果在等待时间内找到元素列表则返回，否则返回空列表。

    参数:
        driver (WebDriver): WebDriver 实例，用于定位元素。如果未提供 el，则必须提供 driver。
        el (WebElement): 父元素，作为查找的上下文；如果提供，则在该元素的范围内查找子元素。
        xpath (str): XPath 表达式，用于定位目标元素。
        wait_time (int): 最大等待时间（单位：秒）。若 wait_time 为 0 或 None，则不等待直接查找。

    返回:
        list[WebElement]: 找到的目标元素列表；如果未找到，则返回空列表。

    逻辑说明:
        1. 首先判断 xpath 参数是否为空，如果为空则记录警告并返回空列表。
        2. 如果未提供父元素（即 el 为 None）：
            - 当 wait_time 为 0 或 None 时，直接调用 driver.find_elements 定位目标元素列表；
            - 否则，使用 WebDriverWait 等待目标元素列表至少有一个元素存在，超时则抛出 TimeoutException。
        3. 如果提供了父元素，则直接在该父元素内使用相对 XPath 查找子元素列表。
        4. 捕获 NoSuchElementException 和 TimeoutException 异常，记录日志后返回空列表。
    """
    if not xpath:
        logger.warning("xpath 参数为空")
        return []

    try:
        if el is None:
            # 如果未提供父元素，则在整个页面中查找目标元素列表
            if not wait_time:
                # 当不需要等待时，直接查找元素列表
                return driver.find_elements(By.XPATH, xpath)
            # 否则，等待指定时间内目标元素列表至少有一个元素存在
            WebDriverWait(driver, wait_time).until(
                EC.presence_of_all_elements_located((By.XPATH, xpath))
            )
            return driver.find_elements(By.XPATH, xpath)
        else:
            # 如果提供了父元素，则在该元素内查找目标子元素列表
            # 注意：建议使用相对 XPath（一般以 .// 开头）
            return el.find_elements(By.XPATH, xpath)
    except (NoSuchElementException, TimeoutException) as e:
        logger.warning(f"未查询到元素列表: {xpath}")
        return []


def scroll_down(driver, start_x=None, start_y=None, end_x=None, end_y=None, duration=1000):
    """执行向下滚动操作（默认从屏幕底部80%滑动到顶部20%位置）

    :param driver: Appium WebDriver 实例
    :param start_x: 滑动的起始横坐标（默认屏幕横向中点）
    :param start_y: 滑动的起始纵坐标（默认屏幕底部80%位置）
    :param end_x: 滑动的结束横坐标（默认屏幕横向中点）
    :param end_y: 滑动的结束纵坐标（默认屏幕顶部20%位置）
    :param duration: 滑动持续时间（毫秒，默认1000ms）
    """
    # 一次性获取屏幕尺寸，避免重复调用
    window_size = driver.get_window_size()
    screen_width = window_size['width']
    screen_height = window_size['height']

    # 使用更清晰的条件表达式设置默认值
    start_x = screen_width * 0.5 if start_x is None else start_x
    start_y = screen_height * 0.7 if start_y is None else start_y  # 起始点：屏幕底部80%
    end_x = screen_width * 0.5 if end_x is None else end_x
    end_y = screen_height * 0.3 if end_y is None else end_y  # 终点：屏幕顶部20%

    logger.info(
        f"执行向下滚动操作，"
        f"起始点：({start_x:.1f}, {start_y:.1f}) -> "
        f"终点：({end_x:.1f}, {end_y:.1f})，"
        f"耗时：{duration}ms"
    )

    driver.swipe(start_x, start_y, end_x, end_y, duration)
