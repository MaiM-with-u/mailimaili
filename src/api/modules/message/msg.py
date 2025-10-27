"""
bilibili通知消息API
提供获取未读消息数、回复消息列表等功能
"""

from typing import Optional
from ...base import BaseAPI
from .types import (
    UnreadCountResponse,
    ReplyListResponse,
    UnreadCountParams,
    ReplyListParams
)


class MessageAPI(BaseAPI):
    """通知消息API"""

    # API端点常量
    UNREAD_COUNT_ENDPOINT = "/x/msgfeed/unread"
    UNREAD_COUNT_NEW_ENDPOINT = "/x/im/web/msgfeed/unread"
    REPLY_LIST_ENDPOINT = "/x/msgfeed/reply"

    async def get_unread_count(
        self,
        build: int = 0,
        mobi_app: Optional[str] = None,
        use_new_api: bool = True
    ) -> UnreadCountResponse:
        """
        获取未读消息数

        Args:
            build: 客户端内部版本号，默认为0
            mobi_app: 平台标识，可为"web"等
            use_new_api: 是否使用新接口，默认为True

        Returns:
            UnreadCountResponse: 未读消息数响应

        Note:
            本接口不会返回未读的私信数，要获取未读的私信数请参阅私信相关说明
        """
        endpoint = self.UNREAD_COUNT_NEW_ENDPOINT if use_new_api else self.UNREAD_COUNT_ENDPOINT

        params = {}
        if build > 0:
            params["build"] = build
        if mobi_app:
            params["mobi_app"] = mobi_app

        return await self._get(endpoint, params=params)

    async def get_reply_list(
        self,
        build: int = 0,
        mobi_app: Optional[str] = None,
        id_: Optional[int] = None,
        reply_time: Optional[int] = None,
        platform: Optional[str] = None,
        web_location: Optional[str] = None
    ) -> ReplyListResponse:
        """
        获取"回复我的"信息

        Args:
            build: 客户端内部版本号，默认为0
            mobi_app: 平台标识，可为"web"等
            id_: 起始id，用于分页
            reply_time: 起始时间，用于分页
            platform: 平台标识，可为"web"等
            web_location: 暂时不知道是啥

        Returns:
            ReplyListResponse: 回复消息列表响应
        """
        params = {}
        if build > 0:
            params["build"] = build
        if mobi_app:
            params["mobi_app"] = mobi_app
        if id_ is not None:
            params["id"] = id_
        if reply_time is not None:
            params["reply_time"] = reply_time
        if platform:
            params["platform"] = platform
        if web_location:
            params["web_location"] = web_location

        return await self._get(self.REPLY_LIST_ENDPOINT, params=params)
