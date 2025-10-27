"""
bilibili评论API模块
提供评论相关的API功能
"""

from .list import CommentListAPI


class CommentAPI(CommentListAPI):
    """
    评论API
    提供获取评论列表、回复、对话树等功能
    """
    pass
