# bilibili API 使用指南

一个现代化的 bilibili API 客户端，支持评论、视频、用户、直播等功能的异步操作。

## 安装

```bash
# 克隆项目
git clone <repository-url>
cd mailimaili

# 安装项目及其依赖
uv sync
```

## 配置

在使用 API 之前，需要配置 bilibili 的认证信息。项目使用 TOML 配置文件来管理这些设置。

### 创建配置文件

项目提供了配置文件模板。请复制 `config-template.toml` 为 `config.toml` 并填写 bilibili API 配置：

```bash
cp config-template.toml config.toml
```

然后编辑 `config.toml` 文件中的 `[api]` 部分：

```toml
[api]
uid = 123456  # 你的 bilibili 用户 ID
sessdata = "your_sessdata_here"  # 从 Cookie 中获取的 SESSDATA（必需）
csrf = "your_csrf_here"  # 从 Cookie 中获取的 bili_jct (CSRF token，预留配置，暂时未使用)
```

### 获取配置信息

1. **uid**: 访问 bilibili 个人主页，URL 中的数字即为 uid
2. **SESSDATA**: 在浏览器开发者工具中查看 Cookie，找到 `SESSDATA` 字段的值（必需）
3. **csrf**: 在浏览器开发者工具中查看 Cookie，找到 `bili_jct` 字段的值（预留配置，暂时未使用，可选）

### 配置加载

项目使用 `tomlkit` 库来解析配置文件。你可以在代码中这样加载配置：

```python
import tomlkit
from pathlib import Path

def load_config():
    config_path = Path("config.toml")
    if not config_path.exists():
        raise FileNotFoundError("请先复制 config-template.toml 为 config.toml 并填写配置信息")

    with open(config_path, 'r', encoding='utf-8') as f:
        config = tomlkit.load(f)

    return config

# 使用示例
config = load_config()
api_config = config['api']  # bilibili API 配置
mai_config = config['mai']  # 麦麦配置
```

## 快速开始

### 基础用法

```python
from src.api import BilibiliAPI
import asyncio
import tomlkit
from pathlib import Path

def load_config():
    """加载配置文件"""
    config_path = Path("config.toml")
    if not config_path.exists():
        raise FileNotFoundError("请先复制 config-template.toml 为 config.toml 并填写配置信息")

    with open(config_path, 'r', encoding='utf-8') as f:
        config = tomlkit.load(f)

    return config

async def main():
    # 加载配置
    config = load_config()
    api_config = config['api']

    # 使用配置文件中的认证信息（目前只需要 SESSDATA）
    cookies = {
        "SESSDATA": api_config['sessdata']
        # "bili_jct": api_config.get('csrf')  # CSRF token，预留配置，暂时未使用
    }

    # 自动加载所有可用模块
    async with BilibiliAPI(cookies=cookies) as api:
        # 获取视频评论
        comments = await api.comment.get_video_comments("BV1xx411x7xD")
        print(f"评论数量: {len(comments.get('replies', []))}")

        # 获取视频信息
        video_info = await api.video.get_video_info(bvid="BV1xx411x7xD")
        print(f"视频标题: {video_info['data']['title']}")

asyncio.run(main())
```

### 按需加载模块

```python
from src.api import BilibiliAPI
import tomlkit
from pathlib import Path

def load_config():
    config_path = Path("config.toml")
    with open(config_path, 'r', encoding='utf-8') as f:
        config = tomlkit.load(f)
    return config

# 加载配置
config = load_config()
api_config = config['api']
cookies = {
    "SESSDATA": api_config['sessdata']
    # "bili_jct": api_config.get('csrf')  # CSRF token，预留配置，暂时未使用
}

# 只加载需要的模块
api = BilibiliAPI(modules=['comment', 'video'], cookies=cookies)
```

### 单独使用模块

```python
from src.api import create_bilibili_client, load_module
import tomlkit
from pathlib import Path

def load_config():
    config_path = Path("config.toml")
    with open(config_path, 'r', encoding='utf-8') as f:
        config = tomlkit.load(f)
    return config

# 加载配置
config = load_config()
api_config = config['api']
cookies = {
    "SESSDATA": api_config['sessdata']
    # "bili_jct": api_config.get('csrf')  # CSRF token，预留配置，暂时未使用
}

client = create_bilibili_client(cookies=cookies)
comment_api = load_module("comment", client)
```

