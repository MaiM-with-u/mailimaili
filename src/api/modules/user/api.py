"""
bilibili用户API组合模块
将用户信息、内容、关系、收藏功能组合在一起
"""

from .info import UserInfoAPI
from .content import UserContentAPI
from .relations import UserRelationsAPI
from .favorites import UserFavoritesAPI


class UserAPI(UserInfoAPI, UserContentAPI, UserRelationsAPI, UserFavoritesAPI):
    """
    完整的用户API
    组合了用户信息、内容、关系和收藏的所有功能
    """
    pass


