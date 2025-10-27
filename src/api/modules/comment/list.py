"""
bilibili评论列表API
包含获取评论列表、回复、对话树等功能
"""

from typing import Optional
from ...base import BaseAPI
from .types import (
    CommentListResponse,
    CommentReplyResponse,
    CommentDialogResponse,
    CommentHotResponse,
    CommentCountResponse,
    CommentID,
    TargetID,
    CommentType,
    CommentSort
)


class CommentListAPI(BaseAPI):
    """评论列表API"""

    # API端点常量
    COMMENT_LIST_ENDPOINT = "/x/v2/reply"
    COMMENT_LIST_LAZY_ENDPOINT = "/x/v2/reply/wbi/main"
    COMMENT_REPLY_ENDPOINT = "/x/v2/reply/reply"
    COMMENT_DIALOG_ENDPOINT = "/x/v2/reply/dialog/cursor"
    COMMENT_HOT_ENDPOINT = "/x/v2/reply/hot"
    COMMENT_COUNT_ENDPOINT = "/x/v2/reply/count"

    async def get_comment_list(
        self,
        type_: int,
        oid: TargetID,
        sort: int = CommentSort.TIME,
        nohot: int = 0,
        ps: int = 20,
        pn: int = 1,
        access_key: Optional[str] = None
    ) -> CommentListResponse:
        """
        获取评论区明细_翻页加载

        Args:
            type_: 评论区类型代码，见CommentType枚举
            oid: 目标评论区id
            sort: 排序方式，0：按时间，1：按热度，2：按回复数
            nohot: 是否不显示热评，1：不显示，0：显示
            ps: 每页项数，1-20
            pn: 页码，从1开始
            access_key: APP登录Token（APP方式时必需）

        Returns:
            评论列表响应
        """
        params = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            sort=sort,
            nohot=nohot,
            ps=min(max(ps, 1), 20),  # 限制在1-20范围内
            pn=pn
        )

        return await self._get(self.COMMENT_LIST_ENDPOINT, params=params)

    async def get_comment_list_lazy(
        self,
        oid: TargetID,
        type_: int = CommentType.VIDEO,
        mode: int = 3,
        next_: Optional[int] = None,
        pagination_str: Optional[str] = None,
        plat: int = 1,
        seek_rpid: Optional[str] = None,
        web_location: str = "1315875",
        access_key: Optional[str] = None
    ) -> CommentListResponse:
        """
        获取评论区明细_懒加载

        Args:
            oid: 目标评论区id
            type_: 评论区类型代码，默认为视频
            mode: 排序方式，0 3：仅按热度，1：按热度+按时间，2：仅按时间
            next_: 翻页参数（已弃用）
            pagination_str: 分页信息字符串
            plat: 平台类型
            seek_rpid: 空
            web_location: 网页位置标识
            access_key: APP登录Token

        Returns:
            评论列表响应
        """
        params = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            mode=mode,
            next=next_,
            pagination_str=pagination_str,
            plat=plat,
            seek_rpid=seek_rpid,
            web_location=web_location
        )

        return await self._get(self.COMMENT_LIST_LAZY_ENDPOINT, params=params)

    async def get_comment_replies(
        self,
        type_: int,
        oid: TargetID,
        root: CommentID,
        ps: int = 20,
        pn: int = 1,
        access_key: Optional[str] = None
    ) -> CommentReplyResponse:
        """
        获取指定评论的回复

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            root: 根回复rpid
            ps: 每页项数，1-49
            pn: 页码，从1开始
            access_key: APP登录Token

        Returns:
            评论回复响应
        """
        params = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            root=root,
            ps=min(max(ps, 1), 49),  # 限制在1-49范围内
            pn=pn
        )

        return await self._get(self.COMMENT_REPLY_ENDPOINT, params=params)

    async def get_comment_dialog(
        self,
        type_: int,
        oid: TargetID,
        root: CommentID,
        dialog: CommentID,
        size: int,
        min_floor: Optional[int] = None,
        access_key: Optional[str] = None
    ) -> CommentDialogResponse:
        """
        获取指定评论对话树

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            root: 根回复rpid
            dialog: 对话树根rpid
            size: 每页最大项数
            min_floor: 最小楼层
            access_key: APP登录Token

        Returns:
            评论对话树响应
        """
        params = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            root=root,
            dialog=dialog,
            size=size,
            min_floor=min_floor
        )

        return await self._get(self.COMMENT_DIALOG_ENDPOINT, params=params)

    async def get_hot_comments(
        self,
        type_: int,
        oid: TargetID,
        root: CommentID,
        ps: int = 20,
        pn: int = 1,
        access_key: Optional[str] = None
    ) -> CommentHotResponse:
        """
        获取评论区热评

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            root: 根回复rpid
            ps: 每页项数，1-49
            pn: 页码，从1开始
            access_key: APP登录Token

        Returns:
            评论热评响应
        """
        params = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            root=root,
            ps=min(max(ps, 1), 49),  # 限制在1-49范围内
            pn=pn
        )

        return await self._get(self.COMMENT_HOT_ENDPOINT, params=params)

    async def get_comment_count(
        self,
        type_: int,
        oid: TargetID
    ) -> CommentCountResponse:
        """
        获取评论区评论总数

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id

        Returns:
            评论总数响应
        """
        params = self._build_params(
            type=type_,
            oid=oid
        )

        return await self._get(self.COMMENT_COUNT_ENDPOINT, params=params)