## 详细使用指南

### 1. 统一API接口（推荐）

```python
from src.api import BilibiliAPI
import asyncio
import tomlkit
from pathlib import Path

def load_config():
    config_path = Path("config.toml")
    with open(config_path, 'r', encoding='utf-8') as f:
        config = tomlkit.load(f)
    return config

async def main():
    # 加载配置
    config = load_config()
    api_config = config['api']
    cookies = {
        "SESSDATA": api_config['sessdata']
        # "bili_jct": api_config.get('csrf')  # CSRF token，预留配置，暂时未使用
    }

    # 创建API实例，自动加载所有模块
    async with BilibiliAPI(cookies=cookies) as api:
        # 获取视频信息
        video_info = await api.video.get_video_info(bvid="BV1xx411x7xD")
        print(f"视频标题: {video_info['data']['title']}")

        # 获取视频评论
        comments = await api.comment.get_video_comments("BV1xx411x7xD")
        print(f"评论数量: {len(comments.get('replies', []))}")

        # 获取用户信息
        user_info = await api.user.get_user_info(config['uid'])
        print(f"用户昵称: {user_info['data']['name']}")

asyncio.run(main())
```

### 2. 按需加载模块

```python
from src.api import BilibiliAPI
import asyncio

async def main():
    # 只加载需要的模块
    async with BilibiliAPI(modules=["video", "comment"]) as api:
        # 使用视频和评论功能
        video_info = await api.video.get_video_info(bvid="BV1xx411x7xD")
        comments = await api.comment.get_video_comments("BV1xx411x7xD")

asyncio.run(main())
```

### 3. 单独使用模块

```python
from src.api import create_bilibili_client, load_module
import asyncio

async def main():
    client = create_bilibili_client()

    # 加载评论模块
    comment_api = load_module("comment", client)

    async with client:
        comments = await comment_api.get_video_comments("BV1xx411x7xD")
        print(f"评论数量: {len(comments.get('replies', []))}")

asyncio.run(main())
```

### 4. 使用自定义base_url

```python
from src.api import BilibiliAPI
import asyncio

async def main():
    # 为不同模块设置不同的base_url
    api = BilibiliAPI(modules=['comment'])

    # 动态加载模块时指定自定义base_url
    api.load_module('video', base_url='https://custom-video-api.example.com')

    async with api:
        # comment模块使用默认base_url (https://api.bilibili.com)
        comments = await api.comment.get_video_comments("BV1xx411x7xD")

        # video模块使用自定义base_url
        # 注意：这只是示例，实际使用时需要确保目标API兼容
        # video_info = await api.video.get_video_info(bvid="BV1xx411x7xD")

asyncio.run(main())
```

### 5. 查看可用模块

```python
from src.api import get_available_modules

modules = get_available_modules()
print("可用模块:", modules)
# 输出: ['comment', 'video', 'user', 'live']
```

## 评论模块使用示例

```python
# 获取视频评论
comments = await api.comment.get_video_comments("BV1xx411x7xD", page=1, ps=20)

# 点赞评论
await api.comment.like_comment("123456", "789", type_=1)

# 添加评论
await api.comment.add_comment("123456", "这是一个测试评论", type_=1)

# 回复评论
await api.comment.reply_comment("123456", "回复内容", root="789", parent="789")
```

## 视频模块使用示例

```python
# 获取视频信息
video_info = await api.video.get_video_info(bvid="BV1xx411x7xD")

# 获取视频播放地址
play_info = await api.video.get_video_playurl(avid="123456", cid="789")

# 点赞视频
await api.video.like_video("123456", like=True)

# 投币视频
await api.video.coin_video("123456", multiply=1)
```

## 用户模块使用示例

```python
# 获取用户信息
user_info = await api.user.get_user_info(123456)

# 获取用户投稿视频
videos = await api.user.get_user_videos(123456, ps=20, pn=1)

# 关注用户
await api.user.follow_user(123456, action=True)
```

