"""
bilibili用户收藏API
包含收藏夹管理等功能
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI


class UserFavoritesAPI(BaseAPI):
    """用户收藏API"""

    async def get_user_favorites(
        self,
        mid: Union[str, int],
        ps: int = 30,
        pn: int = 1
    ) -> Dict[str, Any]:
        """
        获取用户收藏夹列表

        Args:
            mid: 用户ID
            ps: 每页条数，默认30
            pn: 页码，默认1

        Returns:
            收藏夹列表
        """
        params = self._build_params(
            up_mid=mid,
            ps=ps,
            pn=pn
        )

        return await self._get("/x/v3/fav/folder/created/list-all", params=params)

    async def get_favorite_detail(
        self,
        fid: Union[str, int],
        ps: int = 20,
        pn: int = 1,
        keyword: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        获取收藏夹详情

        Args:
            fid: 收藏夹ID
            ps: 每页条数，默认20
            pn: 页码，默认1
            keyword: 关键词，可选

        Returns:
            收藏夹内容
        """
        params = self._build_params(
            media_id=fid,
            ps=ps,
            pn=pn,
            keyword=keyword
        )

        return await self._get("/x/v3/fav/resource/list", params=params)
