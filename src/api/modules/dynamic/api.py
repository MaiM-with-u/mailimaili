"""
bilibili动态API模块
提供动态相关的API功能
"""

from .all import DynamicAllAPI
from .publish import DynamicPublishAPI


class DynamicAPI(DynamicAllAPI, DynamicPublishAPI):
    """
    动态API
    提供获取动态列表、检测新动态和发布动态的功能
    """
    pass


