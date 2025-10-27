"""
bilibili API模块包
自动导入所有可用模块以确保注册
"""

# 导入所有模块以触发注册
from . import comment, video, user, live

__all__ = ["comment", "video", "user", "live"]
