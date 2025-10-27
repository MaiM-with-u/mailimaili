"""
bilibili评论API组合模块
将评论列表和评论操作功能组合在一起
"""

from .list import CommentListAPI
from .actions import CommentActionsAPI
from ...base import APIModule, register_module


class CommentAPI(CommentListAPI, CommentActionsAPI):
    """
    完整的评论API
    组合了评论列表获取和评论操作的所有功能
    """
    pass


class CommentModule(APIModule):
    """评论模块"""

    @property
    def name(self) -> str:
        return "comment"

    def get_api_class(self):
        return CommentAPI


# 注册评论模块
register_module(CommentModule())