## 直播模块使用示例

```python
# 获取直播间信息
room_info = await api.live.get_room_info(123456)

# 发送弹幕
await api.live.send_danmaku(123456, "测试弹幕")

# 获取直播推荐
recommend = await api.live.get_live_recommend(page=1, page_size=10)
```

## 动态模块使用示例

```python
# 发表纯文本动态
text_result = await api.dynamic.publish_text_dynamic("这是我的第一条动态")

# 发表图片动态
image_result = await api.dynamic.publish_image_dynamic(
    content="分享一张图片",
    images=["https://example.com/image1.jpg"]
)

# 发表视频动态（分享视频）
video_result = await api.dynamic.publish_video_dynamic(
    content="分享一个有趣的视频",
    video_aid="BV1xx411x7xD"
)

# 转发动态
repost_result = await api.dynamic.repost_dynamic(
    dynamic_id="123456789",
    content="转发这条动态"
)

# 获取动态列表
dynamics = await api.dynamic.get_dynamic_list(uid=123456)

# 获取推荐动态
recommend_dynamics = await api.dynamic.get_recommended_dynamics()

# 点赞动态
like_result = await api.dynamic.like_dynamic("123456789", up=True)

# 删除动态
delete_result = await api.dynamic.delete_dynamic("123456789")
```

## 错误处理

```python
try:
    comments = await api.comment.get_video_comments("BV1xx411x7xD")
except ValueError as e:
    print(f"API错误: {e}")
except aiohttp.ClientError as e:
    print(f"网络错误: {e}")
```

## 自定义base_url

```python
# 为不同模块设置不同的API服务器
api = BilibiliAPI(modules=['comment'])

# 动态加载时指定base_url
api.load_module('video', base_url='https://custom-video-api.example.com')
```

## 扩展开发

### 添加新模块

1. 在`src/api/modules/`下创建新的模块目录
2. 按功能拆分多个子模块文件
3. 在`api.py`中组合所有子模块
4. 注册模块

```python
# 1. 创建子模块 (例如: info.py, actions.py)
from ...base import BaseAPI

class NewFeatureInfoAPI(BaseAPI):
    async def get_info(self):
        return await self._get("/info")

class NewFeatureActionsAPI(BaseAPI):
    async def do_action(self):
        return await self._post("/action")

# 2. 在api.py中组合
from .info import NewFeatureInfoAPI
from .actions import NewFeatureActionsAPI
from ...base import APIModule, register_module

class NewFeatureAPI(NewFeatureInfoAPI, NewFeatureActionsAPI):
    """组合所有功能的完整API"""
    pass

class NewFeatureModule(APIModule):
    @property
    def name(self) -> str:
        return "new_feature"

    def get_api_class(self):
        return NewFeatureAPI

register_module(NewFeatureModule())
```

### 支持自定义base_url

在子模块中可以根据需要使用不同的base_url：

```python
class ExternalAPI(BaseAPI):
    def __init__(self, client, base_url=None):
        # 使用自定义base_url或默认值
        super().__init__(client, base_url or "https://external-api.example.com")
```

## 注意事项

1. 需要登录的操作（如点赞、评论、删除）需要提供有效的Cookie
2. 评论内容有长度限制，建议控制在合适范围内
3. API调用频率应适当控制，避免被限制
4. 置顶评论等管理员操作需要相应权限
5. 直播相关功能需要直播间处于开播状态

## 架构特点

- **模块化设计**: 支持按需加载API模块，避免加载不需要的功能
- **分层架构**: 每个模块按功能进一步拆分为子模块，提高代码组织性
- **多base_url支持**: 支持为不同模块设置不同的基础URL
- **异步支持**: 基于aiohttp的全异步实现
- **类型安全**: 完整的类型注解
- **易于扩展**: 插件式的模块注册机制

## 总结

这个bilibili API客户端提供了完整的异步API支持，采用模块化设计，支持按需加载和自定义配置。通过简单的接口，你可以轻松访问bilibili的各种功能，包括评论、视频、用户和直播等。

扩展新功能也非常简单，只需按照教程添加新的模块即可。
