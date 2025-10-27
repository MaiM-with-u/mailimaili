"""
bilibili用户相关API模块
"""

from .info import UserInfoAPI
from .content import UserContentAPI
from .relations import UserRelationsAPI
from .favorites import UserFavoritesAPI
from .api import UserAPI  # 导入以触发模块注册

__all__ = ["UserInfoAPI", "UserContentAPI", "UserRelationsAPI", "UserFavoritesAPI", "UserAPI"]
