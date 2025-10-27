"""
bilibili直播API组合模块
将直播间信息、互动、发现功能组合在一起
"""

from .info import LiveInfoAPI
from .interaction import LiveInteractionAPI
from .discovery import LiveDiscoveryAPI


class LiveAPI(LiveInfoAPI, LiveInteractionAPI, LiveDiscoveryAPI):
    """
    完整的直播API
    组合了直播间信息、互动和发现的所有功能
    """
    pass


