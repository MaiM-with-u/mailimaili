"""
bilibili视频API组合模块
将视频信息、播放、操作功能组合在一起
"""

from .info import VideoInfoAPI
from .player import VideoPlayerAPI
from .actions import VideoActionsAPI


class VideoAPI(VideoInfoAPI, VideoPlayerAPI, VideoActionsAPI):
    """
    完整的视频API
    组合了视频信息、播放和操作的所有功能
    """
    pass


