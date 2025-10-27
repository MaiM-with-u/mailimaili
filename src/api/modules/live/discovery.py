"""
bilibili直播发现API
包含直播推荐、直播分区等发现功能
"""

from typing import Dict, List, Optional, Any, Union
from ...base import BaseAPI


class LiveDiscoveryAPI(BaseAPI):
    """直播发现API"""

    async def get_live_recommend(self, page: int = 1, page_size: int = 30) -> Dict[str, Any]:
        """
        获取直播推荐

        Args:
            page: 页码
            page_size: 每页条数

        Returns:
            直播推荐列表
        """
        params = self._build_params(
            page=page,
            page_size=page_size
        )

        return await self._get("/xlive/web-interface/v1/second/getList", params=params)

    async def get_live_areas(self) -> List[Dict[str, Any]]:
        """
        获取直播分区

        Returns:
            直播分区列表
        """
        result = await self._get("/room/v1/Area/getList")
        return result.get("data", []) if isinstance(result, dict) else []

    async def get_area_rooms(
        self,
        area_id: int,
        parent_area_id: int,
        page: int = 1,
        page_size: int = 30
    ) -> Dict[str, Any]:
        """
        获取分区直播间

        Args:
            area_id: 分区ID
            parent_area_id: 父分区ID
            page: 页码
            page_size: 每页条数

        Returns:
            分区直播间列表
        """
        params = self._build_params(
            area_id=area_id,
            parent_area_id=parent_area_id,
            page=page,
            page_size=page_size
        )

        return await self._get("/xlive/web-interface/v1/second/getList", params=params)
