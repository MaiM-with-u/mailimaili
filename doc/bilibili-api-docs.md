# bilibili API使用指南

本项目提供了bilibili API接口，基于模块化设计，支持按需加载不同的功能模块。

## 安装依赖

```bash
pip install -e .
```

## 架构特点

- **模块化设计**: 支持按需加载API模块，避免加载不需要的功能
- **分层架构**: 每个模块按功能进一步拆分为子模块，提高代码组织性
- **多base_url支持**: 支持为不同模块设置不同的基础URL
- **异步支持**: 基于aiohttp的全异步实现
- **类型安全**: 完整的类型注解
- **易于扩展**: 插件式的模块注册机制

## 可用模块

每个模块都按功能进一步拆分为子模块，提高代码的可维护性：

### comment 模块
- `list`: 评论列表获取、回复等
- `actions`: 点赞、回复、删除等操作

### video 模块
- `info`: 视频基本信息、统计、标签等
- `player`: 视频播放地址、弹幕、字幕等
- `actions`: 点赞、投币、收藏、分享等操作

### user 模块
- `info`: 用户基本信息、统计、等级等
- `content`: 用户投稿内容（视频、音频、动态）
- `relations`: 关注、粉丝等社交关系
- `favorites`: 收藏夹管理

### live 模块
- `info`: 直播间信息、播放信息、状态等
- `interaction`: 弹幕、礼物、粉丝勋章等互动
- `discovery`: 直播推荐、分区、发现等

## 基本使用

### 1. 统一API接口（推荐）

```python
from src.api import BilibiliAPI
import asyncio

async def main():
    # 创建API实例，自动加载所有模块
    async with BilibiliAPI(cookies={"SESSDATA": "your_session"}) as api:
        # 获取视频信息
        video_info = await api.video.get_video_info(bvid="BV1xx411x7xD")
        print(f"视频标题: {video_info['data']['title']}")

        # 获取视频评论
        comments = await api.comment.get_video_comments("BV1xx411x7xD")
        print(f"评论数量: {len(comments.get('replies', []))}")

        # 获取用户信息
        user_info = await api.user.get_user_info(123456)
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

## API接口说明

### CommentAPI (评论模块)

评论列表相关功能：
- `get_comments(oid, type_, sort, page, nohot, ps)`: 获取评论列表
- `get_video_comments(avid, sort, page, nohot, ps)`: 获取视频评论
- `get_dynamic_comments(dynamic_id, sort, page, nohot, ps)`: 获取动态评论
- `get_replies(oid, root, type_, page, ps)`: 获取评论回复
- `get_comment_detail(oid, root, type_)`: 获取单条评论详情
- `get_all_comments(oid, type_, sort, max_pages, ps)`: 获取所有评论（自动分页）

评论操作功能：
- `like_comment(oid, rpid, type_)`: 点赞评论
- `unlike_comment(oid, rpid, type_)`: 取消点赞
- `add_comment(oid, message, type_, root, parent, plat)`: 添加评论
- `reply_comment(oid, message, root, parent, type_, plat)`: 回复评论
- `delete_comment(oid, rpid, type_)`: 删除评论
- `report_comment(oid, rpid, reason, content, type_)`: 举报评论
- `top_comment(oid, rpid, type_)`: 置顶评论
- `untop_comment(oid, rpid, type_)`: 取消置顶

### VideoAPI (视频模块)

视频信息相关：
- `get_video_info(aid, bvid)`: 获取视频基本信息
- `get_video_stat(aid, bvid)`: 获取视频统计信息
- `get_video_tags(aid)`: 获取视频标签
- `get_related_videos(aid, bvid)`: 获取相关视频
- `get_video_pages(aid, bvid)`: 获取视频分P信息

视频播放相关：
- `get_video_playurl(avid, cid, qn, fnval, fnver, fourk)`: 获取视频播放地址
- `get_video_danmaku(oid, segment_index)`: 获取视频弹幕
- `get_video_subtitle(aid, cid)`: 获取视频字幕
- `get_video_online(aid, cid)`: 获取视频在线人数

视频操作相关：
- `like_video(aid, like)`: 点赞/取消点赞视频
- `coin_video(aid, multiply, select_like)`: 投币视频
- `favorite_video(aid, fid, action)`: 收藏/取消收藏视频
- `share_video(aid)`: 分享视频
- `triple_video(aid)`: 一键三连

### UserAPI (用户模块)

用户信息相关：
- `get_user_info(mid)`: 获取用户信息
- `get_user_stat(mid)`: 获取用户统计信息
- `get_user_level()`: 获取用户等级信息
- `get_user_coins()`: 获取用户硬币数
- `get_user_wallet()`: 获取用户B币钱包信息

用户内容相关：
- `get_user_videos(mid, ps, pn, tid, keyword, order)`: 获取用户投稿视频
- `get_user_audios(mid, ps, pn)`: 获取用户投稿音频
- `get_user_dynamic(mid, offset, need_top)`: 获取用户动态

用户关系相关：
- `get_followers(mid, ps, pn)`: 获取用户粉丝列表
- `get_followings(mid, ps, pn, order, order_type)`: 获取用户关注列表
- `follow_user(mid, action)`: 关注/取消关注用户

收藏相关：
- `get_user_favorites(mid, ps, pn)`: 获取用户收藏夹列表
- `get_favorite_detail(fid, ps, pn, keyword)`: 获取收藏夹详情

### LiveAPI (直播模块)

直播间信息相关：
- `get_room_info(room_id)`: 获取直播间信息
- `get_room_detail(room_id)`: 获取直播间详细信息
- `get_room_play_info(room_id, qn, platform, protocol, format, codec)`: 获取直播间播放信息
- `get_live_status(room_id)`: 获取直播状态

弹幕和礼物相关：
- `get_danmaku_config(room_id)`: 获取弹幕配置
- `send_danmaku(room_id, msg, color, fontsize, mode, bubble)`: 发送弹幕
- `get_gift_config()`: 获取礼物配置
- `get_room_gift_list(room_id, area_parent_id, area_id)`: 获取直播间礼物列表
- `send_gift(room_id, uid, gift_id, gift_num, coin_type, biz_id)`: 发送礼物

粉丝相关：
- `get_user_medal(uid)`: 获取用户粉丝勋章
- `wear_medal(medal_id)`: 佩戴粉丝勋章
- `follow_live_room(room_id, follow)`: 关注/取消关注直播间

直播列表相关：
- `get_live_recommend(page, page_size)`: 获取直播推荐
- `get_live_areas()`: 获取直播分区
- `get_area_rooms(area_id, parent_area_id, page, page_size)`: 获取分区直播间

## 参数说明

### 评论类型 (type_)
- `1`: 视频评论
- `11`: 动态评论
- `17`: 活动评论
- `12`: 专栏评论

### 排序方式 (sort)
- `0`: 按时间倒序
- `1`: 按点赞数倒序
- `2`: 按回复数倒序

### 操作类型 (action)
- `0`: 取消操作
- `1`: 点赞
- `2`: 点踩
- `3`: 取消点赞
- `4`: 取消点踩

### 视频质量 (qn)
- `16`: 360P
- `32`: 480P
- `64`: 720P
- `80`: 1080P
- `112`: 1080P+
- `116`: 1080P60
- `120`: 4K

## 注意事项

1. 需要登录的操作（如点赞、评论、删除）需要提供有效的Cookie
2. 评论内容有长度限制，建议控制在合适范围内
3. API调用频率应适当控制，避免被限制
4. 置顶评论等管理员操作需要相应权限
5. 直播相关功能需要直播间处于开播状态

## 错误处理

```python
try:
    comments = await api.comment.get_video_comments("BV1xx411x7xD")
