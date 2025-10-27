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

### 获取动态列表

```python
# 获取用户动态列表（推荐）
dynamics = await api.dynamic.get_dynamic_list(host_mid=123456)

# 带分页的动态列表
dynamics = await api.dynamic.get_dynamic_list(
    host_mid=123456,
    offset="123456789",  # 分页偏移量
    type_="all"  # 动态类型过滤: "all"/"video"/"pgc"/"article"
)

# 检测新动态数量
update_info = await api.dynamic.check_new_dynamics(
    update_baseline="123456789"  # 上次获取的update_baseline
)
```

### 动态数据结构说明

动态API返回完整的结构化数据，支持完善的类型提示：

```python
from src.api.modules.dynamic.types import (
    DynamicItem, DynamicModules, MajorType, DynamicType
)

# 获取动态列表
response = await api.dynamic.get_dynamic_list(host_mid=123456)
dynamics: List[DynamicItem] = response["items"]

for dynamic in dynamics:
    # 动态基本信息
    dynamic_id = dynamic["id_str"]
    dynamic_type = dynamic["type"]  # 如 "DYNAMIC_TYPE_DRAW"
    is_visible = dynamic["visible"]

    # 模块化数据
    modules: DynamicModules = dynamic["modules"]

    # 作者信息
    author = modules["module_author"]
    author_name = author["name"]
    author_face = author["face"]

    # 动态内容
    dynamic_content = modules["module_dynamic"]
    major = dynamic_content["major"]

    # 根据主体类型处理不同内容
    if major["type"] == MajorType.OPUS:  # 图文动态（新版）
        opus = major["opus"]
        title = opus.get("title")
        summary = opus["summary"]
        content = summary["text"]
        pics = opus.get("pics", [])

    elif major["type"] == MajorType.ARCHIVE:  # 视频动态
        archive = major["archive"]
        video_title = archive["title"]
        bvid = archive["bvid"]
        cover = archive["cover"]

    # 统计信息
    stats = modules["module_stat"]
    like_count = stats["like"]["count"]
    comment_count = stats["comment"]["count"]
    forward_count = stats["forward"]["count"]

    # 附加内容（可选）
    additional = dynamic_content.get("additional")
    if additional:
        if additional.get("type") == "ADDITIONAL_TYPE_GOODS":
            goods = additional.get("goods", {})
            # 处理商品信息
        elif additional.get("type") == "ADDITIONAL_TYPE_VOTE":
            vote = additional.get("vote", {})
            # 处理投票信息

    # 话题信息（可选）
    topic = dynamic_content.get("topic")
    if topic:
        topic_name = topic["name"]
        topic_url = topic["jump_url"]
```

### 高级类型使用

```python
from typing import List
from src.api.modules.dynamic.types import (
    DynamicItem, DynamicListResponse, MajorOpus, MajorArchive
)

# 类型安全的API调用
response: DynamicListResponse = await api.dynamic.get_dynamic_list(host_mid=123456)
dynamics: List[DynamicItem] = response["items"]

# 类型安全的动态处理
def process_opus_dynamic(opus: MajorOpus) -> str:
    """处理图文动态"""
    summary = opus["summary"]
    content = summary["text"]
    title = opus.get("title", "无标题")
    return f"{title}: {content}"

def process_video_dynamic(archive: MajorArchive) -> str:
    """处理视频动态"""
    return f"视频: {archive['title']} (BV: {archive['bvid']})"

# 在循环中使用
for dynamic in dynamics:
    major = dynamic["modules"]["module_dynamic"]["major"]
    major_type = major["type"]

    if major_type == MajorType.OPUS:
        result = process_opus_dynamic(major["opus"])
    elif major_type == MajorType.ARCHIVE:
        result = process_video_dynamic(major["archive"])
    else:
        result = f"其他类型: {major_type}"

    print(result)
```

### 动态类型枚举

```python
from src.api.modules.dynamic.types import DynamicType, MajorType

# 动态类型
print(DynamicType.DRAW)    # "DYNAMIC_TYPE_DRAW" - 图文动态
print(DynamicType.AV)      # "DYNAMIC_TYPE_AV" - 视频动态
print(DynamicType.ARTICLE) # "DYNAMIC_TYPE_ARTICLE" - 专栏动态
print(DynamicType.FORWARD) # "DYNAMIC_TYPE_FORWARD" - 转发动态

# 动态主体类型
print(MajorType.OPUS)      # "MAJOR_TYPE_OPUS" - 图文动态（新版）
print(MajorType.ARCHIVE)   # "MAJOR_TYPE_ARCHIVE" - 视频信息
print(MajorType.ARTICLE)   # "MAJOR_TYPE_ARTICLE" - 专栏类型
print(MajorType.LIVE)      # "MAJOR_TYPE_LIVE" - 直播信息
```

### API参数说明

⚠️ **重要**: 实际API响应结构与API文档可能存在差异

```python
# 完整参数（推荐）
dynamics = await api.dynamic.get_dynamic_list(
    host_mid=123456,           # 用户ID（必需）
    platform="web",            # 平台（必需）
    features="itemOpusStyle,listOnlyfans,opusBigCover,onlyfansVote,decorationCard,onlyfansAssetsV2,forwardListHidden,ugcDelete",
    web_location="333.1365",   # 网页位置标识
    type_="all",               # 动态类型过滤
    offset=None                # 分页偏移量
)

# 简化调用（内部会自动添加完整参数）
dynamics = await api.dynamic.get_dynamic_list(host_mid=123456)
```

**参数差异说明**:
- 使用完整参数时，图文动态返回 `MAJOR_TYPE_OPUS` 结构
- 使用简化参数可能返回不同的响应格式
- 建议始终使用推荐的完整参数调用方式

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

## ⚠️ 重要说明

### 动态API结构更新

**b站动态API在2024年进行了重大更新**，实际响应结构与API文档可能存在差异：

- 图文动态 (`DYNAMIC_TYPE_DRAW`) 现在使用 `MAJOR_TYPE_OPUS` 结构而不是 `MAJOR_TYPE_DRAW`
- 需要使用完整的新版参数才能获取正确的响应格式
- 建议使用项目提供的封装方法，而不是直接调用API

### 类型系统

项目提供了完整的TypedDict类型定义，支持：
- 所有动态类型和主体类型的类型提示
- 完整的API响应结构定义
- 向后兼容的类型系统

## 注意事项

1. 需要登录的操作（如点赞、评论、删除）需要提供有效的Cookie
2. 评论内容有长度限制，建议控制在合适范围内
3. API调用频率应适当控制，避免被限制
4. 置顶评论等管理员操作需要相应权限
5. 直播相关功能需要直播间处于开播状态
6. **动态API**: 建议使用完整参数调用，确保获取正确的响应格式

## 架构特点

- **模块化设计**: 支持按需加载API模块，避免加载不需要的功能
- **分层架构**: 每个模块按功能进一步拆分为子模块，提高代码组织性
- **多base_url支持**: 支持为不同模块设置不同的基础URL
- **异步支持**: 基于aiohttp的全异步实现
- **完整的类型系统**: 基于TypedDict的类型安全，支持完整的API响应结构定义
- **动态类型支持**: 专门为b站动态API设计的完整类型系统，支持所有动态类型和主体类型
- **易于扩展**: 插件式的模块注册机制

## 总结

这个bilibili API客户端提供了完整的异步API支持，采用模块化设计，支持按需加载和自定义配置。通过简单的接口，你可以轻松访问bilibili的各种功能，包括评论、视频、用户和直播等。

扩展新功能也非常简单，只需按照教程添加新的模块即可。
