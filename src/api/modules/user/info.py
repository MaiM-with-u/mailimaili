"""
bilibili用户信息API
包含用户基本信息、统计信息等功能
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI
from ....utils.logger import get_logger

logger = get_logger("UserInfo")


class UserInfoAPI(BaseAPI):
    """用户信息API"""

    async def get_user_info(self, mid: Union[str, int]) -> Dict[str, Any]:
        """
        获取用户信息

        Args:
            mid: 用户ID

        Returns:
            用户信息
        """
        logger.info(f"获取用户信息: mid={mid}")

        params = self._build_params(
            mid=mid
        )

        try:
            result = await self._get("/x/space/acc/info", params=params)
            user_name = result.get("name", "未知") if isinstance(result, dict) else "未知"
            logger.info(f"获取用户信息成功: mid={mid}, name={user_name}")
            return result
        except Exception as e:
            logger.error(f"获取用户信息失败: mid={mid} - {e}")
            raise

    async def get_user_stat(self, mid: Union[str, int]) -> Dict[str, Any]:
        """
        获取用户统计信息

        Args:
            mid: 用户ID

        Returns:
            用户统计信息（关注数、粉丝数等）
        """
        params = self._build_params(
            mid=mid
        )

        return await self._get("/x/relation/stat", params=params)

    async def get_user_level(self) -> Dict[str, Any]:
        """
        获取用户等级信息

        Returns:
            等级信息
        """
        return await self._get("/x/web-interface/nav")

    async def get_user_coins(self) -> Dict[str, Any]:
        """
        获取用户硬币数

        Returns:
            硬币信息
        """
        return await self._get("/x/web-interface/nav")

    async def get_user_wallet(self) -> Dict[str, Any]:
        """
        获取用户B币钱包信息

        Returns:
            钱包信息
        """
        return await self._get("/x/web-interface/wallet")
