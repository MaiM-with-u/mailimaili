"""
bilibili视频播放API
包含视频播放地址、弹幕、字幕等功能
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI


class VideoPlayerAPI(BaseAPI):
    """视频播放API"""

    async def get_video_playurl(
        self,
        avid: Union[str, int],
        cid: Union[str, int],
        qn: int = 64,
        fnval: int = 16,
        fnver: int = 0,
        fourk: int = 0
    ) -> Dict[str, Any]:
        """
        获取视频播放地址

        Args:
            avid: AV号
            cid: 视频CID
            qn: 视频质量
                16: 360P
                32: 480P
                64: 720P
                80: 1080P
                112: 1080P+
                116: 1080P60
                120: 4K
            fnval: 视频格式
            fnver: 视频格式版本
            fourk: 是否启用4K

        Returns:
            播放地址信息
        """
        params = self._build_params(
            avid=avid,
            cid=cid,
            qn=qn,
            fnval=fnval,
            fnver=fnver,
            fourk=fourk
        )

        return await self._get("/x/player/playurl", params=params)

    async def get_video_danmaku(self, oid: Union[str, int], segment_index: int = 1) -> str:
        """
        获取视频弹幕

        Args:
            oid: 视频CID
            segment_index: 弹幕分段索引

        Returns:
            弹幕XML数据
        """
        params = self._build_params(
            segment_index=segment_index
        )

        # 弹幕接口返回的是XML，需要特殊处理
        async with self.client.session.get(
            f"{self.base_url}/x/v2/dm/web/seg.so",
            params=params
        ) as response:
            response.raise_for_status()
            return await response.text()

    async def get_video_subtitle(self, aid: Union[str, int], cid: Union[str, int]) -> Dict[str, Any]:
        """
        获取视频字幕

        Args:
            aid: AV号
            cid: 视频CID

        Returns:
            字幕信息
        """
        params = self._build_params(
            aid=aid,
            cid=cid
        )

        return await self._get("/x/player/v2", params=params)

    async def get_video_online(self, aid: Union[str, int], cid: Union[str, int]) -> Dict[str, Any]:
        """
        获取视频在线人数

        Args:
            aid: AV号
            cid: 视频CID

        Returns:
            在线人数信息
        """
        params = self._build_params(
            aid=aid,
            cid=cid
        )

        return await self._get("/x/player/online/total", params=params)
