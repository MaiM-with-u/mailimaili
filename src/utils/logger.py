"""
日志管理器
基于loguru实现，支持JSON Lines格式文件输出
"""

import os
import sys
from pathlib import Path
from loguru import logger as _logger


class LoggerManager:
    """日志管理器类"""

    def __init__(self):
        self._initialized = False
        self._config = {}

    def configure(
        self,
        level: str = "INFO",
        enable_json: bool = False,
        log_to_file: bool = True,
        log_dir: str = "logs",
        rotation: str = "10 MB",
        retention: str = "7 days",
        encoding: str = "utf-8"
    ) -> None:
        """
        配置日志管理器

        Args:
            level: 日志级别
            enable_json: 是否启用JSON Lines格式文件输出
            log_to_file: 是否输出到文件
            log_dir: 日志目录
            rotation: 日志轮转策略
            retention: 日志保留策略
            encoding: 文件编码
        """
        self._config = {
            "level": level.upper(),
            "enable_json": enable_json,
            "log_to_file": log_to_file,
            "log_dir": log_dir,
            "rotation": rotation,
            "retention": retention,
            "encoding": encoding,
        }

        # 验证级别
        valid_levels = {"TRACE", "DEBUG", "INFO", "SUCCESS", "WARNING", "ERROR", "CRITICAL"}
        if self._config["level"] not in valid_levels:
            self._config["level"] = "INFO"

        self._setup_loguru()
        self._initialized = True

    def configure_from_config(self) -> None:
        """
        从配置文件加载日志配置

        如果配置文件不存在或配置项缺失，将使用默认配置
        """
        try:
            # 延迟导入以避免循环导入
            from .config import get_config_value

            # 从配置文件获取日志配置
            level = get_config_value('logging.level', 'INFO')
            enable_json = get_config_value('logging.enable_json', False)
            log_to_file = get_config_value('logging.log_to_file', True)
            log_dir = get_config_value('logging.log_dir', 'logs')
            rotation = get_config_value('logging.rotation', '10 MB')
            retention = get_config_value('logging.retention', '7 days')
            encoding = get_config_value('logging.encoding', 'utf-8')

            self.configure(
                level=level,
                enable_json=enable_json,
                log_to_file=log_to_file,
                log_dir=log_dir,
                rotation=rotation,
                retention=retention,
                encoding=encoding
            )
        except Exception as e:
            # 如果配置加载失败，使用默认配置
            print(f"从配置文件加载日志配置失败: {e}，使用默认配置", file=sys.stderr)
            self.configure()

    def _setup_loguru(self) -> None:
        """设置loguru日志处理器"""
        # 清除所有现有处理器
        _logger.remove()

        level = self._config["level"]
        enable_json = self._config["enable_json"]
        log_to_file = self._config["log_to_file"]
        log_dir = self._config["log_dir"]
        rotation = self._config["rotation"]
        retention = self._config["retention"]
        encoding = self._config["encoding"]

        # 控制台输出 - 使用彩色格式
        console_format = "<green>{time:HH:mm:ss.SSS}</green> | <level>{level: <1}</level> | <cyan>{extra[module]}</cyan> - <level>{message}</level>"

        _logger.add(
            sys.stderr,
            level=level,
            format=console_format,
            colorize=True,
            enqueue=False,
            backtrace=False,
            diagnose=False,
        )

        if log_to_file:
            # 确保日志目录存在
            Path(log_dir).mkdir(exist_ok=True)

            # 文件输出配置
            base_config = {
                "rotation": rotation,
                "retention": retention,
                "encoding": encoding,
                "enqueue": True,
                "backtrace": True,
                "diagnose": True,
            }

            if enable_json:
                # JSON格式文件输出
                json_format = '{{"timestamp": "{time:YYYY-MM-DD HH:mm:ss.SSS}", "level": "{level}", "level_no": {level.no}, "module": "{extra[module]}", "message": "{message}", "file": "{file}", "line": {line}, "function": "{function}", "process": {process.id}, "thread": {thread.id}}}'

                _logger.add(
                    os.path.join(log_dir, "app.jsonl"),
                    format=json_format,
                    level=level,
                    **base_config
                )
            else:
                # 文本格式文件输出
                text_format = "{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {extra[module]: <15} | {file}:{line} - {message}"

                _logger.add(
                    os.path.join(log_dir, "app.log"),
                    format=text_format,
                    level=level,
                    colorize=False,
                    **base_config
                )

    def get_logger(self, name: str):
        """获取绑定了模块名的logger"""
        if not self._initialized:
            self.configure_from_config()  # 从配置文件加载配置
        return _logger.bind(module=name)

    def get_config(self) -> dict:
        """获取当前配置"""
        return self._config.copy()


# 全局日志管理器实例
_logger_manager = LoggerManager()


def get_logger(name: str):
    """返回带有模块名绑定的loguru logger。"""
    return _logger_manager.get_logger(name)


def setup_logging(
    level: str = "INFO",
    enable_json: bool = False,
    log_to_file: bool = True,
    log_dir: str = "logs",
    rotation: str = "10 MB",
    retention: str = "7 days"
) -> None:
    """
    设置日志配置

    Args:
        level: 日志级别
        enable_json: 是否启用JSON Lines格式文件输出
        log_to_file: 是否输出到文件
        log_dir: 日志目录
        rotation: 日志轮转策略
        retention: 日志保留策略
    """
    try:
        _logger_manager.configure(
            level=level,
            enable_json=enable_json,
            log_to_file=log_to_file,
            log_dir=log_dir,
            rotation=rotation,
            retention=retention,
        )
    except Exception as e:
        print(f"日志配置失败: {e}", file=sys.stderr)


def get_logger_manager() -> LoggerManager:
    """获取全局日志管理器实例"""
    return _logger_manager

