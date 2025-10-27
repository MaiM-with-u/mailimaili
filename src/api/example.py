#!/usr/bin/env python3
"""
bilibili动态API使用示例
演示如何调用查询所有动态的API

使用前准备：
1. 复制 config-template.toml 为 config.toml
2. 编辑 config.toml，配置以下信息：
   - api.uid: 你的bilibili用户ID（可在个人主页URL中找到）
   - api.sessdata: 从浏览器Cookie中获取的SESSDATA
     获取方法：登录bilibili.com -> F12 -> Application -> Cookies -> SESSDATA

API功能说明：
- get_dynamic_list(): 获取动态列表
  * type_: "all"(全部)/"video"(视频)/"pgc"(番剧)/"article"(专栏)
  * host_mid: 指定用户UID，只获取该用户的动态
  * offset: 分页偏移量
- check_new_dynamics(): 检测新动态数量

运行示例：
python -m src.api.example
"""

import asyncio

from src.api.bilibili_client import BilibiliClient
from src.api.modules.dynamic.api import DynamicAPI
from src.utils.config import get_config_value
from src.utils.logger import get_logger
from src.api import BilibiliAPI

logger = get_logger("example")


async def main():
    """主函数：演示获取所有动态"""

    # 从配置文件获取API配置
    sessdata = get_config_value('api.sessdata')
    uid = get_config_value('api.uid')

    logger.info(f"👤 使用用户ID: {uid}")
    logger.info(f"🍪 SESSDATA: {sessdata[:20]}...")  # 只显示前20个字符

    # 设置cookies
    cookies = {
        'SESSDATA': sessdata,
    }

    async with BilibiliAPI(cookies=cookies) as api:
        response = await api.dynamic.get_dynamic_list(host_mid=uid)
        items = response.get("items")
        for item in items:
            logger.info("="*50 + " 动态 " + "="*50)
            logger.info(f"🔍 动态ID: {item.get('id_str')}")
            logger.info(f"🔍 动态类型: {item.get('type')}")
            logger.info(f"🔍 动态内容: {item.get('modules').get("module_author").get("name")}: {item.get('modules').get("module_dynamic").get("major").get("opus").get("summary").get("text")}")
            logger.info(f"🔍 动态可见: {item.get('visible')}")
            logger.info(f"🔍 动态源: {item.get('orig')}")
            logger.info("="*100)

if __name__ == "__main__":
    asyncio.run(main())

