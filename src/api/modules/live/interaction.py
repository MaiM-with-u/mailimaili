"""
bilibili直播互动API
包含弹幕、礼物、粉丝勋章等互动功能
"""

from typing import Dict, Optional, Any, Union
from ...base import BaseAPI


class LiveInteractionAPI(BaseAPI):
    """直播互动API"""

    async def get_danmaku_config(self, room_id: Union[str, int]) -> Dict[str, Any]:
        """
        获取弹幕配置

        Args:
            room_id: 直播间ID

        Returns:
            弹幕配置
        """
        params = self._build_params(
            room_id=room_id
        )

        return await self._get("/xlive/web-room/v1/index/getDanmuInfo", params=params)

    async def send_danmaku(
        self,
        room_id: Union[str, int],
        msg: str,
        color: int = 16777215,
        fontsize: int = 25,
        mode: int = 1,
        bubble: int = 0
    ) -> Dict[str, Any]:
        """
        发送弹幕

        Args:
            room_id: 直播间ID
            msg: 弹幕内容
            color: 弹幕颜色，默认白色
            fontsize: 字体大小
            mode: 弹幕模式，1:普通弹幕，4:底部弹幕，5:顶部弹幕
            bubble: 气泡类型

        Returns:
            发送结果
        """
        data = self._build_params(
            roomid=room_id,
            msg=msg,
            color=color,
            fontsize=fontsize,
            mode=mode,
            bubble=bubble
        )

        return await self._post("/msg/send", data=data)

    async def get_gift_config(self) -> Dict[str, Any]:
        """
        获取礼物配置

        Returns:
            礼物配置
        """
        return await self._get("/gift/v3/smalltv/get-config")

    async def send_gift(
        self,
        room_id: Union[str, int],
        uid: Union[str, int],
        gift_id: Union[str, int],
        gift_num: int,
        coin_type: str = "gold",
        biz_id: Union[str, int] = ""
    ) -> Dict[str, Any]:
        """
        发送礼物

        Args:
            room_id: 直播间ID
            uid: 用户ID
            gift_id: 礼物ID
            gift_num: 礼物数量
            coin_type: 货币类型，gold或silver
            biz_id: 业务ID

        Returns:
            发送结果
        """
        data = self._build_params(
            roomid=room_id,
            uid=uid,
            gift_id=gift_id,
            gift_num=gift_num,
            coin_type=coin_type,
            biz_id=biz_id
        )

        return await self._post("/gift/v2/live/send", data=data)

    async def get_user_medal(self, uid: Union[str, int]) -> Dict[str, Any]:
        """
        获取用户粉丝勋章

        Args:
            uid: 用户ID

        Returns:
            粉丝勋章信息
        """
        params = self._build_params(
            uid=uid
        )

        return await self._get("/xlive/web-ucenter/user/MedalWall", params=params)

    async def wear_medal(self, medal_id: Union[str, int]) -> Dict[str, Any]:
        """
        佩戴粉丝勋章

        Args:
            medal_id: 勋章ID

        Returns:
            操作结果
        """
        data = self._build_params(
            medal_id=medal_id
        )

        return await self._post("/xlive/web-room/v1/fansMedal/wear", data=data)

    async def follow_live_room(self, room_id: Union[str, int], follow: bool = True) -> Dict[str, Any]:
        """
        关注/取消关注直播间

        Args:
            room_id: 直播间ID
            follow: True为关注，False为取消关注

        Returns:
            操作结果
        """
        data = self._build_params(
            roomid=room_id,
            follow=1 if follow else 0
        )

        return await self._post("/room/v1/Room/follow", data=data)
