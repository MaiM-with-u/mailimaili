"""
bilibili评论API模块
提供评论相关的API功能
"""

from .list import CommentListAPI
from .action import CommentActionAPI


class CommentAPI(CommentListAPI, CommentActionAPI):
    """
    评论API
    提供获取评论列表、回复、对话树以及评论操作等功能
    """
    pass
