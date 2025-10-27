"""
bilibili评论API组合模块
将评论列表和评论操作功能组合在一起
"""

from .list import CommentListAPI
from .actions import CommentActionsAPI


class CommentAPI(CommentListAPI, CommentActionsAPI):
    """
    完整的评论API
    组合了评论列表获取和评论操作的所有功能
    """
    pass


