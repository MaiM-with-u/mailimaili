"""
bilibili评论列表API
包含评论列表获取、回复等功能
"""

from typing import Dict, List, Optional, Any, Union
from ...base import BaseAPI
from ....utils.logger import get_logger

logger = get_logger("CommentList")


class CommentListAPI(BaseAPI):
    """评论列表API"""

    async def get_comments(
        self,
        oid: Union[str, int],
        type_: int = 1,
        sort: int = 0,
        page: int = 1,
        nohot: int = 0,
        ps: int = 20
    ) -> Dict[str, Any]:
        """
        获取评论列表

        Args:
            oid: 对象ID（视频av号、动态ID等）
            type_: 评论类型，默认为1（视频评论）
                1: 视频评论
                11: 动态评论
                17: 活动评论
                12: 专栏评论
            sort: 排序方式
                0: 按时间倒序
                1: 按点赞数倒序
                2: 按回复数倒序
            page: 页码，从1开始
            nohot: 是否不显示热门评论，0: 显示，1: 不显示
            ps: 每页条数，默认20，最大49

        Returns:
            评论数据字典
        """
        logger.info(f"获取评论列表: oid={oid}, type={type_}, page={page}, ps={ps}")

        params = self._build_params(
            oid=oid,
            type=type_,
            sort=sort,
            pn=page,
            nohot=nohot,
            ps=min(ps, 49)  # 限制最大每页条数
        )

        try:
            result = await self._get("/x/v2/reply", params=params)
            comment_count = result.get("count", 0) if isinstance(result, dict) else 0
            logger.info(f"获取评论列表成功: oid={oid}, 返回{comment_count}条评论")
            return result
        except Exception as e:
            logger.error(f"获取评论列表失败: oid={oid} - {e}")
            raise

    async def get_video_comments(
        self,
        avid: Union[str, int],
        sort: int = 0,
        page: int = 1,
        nohot: int = 0,
        ps: int = 20
    ) -> Dict[str, Any]:
        """
        获取视频评论列表

        Args:
            avid: 视频AV号或BV号
            sort: 排序方式，0: 时间倒序，1: 点赞倒序，2: 回复倒序
            page: 页码
            nohot: 是否不显示热门评论
            ps: 每页条数

        Returns:
            视频评论数据
        """
        return await self.get_comments(avid, type_=1, sort=sort, page=page, nohot=nohot, ps=ps)

    async def get_dynamic_comments(
        self,
        dynamic_id: Union[str, int],
        sort: int = 0,
        page: int = 1,
        nohot: int = 0,
        ps: int = 20
    ) -> Dict[str, Any]:
        """
        获取动态评论列表

        Args:
            dynamic_id: 动态ID
            sort: 排序方式
            page: 页码
            nohot: 是否不显示热门评论
            ps: 每页条数

        Returns:
            动态评论数据
        """
        return await self.get_comments(dynamic_id, type_=11, sort=sort, page=page, nohot=nohot, ps=ps)

    async def get_replies(
        self,
        oid: Union[str, int],
        root: Union[str, int],
        type_: int = 1,
        page: int = 1,
        ps: int = 10
    ) -> Dict[str, Any]:
        """
        获取评论的回复列表

        Args:
            oid: 对象ID
            root: 根评论ID
            type_: 评论类型
            page: 页码
            ps: 每页条数，默认10

        Returns:
            回复评论数据
        """
        params = self._build_params(
            oid=oid,
            root=root,
            type=type_,
            pn=page,
            ps=ps
        )

        return await self._get("/x/v2/reply/reply", params=params)

    async def get_comment_detail(
        self,
        oid: Union[str, int],
        root: Union[str, int],
        type_: int = 1
    ) -> Dict[str, Any]:
        """
        获取单条评论详情

        Args:
            oid: 对象ID
            root: 评论ID
            type_: 评论类型

        Returns:
            评论详情数据
        """
        params = self._build_params(
            oid=oid,
            root=root,
            type=type_
        )

        return await self._get("/x/v2/reply/detail", params=params)

    async def get_all_comments(
        self,
        oid: Union[str, int],
        type_: int = 1,
        sort: int = 0,
        max_pages: Optional[int] = None,
        ps: int = 49
    ) -> List[Dict[str, Any]]:
        """
        获取所有评论（自动分页）

        Args:
            oid: 对象ID
            type_: 评论类型
            sort: 排序方式
            max_pages: 最大页数限制，None表示获取所有
            ps: 每页条数

        Returns:
            所有评论列表
        """
        all_comments = []
        page = 1

        while True:
            try:
                result = await self.get_comments(oid, type_, sort, page, ps=ps)

                comments = result.get("replies", [])
                if not comments:
                    break

                all_comments.extend(comments)

                # 检查是否还有更多页
                cursor = result.get("cursor", {})
                if not cursor.get("is_end", True):
                    page += 1
                    if max_pages and page > max_pages:
                        break
                else:
                    break

            except Exception as e:
                print(f"获取第{page}页评论失败: {e}")
                break

        return all_comments
