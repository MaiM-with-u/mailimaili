"""
bilibili API客户端基础类
提供通用的HTTP请求方法和bilibili API相关功能
"""

from typing import Any, Dict, Optional
from urllib.parse import urljoin

import aiohttp

from ..utils.logger import get_logger

logger = get_logger("BilibiliClient")


class BilibiliClient:
    """bilibili API客户端"""

    BASE_URL = "https://api.bilibili.com"

    def __init__(
        self,
        session: Optional[aiohttp.ClientSession] = None,
        cookies: Optional[Dict[str, str]] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: int = 30
    ):
        """
        初始化客户端

        Args:
            session: 可选的aiohttp会话，如果不提供将自动创建
            cookies: Cookie字典
            headers: 请求头字典
            timeout: 请求超时时间（秒）
        """
        self._original_session = session
        self.session = session
        self.cookies = cookies or {}
        self.headers = headers or {}
        self.timeout = aiohttp.ClientTimeout(total=timeout)
        self._managed_session = False

        # 设置默认请求头
        self.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Referer": "https://www.bilibili.com",
            "Origin": "https://www.bilibili.com"
        })

    async def __aenter__(self):
        if self.session is None:
            logger.info("初始化bilibili API客户端会话")
            self.session = aiohttp.ClientSession(
                timeout=self.timeout,
                cookies=self.cookies,
                headers=self.headers
            )
            self._managed_session = True
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session and self._managed_session:
            logger.info("关闭bilibili API客户端会话")
            await self.session.close()
            self.session = None

    def _get_full_url(self, endpoint: str) -> str:
        """获取完整的API URL"""
        if endpoint.startswith("http"):
            return endpoint
        return urljoin(self.BASE_URL, endpoint.lstrip("/"))

    async def _request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        发送HTTP请求

        Args:
            method: HTTP方法
            endpoint: API端点
            params: URL参数
            data: 表单数据
            json_data: JSON数据
            headers: 额外的请求头
            **kwargs: 其他参数

        Returns:
            API响应数据

        Raises:
            aiohttp.ClientError: HTTP请求错误
            ValueError: API返回错误
        """
        if self.session is None:
            raise RuntimeError("Client session not initialized. Use async context manager or call initialize() first.")

        url = self._get_full_url(endpoint)
        request_headers = self.headers.copy()
        if headers:
            request_headers.update(headers)

        # 记录请求开始
        logger.info(f"API请求开始: {method} {url}")
        if params:
            logger.debug(f"请求参数: {params}")
        if json_data:
            logger.debug(f"请求JSON数据: {json_data}")
        if data:
            logger.debug(f"请求表单数据: {data}")

        # 准备请求数据
        request_kwargs = {
            "params": params,
            "headers": request_headers,
            **kwargs
        }

        if json_data is not None:
            request_kwargs["json"] = json_data
        elif data is not None:
            request_kwargs["data"] = data

        try:
            async with self.session.request(method, url, **request_kwargs) as response:
                response.raise_for_status()
                result = await response.json()

                # 检查bilibili API的标准响应格式
                if result.get("code") != 0:
                    error_msg = result.get("message", "Unknown error")
                    logger.error(f"API响应错误: {error_msg} (code: {result.get('code')})")
                    raise ValueError(f"Bilibili API error: {error_msg}")

                logger.info(f"API请求成功: {method} {url}")
                return result.get("data", result)

        except aiohttp.ClientError as e:
            logger.error(f"HTTP请求失败: {method} {url} - {e}")
            raise
        except ValueError as e:
            logger.error(f"API响应解析失败: {method} {url} - {e}")
            raise

    async def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """发送GET请求"""
        return await self._request("GET", endpoint, params=params, headers=headers, **kwargs)

    async def post(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """发送POST请求"""
        return await self._request("POST", endpoint, params=params, data=data, json_data=json_data, headers=headers, **kwargs)

    def update_cookies(self, cookies: Dict[str, str]):
        """更新cookies"""
        self.cookies.update(cookies)
        if self.session:
            self.session.cookie_jar.update_cookies(cookies)

    def update_headers(self, headers: Dict[str, str]):
        """更新请求头"""
        self.headers.update(headers)

    async def close(self):
        """关闭会话"""
        if self.session:
            await self.session.close()
            self.session = None
