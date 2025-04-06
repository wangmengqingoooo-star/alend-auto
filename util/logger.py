import logging

import colorlog


def logger(name):
    logging.basicConfig(level=logging.DEBUG)
    # 创建日志记录器
    logger = logging.getLogger(name)

    logger.setLevel(logging.DEBUG)

    # 创建StreamHandler
    handler = colorlog.StreamHandler()

    # 定义日志格式
    formatter = colorlog.ColoredFormatter(
        '%(log_color)s%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger
