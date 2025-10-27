"""
bilibili API基础模块
提供所有API模块的基类BaseAPI
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Union, TYPE_CHECKING

from src.utils.logger import get_logger

if TYPE_CHECKING:
    from .bilibili_client import BilibiliClient


class BaseAPI(ABC):
    """bilibili API模块基类"""

    def __init__(self, client: "BilibiliClient", base_url: Optional[str] = None):
        """
        初始化API模块

        Args:
            client: bilibili客户端实例
            base_url: 自定义基础URL，如果不提供则使用客户端默认URL
        """
        self.client = client
        self._custom_base_url = base_url
        self.logger = get_logger(self.__class__.__name__)
    @property
    def base_url(self) -> str:
        """API基础URL"""
        return self._custom_base_url or self.client.BASE_URL

    async def _get(self, endpoint: str, **kwargs) -> Any:
        """便捷的GET请求方法"""
        # 如果endpoint是完整URL，直接使用，否则拼接基础URL
        if endpoint.startswith(('http://', 'https://')):
            full_url = endpoint
        else:
            base = self._custom_base_url or self.client.BASE_URL
            full_url = f"{base.rstrip('/')}/{endpoint.lstrip('/')}"

        return await self.client._request('GET', full_url, **kwargs)

    async def _post(self, endpoint: str, **kwargs) -> Any:
        """便捷的POST请求方法"""
        # 如果endpoint是完整URL，直接使用，否则拼接基础URL
        if endpoint.startswith(('http://', 'https://')):
            full_url = endpoint
        else:
            base = self._custom_base_url or self.client.BASE_URL
            full_url = f"{base.rstrip('/')}/{endpoint.lstrip('/')}"

        return await self.client._request('POST', full_url, **kwargs)

    def _build_params(self, **params) -> Dict[str, Any]:
        """构建请求参数，过滤掉None值"""
        return {k: v for k, v in params.items() if v is not None}


