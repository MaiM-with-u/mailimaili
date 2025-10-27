"""
bilibili视频相关API模块
"""

from .info import VideoInfoAPI
from .player import VideoPlayerAPI
from .actions import VideoActionsAPI
from .api import VideoAPI  # 导入以触发模块注册

__all__ = ["VideoInfoAPI", "VideoPlayerAPI", "VideoActionsAPI", "VideoAPI"]
