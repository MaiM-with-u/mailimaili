"""
bilibili API客户端库
为AI机器人提供完整的bilibili功能支持

基于模块化设计，支持按需加载不同的API功能模块
"""

from .bilibili_client import BilibiliClient
from .base import module_registry, get_registered_modules

# 导入所有模块以确保注册
from . import modules

__all__ = [
    "BilibiliClient",
    "BilibiliAPI",
    "create_bilibili_client",
    "get_available_modules",
    "load_module"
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


def get_available_modules() -> list[str]:
    """
    获取所有可用的API模块

    Returns:
        模块名称列表

    Example:
        ```python
        modules = get_available_modules()
        print(modules)  # ['comment', 'video', 'user', 'live']
        ```
    """
    return get_registered_modules()


def load_module(module_name: str, client: BilibiliClient, base_url: str = None):
    """
    加载指定的API模块

    Args:
        module_name: 模块名称
        client: bilibili客户端实例
        base_url: 可选的自定义基础URL

    Returns:
        模块API实例

    Raises:
        ValueError: 模块不存在时抛出

    Example:
        ```python
        client = create_bilibili_client()
        comment_api = load_module("comment", client)

        # 或使用自定义base_url
        comment_api = load_module("comment", client, base_url="https://custom-api.example.com")

        async with client:
            comments = await comment_api.get_video_comments("BV1xx411x7xD")
        ```
    """
    api_instance = module_registry.create_api_instance(module_name, client, base_url=base_url)
    if api_instance is None:
        available = get_available_modules()
        raise ValueError(f"模块 '{module_name}' 不存在。可用模块: {available}")
    return api_instance


class BilibiliAPI:
    """
    bilibili API统一接口
    支持动态加载和使用不同的功能模块

    主要特性：
    - 模块化设计，按需加载
    - 统一的异步上下文管理
    - 自动模块发现和实例化
    """

    def __init__(
        self,
        cookies: dict = None,
        headers: dict = None,
        timeout: int = 30,
        modules: list[str] = None
    ):
        """
        初始化bilibili API

        Args:
            cookies: Cookie字典，用于身份验证
            headers: 额外的请求头
            timeout: 请求超时时间（秒）
            modules: 要加载的模块列表，None表示加载所有可用模块

        Example:
            ```python
            # 加载所有模块
            api = BilibiliAPI(cookies={"SESSDATA": "your_session"})

            # 只加载指定模块
            api = BilibiliAPI(modules=["comment", "video"])

            async with api:
                comments = await api.comment.get_video_comments("BV1xx411x7xD")
                video_info = await api.video.get_video_info(bvid="BV1xx411x7xD")
            ```
        """
        self.client = BilibiliClient(cookies=cookies, headers=headers, timeout=timeout)
        self._loaded_modules: dict[str, any] = {}

        # 确定要加载的模块
        available_modules = get_available_modules()
        if modules is None:
            modules_to_load = available_modules
        else:
            # 验证模块是否存在
            invalid_modules = set(modules) - set(available_modules)
            if invalid_modules:
                raise ValueError(f"无效的模块: {list(invalid_modules)}")
            modules_to_load = modules

        # 动态加载模块
        for module_name in modules_to_load:
            self._load_module(module_name)

    def _load_module(self, module_name: str, base_url: str = None):
        """加载单个模块"""
        api_instance = load_module(module_name, self.client, base_url=base_url)
        self._loaded_modules[module_name] = api_instance

        # 动态添加为属性
        setattr(self, module_name, api_instance)

    def get_loaded_modules(self) -> list[str]:
        """
        获取已加载的模块列表

        Returns:
            已加载的模块名称列表
        """
        return list(self._loaded_modules.keys())

    def has_module(self, module_name: str) -> bool:
        """
        检查是否已加载指定模块

        Args:
            module_name: 模块名称

        Returns:
            是否已加载
        """
        return module_name in self._loaded_modules

    def load_module(self, module_name: str, base_url: str = None):
        """
        动态加载新模块

        Args:
            module_name: 模块名称
            base_url: 可选的自定义基础URL

        Raises:
            ValueError: 模块不存在或已加载时抛出
        """
        if self.has_module(module_name):
            raise ValueError(f"模块 '{module_name}' 已加载")

        available = get_available_modules()
        if module_name not in available:
            raise ValueError(f"模块 '{module_name}' 不存在。可用模块: {available}")

        self._load_module(module_name, base_url=base_url)

    async def __aenter__(self):
        await self.client.__aenter__()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.__aexit__(exc_type, exc_val, exc_tb)

    async def close(self):
        """关闭客户端"""
        await self.client.close()
