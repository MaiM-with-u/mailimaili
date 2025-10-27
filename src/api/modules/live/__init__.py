"""
bilibili直播相关API模块
"""

from .info import LiveInfoAPI
from .interaction import LiveInteractionAPI
from .discovery import LiveDiscoveryAPI
from .api import LiveAPI  # 导入以触发模块注册

__all__ = ["LiveInfoAPI", "LiveInteractionAPI", "LiveDiscoveryAPI", "LiveAPI"]
