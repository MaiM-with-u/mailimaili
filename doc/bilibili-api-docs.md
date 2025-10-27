# bilibili API 使用指南

一个现代化的 bilibili API 客户端，为麦麦提供完整的 bilibili 账号能力支持，包括评论、动态、消息等异步功能。

## 快速开始

### 环境设置

```bash
# 安装项目依赖
uv sync

# 激活虚拟环境
uv shell
```

### 配置认证

在使用 API 之前，需要配置 bilibili 的认证信息：

1. 复制配置模板：`cp config-template.toml config.toml`
2. 编辑 `config.toml`，在 `[api]` 部分添加：
   ```toml
   [api]
   uid = 123456  # 你的 bilibili 用户 ID（个人主页URL中的数字）
   sessdata = "your_sessdata_here"  # 从浏览器Cookie获取的SESSDATA（必需）
   csrf = "your_csrf_here"  # 从浏览器Cookie获取的bili_jct（预留）
   ```

### 获取认证信息

- **uid**: 访问 bilibili 个人主页，URL 中的数字即为 uid
- **SESSDATA**: 浏览器开发者工具 → Application → Cookies → SESSDATA 字段值
- **csrf**: 浏览器开发者工具 → Application → Cookies → bili_jct 字段值（可选）

## API使用方式

### 1. 统一API接口（推荐）

```python
from src.api import BilibiliAPI
from src.utils.config import get_config_value
import asyncio

async def main():
    # 从配置文件获取认证信息
    sessdata = get_config_value('api.sessdata')
    uid = get_config_value('api.uid')

    cookies = {"SESSDATA": sessdata}

    # 自动加载所有可用模块
    async with BilibiliAPI(cookies=cookies) as api:
        # 获取动态列表
        dynamics = await api.dynamic.get_dynamic_list(host_mid=uid)
        print(f"动态数量: {len(dynamics.get('items', []))}")

        # 获取未读消息
        messages = await api.message.get_unread_msg_count()
        print(f"未读消息: {messages}")

asyncio.run(main())
```

### 2. 使用示例脚本

项目提供了完整的示例脚本 `src/api/example.py`，可以直接运行测试动态API：

```bash
# 确保已配置好 config.toml
python -m src.api.example
```

示例脚本功能：
- 自动加载配置文件
- 获取用户动态列表
- 显示动态详细信息（ID、类型、内容等）

### 3. 单独使用模块

```python
from src.api import create_bilibili_client
from src.api.modules.dynamic.api import DynamicAPI
import asyncio

async def main():
    # 创建底层客户端
    client = create_bilibili_client(cookies={"SESSDATA": "your_sessdata"})

    # 单独使用动态模块
    dynamic_api = DynamicAPI(client)

    async with client:
        dynamics = await dynamic_api.get_dynamic_list(host_mid=123456)
        print(f"动态数量: {len(dynamics.get('items', []))}")

asyncio.run(main())
```

### 4. 自定义配置

```python
from src.api import BilibiliAPI
import asyncio

async def main():
    # 自定义请求头和超时
    api = BilibiliAPI(
        cookies={"SESSDATA": "your_sessdata"},
        headers={"User-Agent": "Custom Agent"},
        timeout=60
    )

    async with api:
        dynamics = await api.dynamic.get_dynamic_list(host_mid=123456)

asyncio.run(main())
```

## API功能模块

### 评论模块 (`comment`)

```python
# 获取视频评论
comments = await api.comment.get_video_comments(oid="视频ID", page=1, ps=20)

# 评论操作
await api.comment.like_comment(oid="视频ID", rpid="评论ID", type_=1)     # 点赞评论
await api.comment.reply_comment(oid="视频ID", message="回复内容")         # 回复评论
await api.comment.delete_comment(oid="视频ID", rpid="评论ID")           # 删除评论
```

### 动态模块 (`dynamic`)

```python
# 获取用户动态列表
dynamics = await api.dynamic.get_dynamic_list(host_mid=123456, type_="all")
# type_ 可选: "all", "video", "pgc", "article"

# 检测新动态数量
update_info = await api.dynamic.check_new_dynamics(update_baseline="上次的baseline")

# 发布动态（支持图文、图片、投票）
await api.dynamic.publish_dynamic(content="动态内容", pics=["图片URL"])
```

### 消息模块 (`message`)

```python
# 获取未读消息数量
unread = await api.message.get_unread_msg_count()

# 获取回复消息列表
replies = await api.message.get_reply_message_list()

# 获取消息会话列表
sessions = await api.message.get_session_list()
```

## 详细功能说明

### 动态处理示例

