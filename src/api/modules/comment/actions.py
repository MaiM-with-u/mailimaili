"""
bilibili评论操作API
包含点赞、回复、删除等操作功能
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI
from ....utils.logger import get_logger

logger = get_logger("CommentActions")


class CommentActionsAPI(BaseAPI):
    """评论操作API"""

    async def action(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        action: int,
        type_: int = 1,
        extra: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        执行评论操作

        Args:
            oid: 对象ID（视频av号、动态ID等）
            rpid: 评论ID
            action: 操作类型
                0: 取消操作
                1: 点赞
                2: 点踩
                3: 取消点赞
                4: 取消点踩
            type_: 评论类型，默认为1（视频评论）
            extra: 额外参数（JSON字符串）

        Returns:
            操作结果
        """
        data = self._build_params(
            oid=oid,
            rpid=rpid,
            action=action,
            type=type_,
            **({"extra": extra} if extra else {})
        )

        return await self._post("/x/v2/reply/action", data=data)

    async def like_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        点赞评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            type_: 评论类型

        Returns:
            操作结果
        """
        logger.info(f"点赞评论: oid={oid}, rpid={rpid}, type={type_}")
        try:
            result = await self.action(oid, rpid, action=1, type_=type_)
            logger.info(f"点赞评论成功: oid={oid}, rpid={rpid}")
            return result
        except Exception as e:
            logger.error(f"点赞评论失败: oid={oid}, rpid={rpid} - {e}")
            raise

    async def unlike_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        取消点赞评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            type_: 评论类型

        Returns:
            操作结果
        """
        return await self.action(oid, rpid, action=3, type_=type_)

    async def dislike_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        点踩评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            type_: 评论类型

        Returns:
            操作结果
        """
        return await self.action(oid, rpid, action=2, type_=type_)

    async def undislike_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        取消点踩评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            type_: 评论类型

        Returns:
            操作结果
        """
        return await self.action(oid, rpid, action=4, type_=type_)

    async def add_comment(
        self,
        oid: Union[str, int],
        message: str,
        type_: int = 1,
        root: Optional[Union[str, int]] = None,
        parent: Optional[Union[str, int]] = None,
        plat: int = 1
    ) -> Dict[str, Any]:
        """
        添加评论

        Args:
            oid: 对象ID
            message: 评论内容
            type_: 评论类型，默认为1（视频评论）
            root: 根评论ID（回复时填写）
            parent: 父评论ID（回复时填写）
            plat: 平台类型，1: web

        Returns:
            添加结果
        """
        is_reply = root is not None or parent is not None
        operation = "回复评论" if is_reply else "添加评论"
        logger.info(f"{operation}: oid={oid}, message={message[:50]}{'...' if len(message) > 50 else ''}")

        data = self._build_params(
            oid=oid,
            message=message,
            type=type_,
            plat=plat,
            **({"root": root} if root is not None else {}),
            **({"parent": parent} if parent is not None else {})
        )

        try:
            result = await self._post("/x/v2/reply/add", data=data)
            logger.info(f"{operation}成功: oid={oid}")
            return result
        except Exception as e:
            logger.error(f"{operation}失败: oid={oid} - {e}")
            raise

    async def reply_comment(
        self,
        oid: Union[str, int],
        message: str,
        root: Union[str, int],
        parent: Union[str, int],
        type_: int = 1,
        plat: int = 1
    ) -> Dict[str, Any]:
        """
        回复评论

        Args:
            oid: 对象ID
            message: 回复内容
            root: 根评论ID
            parent: 父评论ID
            type_: 评论类型
            plat: 平台类型

        Returns:
            回复结果
        """
        return await self.add_comment(
            oid=oid,
            message=message,
            type_=type_,
            root=root,
            parent=parent,
            plat=plat
        )

    async def delete_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        删除评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            type_: 评论类型

        Returns:
            删除结果
        """
        data = self._build_params(
            oid=oid,
            rpid=rpid,
            type=type_
        )

        return await self._post("/x/v2/reply/del", data=data)

    async def report_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        reason: int,
        content: str = "",
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        举报评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            reason: 举报原因代码
            content: 举报内容描述
            type_: 评论类型

        Returns:
            举报结果
        """
        data = self._build_params(
            oid=oid,
            rpid=rpid,
            reason=reason,
            content=content,
            type=type_
        )

        return await self._post("/x/v2/reply/report", data=data)

    async def pin_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        action: int,
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        置顶/取消置顶评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            action: 操作，1: 置顶，0: 取消置顶
            type_: 评论类型

        Returns:
            操作结果
        """
        data = self._build_params(
            oid=oid,
            rpid=rpid,
            action=action,
            type=type_
        )

        return await self._post("/x/v2/reply/pin", data=data)

    async def top_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        置顶评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            type_: 评论类型

        Returns:
            操作结果
        """
        return await self.pin_comment(oid, rpid, action=1, type_=type_)

    async def untop_comment(
        self,
        oid: Union[str, int],
        rpid: Union[str, int],
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        取消置顶评论

        Args:
            oid: 对象ID
            rpid: 评论ID
            type_: 评论类型

        Returns:
            操作结果
        """
        return await self.pin_comment(oid, rpid, action=0, type_=type_)
