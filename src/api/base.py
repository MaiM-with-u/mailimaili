"""
bilibili API基础模块
提供所有API模块的基类和通用工具
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Union, TYPE_CHECKING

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


class APIModule(ABC):
    """API模块接口"""

    @property
    @abstractmethod
    def name(self) -> str:
        """模块名称"""
        pass

    @abstractmethod
    def get_api_class(self) -> type:
        """获取API实现类"""
        pass


class ModuleRegistry:
    """模块注册器"""

    def __init__(self):
        self._modules: Dict[str, APIModule] = {}

    def register(self, module: APIModule):
        """注册模块"""
        self._modules[module.name] = module

    def get_module(self, name: str) -> Optional[APIModule]:
        """获取模块"""
        return self._modules.get(name)

    def list_modules(self) -> list[str]:
        """列出所有已注册的模块"""
        return list(self._modules.keys())

    def create_api_instance(self, name: str, client: "BilibiliClient", base_url: Optional[str] = None) -> Optional[Any]:
        """创建API实例"""
        module = self.get_module(name)
        if module:
            api_class = module.get_api_class()
            return api_class(client, base_url=base_url)
        return None


# 全局模块注册器
module_registry = ModuleRegistry()


def register_module(module: APIModule):
    """注册模块的装饰器"""
    module_registry.register(module)
    return module


def get_registered_modules() -> list[str]:
    """获取所有已注册的模块名称"""
    return module_registry.list_modules()