```python
from src.api.modules.dynamic.types import MajorType

async def process_dynamics():
    async with BilibiliAPI(cookies={"SESSDATA": "your_sessdata"}) as api:
        response = await api.dynamic.get_dynamic_list(host_mid=123456)

        for dynamic in response.get("items", []):
            # 获取动态类型
            major = dynamic["modules"]["module_dynamic"]["major"]

            if major["type"] == MajorType.OPUS:
                # 图文动态
                opus = major["opus"]
                print(f"图文: {opus['summary']['text']}")
            elif major["type"] == MajorType.ARCHIVE:
                # 视频动态
                archive = major["archive"]
                print(f"视频: {archive['title']} - {archive['bvid']}")
```

## 示例脚本详解

### `example.py` 功能说明

项目提供的 `src/api/example.py` 是一个完整的动态API使用示例，展示如何：

1. **自动配置加载**
   - 从 `config.toml` 自动读取配置
   - 设置认证 Cookie
   - 配置日志系统

2. **动态获取与解析**
   - 获取指定用户的动态列表
   - 解析不同类型的动态内容
   - 提取关键信息（ID、类型、内容、可见性等）

3. **结构化输出**
   - 格式化显示动态信息
   - 支持图文、视频等多种动态类型
   - 提供调试和开发参考

### 运行示例

```bash
# 确保已配置好 config.toml
python -m src.api.example
```

输出示例：
```
2024-01-01 12:00:00 - INFO - 👤 使用用户ID: 123456
2024-01-01 12:00:00 - INFO - 🍪 SESSDATA: xxx...
2024-01-01 12:00:01 - INFO - =================================================== 动态 ===================================================
2024-01-01 12:00:01 - INFO - 🔍 动态ID: 123456789
2024-01-01 12:00:01 - INFO - 🔍 动态类型: DYNAMIC_TYPE_OPUS
2024-01-01 12:00:01 - INFO - 🔍 动态内容: 用户名: 这是动态的摘要内容
2024-01-01 12:00:01 - INFO - 🔍 动态可见: True
2024-01-01 12:00:01 - INFO - 🔍 动态源: false
2024-01-01 12:00:01 - INFO - ====================================================================================================
```

### 基于示例的开发

```python
import asyncio
from src.api import BilibiliAPI
from src.utils.config import get_config_value
from src.utils.logger import get_logger

logger = get_logger("my_app")

async def monitor_dynamics():
    """监控用户动态"""
    sessdata = get_config_value('api.sessdata')
    uid = get_config_value('api.uid')

    async with BilibiliAPI(cookies={"SESSDATA": sessdata}) as api:
        # 获取最新的动态
        response = await api.dynamic.get_dynamic_list(host_mid=uid)
        dynamics = response.get("items", [])

        for dynamic in dynamics:
            logger.info(f"新动态: {dynamic['id_str']}")

            # 处理不同类型的动态
            major = dynamic["modules"]["module_dynamic"]["major"]
            if major["type"] == "MAJOR_TYPE_OPUS":
                content = major["opus"]["summary"]["text"]
                logger.info(f"图文动态: {content[:50]}...")

            # 在这里添加你的业务逻辑

if __name__ == "__main__":
    asyncio.run(monitor_dynamics())
```

## 错误处理与调试

### 常见错误

```python
try:
    async with BilibiliAPI(cookies={"SESSDATA": "invalid"}) as api:
        dynamics = await api.dynamic.get_dynamic_list(host_mid=123456)
except ValueError as e:
    print(f"配置错误: {e}")
except aiohttp.ClientError as e:
    print(f"网络错误: {e}")
except Exception as e:
    print(f"未知错误: {e}")
```

### 调试技巧

1. **启用详细日志**
   ```python
   from src.utils.config import set_config_value
   set_config_value("logging.level", "DEBUG")
   ```

2. **检查API响应**
   ```python
   response = await api.dynamic.get_dynamic_list(host_mid=123456)
   print(f"响应结构: {list(response.keys())}")
   ```

3. **使用测试模式**
   ```python
   # example.py 可以修改用于测试特定功能
   ```

## 项目架构

### 设计原则

- **异步优先**: 全程基于 `asyncio` 和 `aiohttp`
- **类型安全**: 完整的类型提示和 TypedDict 定义
- **模块化**: 按功能模块独立，支持按需加载
- **配置化**: 支持灵活的配置管理

### 核心组件

1. **BilibiliClient** - 底层HTTP客户端
2. **BaseAPI** - API基类，提供通用方法
3. **功能模块** - comment, dynamic, message 等
4. **配置系统** - TOML配置管理
5. **日志系统** - 结构化日志输出

这个API客户端专为麦麦机器人设计，提供了稳定、高效的bilibili账号能力支持。
