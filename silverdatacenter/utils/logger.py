"""
SilverDataCenter - 日志工具
使用 loguru 进行日志管理
"""

import sys
from pathlib import Path
from typing import Optional

from loguru import logger

from silverdatacenter.config.settings import settings


def setup_logger(
    log_level: str = "INFO",
    log_dir: Optional[Path] = None,
    log_file: Optional[str] = None,
) -> None:
    """
    设置日志配置

    Args:
        log_level: 日志级别
        log_dir: 日志目录
        log_file: 日志文件名
    """
    # 移除默认处理器
    logger.remove()

    # 控制台输出
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=log_level,
        colorize=True,
    )

    # 文件输出
    if log_dir is None:
        log_dir = settings.LOGS_DIR
    log_dir.mkdir(parents=True, exist_ok=True)

    if log_file is None:
        log_file = "silverdata_{time:YYYY-MM-DD}.log"

    logger.add(
        log_dir / log_file,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level=log_level,
        rotation="00:00",  # 每天轮转
        retention="30 days",  # 保留30天
        compression="zip",  # 压缩旧日志
        encoding="utf-8",
    )

    # 错误日志单独文件
    logger.add(
        log_dir / "errors_{time:YYYY-MM-DD}.log",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="ERROR",
        rotation="00:00",
        retention="90 days",
        compression="zip",
        encoding="utf-8",
    )


def get_logger(name: Optional[str] = None):
    """
    获取 logger 实例

    Args:
        name: logger 名称，默认使用调用模块名

    Returns:
        logger 实例
    """
    if name is None:
        import inspect

        frame = inspect.currentframe().f_back
        name = frame.f_globals.get("__name__")
    return logger.bind(name=name)


# 初始化日志
setup_logger(log_level=settings.LOG_LEVEL)
