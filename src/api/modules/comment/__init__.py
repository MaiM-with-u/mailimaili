"""
bilibili评论相关API模块
"""

from .list import CommentListAPI
from .actions import CommentActionsAPI
from .api import CommentAPI  # 导入以触发模块注册

__all__ = ["CommentListAPI", "CommentActionsAPI", "CommentAPI"]
