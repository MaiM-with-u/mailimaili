"""
bilibili直播间信息API
包含直播间基本信息、播放信息等功能
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI


class LiveInfoAPI(BaseAPI):
    """直播间信息API"""

    async def get_room_info(self, room_id: Union[str, int]) -> Dict[str, Any]:
        """
        获取直播间信息

        Args:
            room_id: 直播间ID

        Returns:
            直播间信息
        """
        params = self._build_params(
            room_id=room_id
        )

        return await self._get("/xlive/web-room/v1/index/getInfoByRoom", params=params)

    async def get_room_detail(self, room_id: Union[str, int]) -> Dict[str, Any]:
        """
        获取直播间详细信息

        Args:
            room_id: 直播间ID

        Returns:
            直播间详细信息
        """
        params = self._build_params(
            room_id=room_id
        )

        return await self._get("/room/v1/Room/get_info", params=params)

    async def get_room_play_info(
        self,
        room_id: Union[str, int],
        qn: int = 10000,
        platform: str = "web",
        protocol: str = "0,1",
        format: str = "0,2",
        codec: str = "0,1"
    ) -> Dict[str, Any]:
        """
        获取直播间播放信息

        Args:
            room_id: 直播间ID
            qn: 清晰度
            platform: 平台
            protocol: 协议
            format: 格式
            codec: 编码

        Returns:
            播放信息
        """
        params = self._build_params(
            room_id=room_id,
            qn=qn,
            platform=platform,
            protocol=protocol,
            format=format,
            codec=codec
        )

        return await self._get("/xlive/web-room/v2/index/getRoomPlayInfo", params=params)

    async def get_live_status(self, room_id: Union[str, int]) -> Dict[str, Any]:
        """
        获取直播状态

        Args:
            room_id: 直播间ID

        Returns:
            直播状态
        """
        params = self._build_params(
            room_id=room_id
        )

        return await self._get("/room/v1/Room/room_init", params=params)
