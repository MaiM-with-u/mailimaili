"""
bilibili视频信息API
包含视频基本信息、统计信息、标签等功能
"""

from typing import Dict, List, Optional, Any, Union
from ...base import BaseAPI
from ....utils.logger import get_logger

logger = get_logger("VideoInfo")


class VideoInfoAPI(BaseAPI):
    """视频信息API"""

    async def get_video_info(self, aid: Optional[Union[str, int]] = None, bvid: Optional[str] = None) -> Dict[str, Any]:
        """
        获取视频基本信息

        Args:
            aid: AV号
            bvid: BV号

        Returns:
            视频信息
        """
        video_id = f"aid={aid}" if aid else f"bvid={bvid}"
        logger.info(f"获取视频信息: {video_id}")

        params = self._build_params(
            aid=aid,
            bvid=bvid
        )

        try:
            result = await self._get("/x/web-interface/view", params=params)
            video_title = result.get("title", "未知") if isinstance(result, dict) else "未知"
            logger.info(f"获取视频信息成功: {video_id}, title={video_title[:30]}{'...' if len(video_title) > 30 else ''}")
            return result
        except Exception as e:
            logger.error(f"获取视频信息失败: {video_id} - {e}")
            raise

    async def get_video_stat(self, aid: Optional[Union[str, int]] = None, bvid: Optional[str] = None) -> Dict[str, Any]:
        """
        获取视频统计信息

        Args:
            aid: AV号
            bvid: BV号

        Returns:
            视频统计信息
        """
        params = self._build_params(
            aid=aid,
            bvid=bvid
        )

        return await self._get("/x/web-interface/archive/stat", params=params)

    async def get_video_tags(self, aid: Union[str, int]) -> Dict[str, Any]:
        """
        获取视频标签

        Args:
            aid: AV号

        Returns:
            视频标签信息
        """
        params = self._build_params(
            aid=aid
        )

        return await self._get("/x/tag/archive/tags", params=params)

    async def get_related_videos(self, aid: Union[str, int], bvid: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        获取相关视频

        Args:
            aid: AV号
            bvid: BV号

        Returns:
            相关视频列表
        """
        params = self._build_params(
            aid=aid,
            bvid=bvid
        )

        result = await self._get("/x/web-interface/archive/related", params=params)
        return result if isinstance(result, list) else []

    async def get_video_pages(self, aid: Union[str, int], bvid: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        获取视频分P信息

        Args:
            aid: AV号
            bvid: BV号

        Returns:
            视频分P列表
        """
        params = self._build_params(
            aid=aid,
            bvid=bvid
        )

        result = await self._get("/x/player/pagelist", params=params)
        return result if isinstance(result, list) else []
