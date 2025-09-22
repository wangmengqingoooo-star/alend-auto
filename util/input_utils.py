from appium.webdriver.webdriver import WebDriver
import time

class KeyInputHelper:
    """
    Appium键盘操作工具类
    功能：封装数字键码输入、异常处理和延迟控制
    """

    # Android数字键码映射表（标准KeyEvent值）
    NUMBER_KEYCODES = {
        '0': 7, '1': 8, '2': 9, '3': 10,
        '4': 11, '5': 12, '6': 13, '7': 14,
        '8': 15, '9': 16
    }
    
    # Enter键键码
    ENTER_KEYCODE = 66

    @classmethod
    def input_numbers(cls,
                      driver: WebDriver,
                      numbers: str,
                      interval: float = 0.1,
                      final_delay: float = 2.0) -> bool:
        """
        模拟键盘输入数字序列
        :param driver: Appium WebDriver实例
        :param numbers: 要输入的数字字符串(0-9)
        :param interval: 按键间隔时间(秒)
        :param final_delay: 输入完成后的等待时间(秒)
        :return: 是否成功执行
        """
        try:
            if not isinstance(numbers, str):
                raise TypeError("输入必须为字符串类型")

            for num in numbers:
                if num not in cls.NUMBER_KEYCODES:
                    raise ValueError(f"非法数字字符: {num}")

                driver.press_keycode(cls.NUMBER_KEYCODES[num])
                time.sleep(interval)

            time.sleep(final_delay)
            return True

        except Exception as e:
            print(f"[输入错误] {str(e)}")
            return False

    @classmethod
    def press_enter(cls, driver: WebDriver, delay: float = 1.0) -> bool:
        """
        模拟按下Enter键
        :param driver: Appium WebDriver实例
        :param delay: 按键后的等待时间(秒)
        :return: 是否成功执行
        """
        try:
            driver.press_keycode(cls.ENTER_KEYCODE)
            time.sleep(delay)
            return True
        except Exception as e:
            print(f"[Enter键错误] {str(e)}")
            return False
