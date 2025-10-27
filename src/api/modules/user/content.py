"""
bilibili用户内容API
包含用户投稿视频、音频、动态等内容
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI


class UserContentAPI(BaseAPI):
    """用户内容API"""

    async def get_user_videos(
        self,
        mid: Union[str, int],
        ps: int = 30,
        pn: int = 1,
        tid: Optional[int] = None,
        keyword: Optional[str] = None,
        order: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        获取用户投稿视频

        Args:
            mid: 用户ID
            ps: 每页条数，默认30
            pn: 页码，默认1
            tid: 分区ID，可选
            keyword: 关键词，可选
            order: 排序方式，可选

        Returns:
            用户视频列表
        """
        params = self._build_params(
            mid=mid,
            ps=ps,
            pn=pn,
            tid=tid,
            keyword=keyword,
            order=order
        )

        return await self._get("/x/space/arc/search", params=params)

    async def get_user_audios(
        self,
        mid: Union[str, int],
        ps: int = 30,
        pn: int = 1
    ) -> Dict[str, Any]:
        """
        获取用户投稿音频

        Args:
            mid: 用户ID
            ps: 每页条数，默认30
            pn: 页码，默认1

        Returns:
            用户音频列表
        """
        params = self._build_params(
            uid=mid,
            ps=ps,
            pn=pn
        )

        return await self._get("/x/space/audio", params=params)

    async def get_user_dynamic(
        self,
        mid: Union[str, int],
        offset: Optional[str] = None,
        need_top: int = 1
    ) -> Dict[str, Any]:
        """
        获取用户动态

        Args:
            mid: 用户ID
            offset: 分页偏移量
            need_top: 是否需要置顶动态

        Returns:
            用户动态
        """
        params = self._build_params(
            visitor_uid=mid,
            host_uid=mid,
            offset=offset,
            need_top=need_top
        )

        return await self._get("/x/polymer/web-dynamic/v1/feed/space", params=params)
