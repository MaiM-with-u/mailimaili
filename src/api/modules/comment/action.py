"""
bilibili评论操作API
包含发表评论、点赞、点踩、删除、置顶、举报等操作功能
"""

from typing import Optional
from ...base import BaseAPI
from .types import (
    CommentAddRequest,
    CommentAddResponse,
    CommentActionRequest,
    CommentActionResponse,
    CommentHateRequest,
    CommentHateResponse,
    CommentDeleteRequest,
    CommentDeleteResponse,
    CommentTopRequest,
    CommentTopResponse,
    CommentReportRequest,
    CommentReportResponse,
    TargetID,
    CommentID,
    CommentPlatform,
    CommentActionCode,
    CommentReportReason
)


class CommentActionAPI(BaseAPI):
    """评论操作API"""

    # API端点常量
    COMMENT_ADD_ENDPOINT = "/x/v2/reply/add"
    COMMENT_ACTION_ENDPOINT = "/x/v2/reply/action"
    COMMENT_HATE_ENDPOINT = "/x/v2/reply/hate"
    COMMENT_DELETE_ENDPOINT = "/x/v2/reply/del"
    COMMENT_TOP_ENDPOINT = "/x/v2/reply/top"
    COMMENT_REPORT_ENDPOINT = "/x/v2/reply/report"

    async def add_comment(
        self,
        type_: int,
        oid: TargetID,
        message: str,
        root: Optional[CommentID] = None,
        parent: Optional[CommentID] = None,
        plat: int = CommentPlatform.WEB,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentAddResponse:
        """
        发表评论

        Args:
            type_: 评论区类型代码，见CommentType枚举
            oid: 目标评论区id
            message: 发送评论内容（最大1000字符）
            root: 根评论rpid（二级评论以上使用）
            parent: 父评论rpid（二级评论同根评论id，大于二级评论为要回复的评论id）
            plat: 发送平台标识，默认为1（web端）
            access_key: APP登录Token（APP方式时必需）
            csrf: CSRF Token（Cookie方式时必需）

        Returns:
            发表评论响应
        """
        # 验证必要参数
        if not message:
            raise ValueError("评论内容不能为空")

        if len(message) > 1000:
            raise ValueError("评论内容不能超过1000字符")

        # 如果使用Cookie方式，必须提供csrf
        if not access_key and not csrf:
            raise ValueError("Cookie方式需要提供csrf参数")

        data = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            message=message,
            plat=plat,
            csrf=csrf
        )

        # 添加可选参数
        if root is not None:
            data["root"] = root
        if parent is not None:
            data["parent"] = parent

        return await self._post(self.COMMENT_ADD_ENDPOINT, data=data)

    async def like_comment(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        action: int = CommentActionCode.ACTION,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentActionResponse:
        """
        点赞/取消点赞评论

        Args:
            type_: 评论区类型代码，见CommentType枚举
            oid: 目标评论区id
            rpid: 目标评论rpid
            action: 操作代码，0：取消赞，1：点赞
            access_key: APP登录Token（APP方式时必需）
            csrf: CSRF Token（Cookie方式时必需）

        Returns:
            点赞响应
        """
        # 如果使用Cookie方式，必须提供csrf
        if not access_key and not csrf:
            raise ValueError("Cookie方式需要提供csrf参数")

        data = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            rpid=rpid,
            action=action,
            csrf=csrf
        )

        return await self._post(self.COMMENT_ACTION_ENDPOINT, data=data)

    async def hate_comment(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        action: int = CommentActionCode.ACTION,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentHateResponse:
        """
        点踩/取消点踩评论

        Args:
            type_: 评论区类型代码，见CommentType枚举
            oid: 目标评论区id
            rpid: 目标评论rpid
            action: 操作代码，0：取消踩，1：点踩
            access_key: APP登录Token（APP方式时必需）
            csrf: CSRF Token（Cookie方式时必需）

        Returns:
            点踩响应
        """
        # 如果使用Cookie方式，必须提供csrf
        if not access_key and not csrf:
            raise ValueError("Cookie方式需要提供csrf参数")

        data = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            rpid=rpid,
            action=action,
            csrf=csrf
        )

        return await self._post(self.COMMENT_HATE_ENDPOINT, data=data)

    async def delete_comment(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentDeleteResponse:
        """
        删除评论

        注意：只能删除自己的评论，或自己管理的评论区下的评论

        Args:
            type_: 评论区类型代码，见CommentType枚举
            oid: 目标评论区id
            rpid: 目标评论rpid
            access_key: APP登录Token（APP方式时必需）
            csrf: CSRF Token（Cookie方式时必需）

        Returns:
            删除评论响应
        """
        # 如果使用Cookie方式，必须提供csrf
        if not access_key and not csrf:
            raise ValueError("Cookie方式需要提供csrf参数")

        data = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            rpid=rpid,
            csrf=csrf
        )

        return await self._post(self.COMMENT_DELETE_ENDPOINT, data=data)

    async def top_comment(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        action: int = CommentActionCode.ACTION,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentTopResponse:
        """
        置顶/取消置顶评论

        注意：只能置顶自己管理的评论区中的一级评论

        Args:
            type_: 评论区类型代码，见CommentType枚举
            oid: 目标评论区id
            rpid: 目标评论rpid
            action: 操作代码，0：取消置顶，1：设为置顶
            access_key: APP登录Token（APP方式时必需）
            csrf: CSRF Token（Cookie方式时必需）

        Returns:
            置顶评论响应
        """
        # 如果使用Cookie方式，必须提供csrf
        if not access_key and not csrf:
            raise ValueError("Cookie方式需要提供csrf参数")

        data = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            rpid=rpid,
            action=action,
            csrf=csrf
        )

        return await self._post(self.COMMENT_TOP_ENDPOINT, data=data)

    async def report_comment(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        reason: int,
        content: Optional[str] = None,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentReportResponse:
        """
        举报评论

        Args:
            type_: 评论区类型代码，见CommentType枚举
            oid: 目标评论区id
            rpid: 目标评论rpid
            reason: 举报类型，见CommentReportReason枚举
            content: 其他举报备注（reason=0时有效）
            access_key: APP登录Token（APP方式时必需）
            csrf: CSRF Token（Cookie方式时必需）

        Returns:
            举报评论响应
        """
        # 如果使用Cookie方式，必须提供csrf
        if not access_key and not csrf:
            raise ValueError("Cookie方式需要提供csrf参数")

        data = self._build_params(
            access_key=access_key,
            type=type_,
            oid=oid,
            rpid=rpid,
            reason=reason,
            csrf=csrf
        )

        # 添加可选参数
        if content is not None:
            data["content"] = content

        return await self._post(self.COMMENT_REPORT_ENDPOINT, data=data)

    # 便捷方法

    async def like_comment_quick(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentActionResponse:
        """
        点赞评论（便捷方法）

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            rpid: 目标评论rpid
            access_key: APP登录Token
            csrf: CSRF Token

        Returns:
            点赞响应
        """
        return await self.like_comment(type_, oid, rpid, CommentActionCode.ACTION, access_key, csrf)

    async def unlike_comment(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentActionResponse:
        """
        取消点赞评论

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            rpid: 目标评论rpid
            access_key: APP登录Token
            csrf: CSRF Token

        Returns:
            取消点赞响应
        """
        return await self.like_comment(type_, oid, rpid, CommentActionCode.CANCEL, access_key, csrf)

    async def hate_comment_quick(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentHateResponse:
        """
        点踩评论（便捷方法）

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            rpid: 目标评论rpid
            access_key: APP登录Token
            csrf: CSRF Token

        Returns:
            点踩响应
        """
        return await self.hate_comment(type_, oid, rpid, CommentActionCode.ACTION, access_key, csrf)

    async def unhate_comment(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentHateResponse:
        """
        取消点踩评论

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            rpid: 目标评论rpid
            access_key: APP登录Token
            csrf: CSRF Token

        Returns:
            取消点踩响应
        """
        return await self.hate_comment(type_, oid, rpid, CommentActionCode.CANCEL, access_key, csrf)

    async def top_comment_quick(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentTopResponse:
        """
        置顶评论（便捷方法）

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            rpid: 目标评论rpid
            access_key: APP登录Token
            csrf: CSRF Token

        Returns:
            置顶响应
        """
        return await self.top_comment(type_, oid, rpid, CommentActionCode.ACTION, access_key, csrf)

    async def untop_comment(
        self,
        type_: int,
        oid: TargetID,
        rpid: CommentID,
        access_key: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> CommentTopResponse:
        """
        取消置顶评论

        Args:
            type_: 评论区类型代码
            oid: 目标评论区id
            rpid: 目标评论rpid
            access_key: APP登录Token
            csrf: CSRF Token

        Returns:
            取消置顶响应
        """
        return await self.top_comment(type_, oid, rpid, CommentActionCode.CANCEL, access_key, csrf)
