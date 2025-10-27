"""
bilibili API客户端库
为AI机器人提供完整的bilibili功能支持

基于模块化设计，支持按需加载不同的API功能模块
"""

from .bilibili_client import BilibiliClient

# 直接导入API模块类
from .modules.comment.api import CommentAPI
from .modules.video.api import VideoAPI
from .modules.user.api import UserAPI
from .modules.live.api import LiveAPI
from .modules.dynamic.api import DynamicAPI

__all__ = [
    "BilibiliClient",
    "BilibiliAPI",
    "create_bilibili_client",
    "CommentAPI",
    "VideoAPI",
    "UserAPI",
    "LiveAPI",
    "DynamicAPI"
]


def create_bilibili_client(
    cookies: dict = None,
    headers: dict = None,
    timeout: int = 30
) -> BilibiliClient:
    """
    创建bilibili客户端实例

    Args:
        cookies: Cookie字典，用于身份验证
        headers: 额外的请求头
        timeout: 请求超时时间（秒）

    Returns:
        配置好的BilibiliClient实例

    Example:
        ```python
        client = create_bilibili_client(cookies={"SESSDATA": "your_session_data"})
        async with client:
            # 直接使用底层API
            comments = await client.get("/x/v2/reply", params={"oid": "123456", "type": 1})
        ```
    """
    return BilibiliClient(cookies=cookies, headers=headers, timeout=timeout)




class BilibiliAPI:
    """
    bilibili API统一接口
    提供静态加载的各个功能模块

    主要特性：
    - 模块化设计，静态加载所有模块
    - 统一的异步上下文管理
    - 完整的类型提示支持
    """

    def __init__(
        self,
        cookies: dict = None,
        headers: dict = None,
        timeout: int = 30
    ):
        """
        初始化bilibili API

        Args:
            cookies: Cookie字典，用于身份验证
            headers: 额外的请求头
            timeout: 请求超时时间（秒）

        Example:
            ```python
            api = BilibiliAPI(cookies={"SESSDATA": "your_session"})

            async with api:
                comments = await api.comment.get_video_comments("BV1xx411x7xD")
                video_info = await api.video.get_video_info(bvid="BV1xx411x7xD")
            ```
        """
        self.client = BilibiliClient(cookies=cookies, headers=headers, timeout=timeout)

        # 静态加载所有模块
        self.comment: CommentAPI = CommentAPI(self.client)
        self.video: VideoAPI = VideoAPI(self.client)
        self.user: UserAPI = UserAPI(self.client)
        self.live: LiveAPI = LiveAPI(self.client)
        self.dynamic: DynamicAPI = DynamicAPI(self.client)


    async def __aenter__(self):
        await self.client.__aenter__()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.__aexit__(exc_type, exc_val, exc_tb)

    async def close(self):
        """关闭客户端"""
        await self.client.close()
