"""
bilibili动态API
包含获取动态列表和检测新动态功能
"""

from typing import Optional
from ...base import BaseAPI
from .types import (
    DynamicListResponse,
    DynamicUpdateResponse,
    DynamicItem,
    UserID
)


class DynamicAllAPI(BaseAPI):
    """动态API"""

    # API端点常量
    DYNAMIC_FEED_ALL_ENDPOINT = "/x/polymer/web-dynamic/v1/feed/all"
    DYNAMIC_FEED_UPDATE_ENDPOINT = "/x/polymer/web-dynamic/v1/feed/all/update"

    async def get_dynamic_list(
        self,
        type_: str = "all",
        host_mid: Optional[UserID] = None,
        offset: Optional[int] = None,
        update_baseline: Optional[str] = None,
        platform: str = "web",
        features: str = "itemOpusStyle,listOnlyfans,opusBigCover,onlyfansVote,decorationCard,onlyfansAssetsV2,forwardListHidden,ugcDelete",
        web_location: str = "333.1365"
    ) -> DynamicListResponse:
        """
        获取全部动态列表

        Args:
            type_: 动态类型过滤，默认为"all"，可选"all"/"video"/"pgc"/"article"
            host_mid: UP主UID，用于获取指定用户的动态
            offset: 分页偏移量
            update_baseline: 更新基线，用于获取新动态
            platform: 平台，默认为"web"
            features: 功能开关
            web_location: 网页位置标识

        Returns:
            动态列表响应
        """
        params = self._build_params(
            type=type_,
            host_mid=host_mid,
            offset=offset,
            update_baseline=update_baseline,
            platform=platform,
            features=features,
            web_location=web_location
        )

        return await self._get(self.DYNAMIC_FEED_ALL_ENDPOINT, params=params)

    async def check_new_dynamics(
        self,
        type_: str = "all",
        update_baseline: str = "0",
        web_location: str = "333.1365"
    ) -> DynamicUpdateResponse:
        """
        检测是否有新动态

        Args:
            type_: 动态类型，默认为"all"
            update_baseline: 更新基线，用于检测是否有新动态,默认为上次请求 获取全部动态列表 返回的 update_baseline, 填 0 也可正常获取
            web_location: 网页位置标识

        Returns:
            新动态检测结果
        """
        params = self._build_params(
            type=type_,
            update_baseline=update_baseline,
            web_location=web_location
        )

        return await self._get(self.DYNAMIC_FEED_UPDATE_ENDPOINT, params=params)
