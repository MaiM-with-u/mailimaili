"""
配置管理器
用于读取和管理配置文件，支持自动生成默认配置
"""

import sys
from pathlib import Path
from typing import Any, Dict, Optional

import tomlkit



class ConfigManager:
    """配置管理器类"""

    def __init__(self, config_path: str = "config.toml", template_path: str = "config-template.toml"):
        """
        初始化配置管理器

        Args:
            config_path: 配置文件路径
            template_path: 模板文件路径
        """
        self.config_path = Path(config_path)
        self.template_path = Path(template_path)
        self._config: Optional[Dict[str, Any]] = None
        self._loaded = False
        self._logger = None

    @property
    def logger(self):
        """延迟获取logger，避免循环导入"""
        if self._logger is None:
            # 延迟导入以避免循环导入
            from .logger import get_logger
            self._logger = get_logger("config")
        return self._logger

    def load_config(self) -> Dict[str, Any]:
        """
        加载配置文件

        如果配置文件不存在，将从模板复制一份并提示用户配置

        Returns:
            配置字典

        Raises:
            SystemExit: 当需要用户配置时退出程序
        """
        if self._loaded and self._config is not None:
            return self._config.copy()

        try:
            # 尝试读取配置文件
            with open(self.config_path, 'r', encoding='utf-8') as f:
                self._config = tomlkit.parse(f.read())
                self._loaded = True

        except FileNotFoundError:
            # 配置文件不存在，从模板复制
            self._create_config_from_template()

        except Exception as e:
            self.logger.error(f"读取配置文件失败: {e}")
            self.logger.error("请检查配置文件格式是否正确")
            sys.exit(1)

        # 验证配置
        self._validate_config()

        return self._config.copy()

    def _create_config_from_template(self) -> None:
        """从模板文件创建配置文件"""
        try:
            # 检查模板文件是否存在
            if not self.template_path.exists():
                self.logger.error(f"模板文件 {self.template_path} 不存在")
                self.logger.error("请确保项目完整性")
                sys.exit(1)

            # 复制模板文件
            import shutil
            shutil.copy2(self.template_path, self.config_path)
            self.logger.info(f"已创建配置文件: {self.config_path}")
            self.logger.error("请编辑配置文件并填写必要的配置信息：")
            self.logger.error(f"  - {self.config_path}")
            self.logger.error("配置完成后，请重新启动程序")
            sys.exit(1)

        except Exception as e:
            self.logger.error(f"创建配置文件失败: {e}")
            sys.exit(1)

    def _validate_config(self) -> None:
        """验证配置文件"""
        if self._config is None:
            return

        errors = []

        # 验证API配置
        api_config = self._config.get('api', {})
        if not api_config.get('sessdata') or str(api_config.get('sessdata', '')).strip() == 'your_sessdata_here':
            errors.append("请配置 api.sessdata（从浏览器Cookie中获取）")

        if not api_config.get('uid') or api_config.get('uid') == 123456:
            errors.append("请配置 api.uid（你的bilibili用户ID）")

        # 验证日志配置
        logging_config = self._config.get('logging', {})
        if not logging_config.get('level'):
            errors.append("请配置 logging.level")

        if errors:
            self.logger.error("配置文件验证失败")
            for error in errors:
                self.logger.error(f"  - {error}")
            self.logger.error(f"请编辑配置文件: {self.config_path}")
            self.logger.error("配置完成后，请重新启动程序")
            sys.exit(1)

    def get_config(self) -> Dict[str, Any]:
        """获取配置字典"""
        if not self._loaded:
            return self.load_config()
        return self._config.copy()

    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置项

        Args:
            key: 配置键，支持点分隔的嵌套键，如 'api.sessdata'
            default: 默认值

        Returns:
            配置值
        """
        if not self._loaded:
            self.load_config()

        keys = key.split('.')
        value = self._config

        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default

    def save_config(self, config: Dict[str, Any]) -> None:
        """
        保存配置到文件

        Args:
            config: 要保存的配置字典
        """
        try:
            # 使用tomlkit保持格式
            doc = tomlkit.document()
            for section, values in config.items():
                table = tomlkit.table()
                if isinstance(values, dict):
                    for k, v in values.items():
                        table[k] = v
                doc[section] = table

            with open(self.config_path, 'w', encoding='utf-8') as f:
                f.write(doc.as_string())

            self._config = config
            self._loaded = True

        except Exception as e:
            self.logger.error(f"保存配置文件失败: {e}")
            raise


# 全局配置管理器实例
_config_manager = ConfigManager()


def load_config() -> Dict[str, Any]:
    """加载配置文件"""
    return _config_manager.load_config()


def get_config() -> Dict[str, Any]:
    """获取配置字典"""
    return _config_manager.get_config()


def get_config_value(key: str, default: Any = None) -> Any:
    """
    获取配置值

    Args:
        key: 配置键
        default: 默认值

    Returns:
        配置值
    """
    return _config_manager.get(key, default)


def save_config(config: Dict[str, Any]) -> None:
    """
    保存配置

    Args:
        config: 配置字典
    """
    _config_manager.save_config(config)
