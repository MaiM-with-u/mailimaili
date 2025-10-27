"""
bilibili用户关系API
包含关注、粉丝等社交关系功能
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI


class UserRelationsAPI(BaseAPI):
    """用户关系API"""

    async def get_followers(
        self,
        mid: Union[str, int],
        ps: int = 50,
        pn: int = 1
    ) -> Dict[str, Any]:
        """
        获取用户粉丝列表

        Args:
            mid: 用户ID
            ps: 每页条数，默认50
            pn: 页码，默认1

        Returns:
            粉丝列表
        """
        params = self._build_params(
            vmid=mid,
            ps=ps,
            pn=pn
        )

        return await self._get("/x/relation/followers", params=params)

    async def get_followings(
        self,
        mid: Union[str, int],
        ps: int = 50,
        pn: int = 1,
        order: str = "desc",
        order_type: str = "attention"
    ) -> Dict[str, Any]:
        """
        获取用户关注列表

        Args:
            mid: 用户ID
            ps: 每页条数，默认50
            pn: 页码，默认1
            order: 排序方式，desc或asc
            order_type: 排序类型，attention或default

        Returns:
            关注列表
        """
        params = self._build_params(
            vmid=mid,
            ps=ps,
            pn=pn,
            order=order,
            order_type=order_type
        )

        return await self._get("/x/relation/followings", params=params)

    async def follow_user(self, mid: Union[str, int], action: bool = True) -> Dict[str, Any]:
        """
        关注/取消关注用户

        Args:
            mid: 用户ID
            action: True为关注，False为取消关注

        Returns:
            操作结果
        """
        data = self._build_params(
            fid=mid,
            act=1 if action else 2
        )

        return await self._post("/x/relation/modify", data=data)
