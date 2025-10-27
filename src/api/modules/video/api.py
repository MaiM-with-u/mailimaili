"""
bilibili视频API组合模块
将视频信息、播放、操作功能组合在一起
"""

from .info import VideoInfoAPI
from .player import VideoPlayerAPI
from .actions import VideoActionsAPI
from ...base import APIModule, register_module


class VideoAPI(VideoInfoAPI, VideoPlayerAPI, VideoActionsAPI):
    """
    完整的视频API
    组合了视频信息、播放和操作的所有功能
    """
    pass


class VideoModule(APIModule):
    """视频模块"""

    @property
    def name(self) -> str:
        return "video"

    def get_api_class(self):
        return VideoAPI


# 注册视频模块
register_module(VideoModule())
