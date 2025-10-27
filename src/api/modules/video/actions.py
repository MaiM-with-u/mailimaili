"""
bilibili视频操作API
包含点赞、投币、收藏、分享等操作功能
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI


class VideoActionsAPI(BaseAPI):
    """视频操作API"""

    async def like_video(self, aid: Union[str, int], like: bool = True) -> Dict[str, Any]:
        """
        点赞/取消点赞视频

        Args:
            aid: AV号
            like: True为点赞，False为取消点赞

        Returns:
            操作结果
        """
        data = self._build_params(
            aid=aid,
            like=1 if like else 2
        )

        return await self._post("/x/web-interface/archive/like", data=data)

    async def coin_video(self, aid: Union[str, int], multiply: int = 1, select_like: int = 0) -> Dict[str, Any]:
        """
        投币视频

        Args:
            aid: AV号
            multiply: 投币数量，1或2
            select_like: 是否同时点赞，1为同时点赞

        Returns:
            操作结果
        """
        data = self._build_params(
            aid=aid,
            multiply=multiply,
            select_like=select_like
        )

        return await self._post("/x/web-interface/coin/add", data=data)

    async def favorite_video(
        self,
        aid: Union[str, int],
        fid: Union[str, int],
        action: bool = True
    ) -> Dict[str, Any]:
        """
        收藏/取消收藏视频

        Args:
            aid: AV号
            fid: 收藏夹ID
            action: True为收藏，False为取消收藏

        Returns:
            操作结果
        """
        data = self._build_params(
            aid=aid,
            fid=fid,
            action="add" if action else "del"
        )

        return await self._post("/x/v3/fav/resource/deal", data=data)

    async def share_video(self, aid: Union[str, int]) -> Dict[str, Any]:
        """
        分享视频

        Args:
            aid: AV号

        Returns:
            操作结果
        """
        data = self._build_params(
            aid=aid
        )

        return await self._post("/x/web-interface/share/add", data=data)

    async def triple_video(self, aid: Union[str, int]) -> Dict[str, Any]:
        """
        一键三连（点赞、投币、收藏）

        Args:
            aid: AV号

        Returns:
            操作结果
        """
        data = self._build_params(
            aid=aid
        )

        return await self._post("/x/web-interface/archive/like/triple", data=data)
