"""
bilibili用户API组合模块
将用户信息、内容、关系、收藏功能组合在一起
"""

from .info import UserInfoAPI
from .content import UserContentAPI
from .relations import UserRelationsAPI
from .favorites import UserFavoritesAPI
from ...base import APIModule, register_module


class UserAPI(UserInfoAPI, UserContentAPI, UserRelationsAPI, UserFavoritesAPI):
    """
    完整的用户API
    组合了用户信息、内容、关系和收藏的所有功能
    """
    pass


class UserModule(APIModule):
    """用户模块"""

    @property
    def name(self) -> str:
        return "user"

    def get_api_class(self):
        return UserAPI


# 注册用户模块
register_module(UserModule())