except ValueError as e:
    print(f"API错误: {e}")
except aiohttp.ClientError as e:
    print(f"网络错误: {e}")
```

## 架构设计理念

### 组合写法的作用

每个模块的`api.py`文件使用了多重继承的组合写法：

```python
class CommentAPI(CommentListAPI, CommentActionsAPI):
    """
    完整的评论API
    组合了评论列表获取和评论操作的所有功能
    """
    pass
```

**设计目的：**
- **统一接口**: 用户只需通过一个API实例就能访问所有相关功能
- **代码复用**: 避免重复编写通用逻辑
- **职责分离**: 内部仍按功能拆分，但对外提供统一入口
- **扩展性**: 新功能可以通过继承现有类来扩展

### 多base_url支持

当需要为不同模块使用不同API服务器时：

```python
# 方式1: 初始化时指定
api = BilibiliAPI(modules=['comment'])

# 方式2: 动态加载时指定
api.load_module('video', base_url='https://custom-api.example.com')
```

**应用场景：**
- 负载均衡：将不同模块分发到不同服务器
- API版本控制：不同模块使用不同版本的API
- 第三方集成：某些功能使用外部API服务
- 测试环境：不同模块连接不同的测试环境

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

## 参数说明

### 评论类型 (type_)
- `1`: 视频评论
- `11`: 动态评论
- `17`: 活动评论
- `12`: 专栏评论

### 排序方式 (sort)
- `0`: 按时间倒序
- `1`: 按点赞数倒序
- `2`: 按回复数倒序

### 操作类型 (action)
- `0`: 取消操作
- `1`: 点赞
- `2`: 点踩
- `3`: 取消点赞
- `4`: 取消点踩

## 注意事项

1. 需要登录的操作（如点赞、评论、删除）需要提供有效的Cookie
2. 评论内容有长度限制，建议控制在合适范围内
3. API调用频率应适当控制，避免被限制
4. 置顶评论等管理员操作需要相应权限

## 错误处理

```python
try:
    comments = await comment_api.get_video_comments("BV1xx411x7xD")
except ValueError as e:
    print(f"API错误: {e}")
except aiohttp.ClientError as e:
    print(f"网络错误: {e}")
```
