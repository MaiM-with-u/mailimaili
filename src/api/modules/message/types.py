"""
bilibili通知消息API返回值类型定义
提供通知消息相关API的统一类型定义
"""

from typing import Dict, List, Optional, Any, Union, TypedDict


# 未读消息数相关类型定义

class UnreadCountData(TypedDict, total=False):
    """未读消息数数据"""
    at: int  # 未读at数（旧）
    chat: int  # 仅旧接口，作用尚不明确
    coin: int  # 未读投币数
    danmu: int  # 未读弹幕数
    favorite: int  # 未读收藏数
    like: int  # 未读点赞数（旧）
    recv_like: int  # 未读收到喜欢数（新）
    recv_reply: int  # 未读回复与@数（新）即 reply 与 at 的值之和
    reply: int  # 未读回复数（旧）
    sys_msg: int  # 未读系统通知数
    sys_msg_style: int  # 仅新接口，作用尚不明确
    up: int  # 未读UP主助手信息数


class UnreadCountResponse(TypedDict, total=False):
    """未读消息数响应"""
    code: int  # 返回值，0：成功，-101：账号未登录
    message: str  # 错误信息，默认为0
    ttl: int  # 默认为1
    data: UnreadCountData


# 回复消息相关类型定义

class ReplyUser(TypedDict, total=False):
    """回复者用户信息"""
    mid: int  # 用户mid
    fans: int  # 粉丝数，固定为0，可能不返回实际数据
    nickname: str  # 用户昵称
    avatar: str  # 头像URL
    mid_link: str  # 用户主页链接，固定为空字符串
    follow: bool  # 是否关注该用户，false表示未关注


class ReplyAtDetail(TypedDict, total=False):
    """被@的用户信息"""
    mid: int  # 用户mid
    fans: int  # 粉丝数，固定为0
    nickname: str  # 用户昵称
    avatar: str  # 头像URL
    mid_link: str  # 用户主页链接，固定为空字符串
    follow: bool  # 是否关注该用户，false表示未关注


class ReplyItem(TypedDict, total=False):
    """回复消息详情"""
    subject_id: int  # 主体id
    root_id: int  # 根评论id，最顶层的评论ID
    source_id: int  # 源评论id，直接回复的评论ID
    target_id: int  # 目标评论id，被回复的评论ID
    type: str  # 通知类型，固定为"reply"（回复类型）
    business_id: int  # 业务类型id，1=视频评论，11=动态评论
    business: str  # 业务名称，"评论"或"视频"
    title: str  # 通知标题，摘要文本
    desc: str  # 描述，固定为空字符串
    image: str  # 图片URL，固定为空字符串
    uri: str  # 跳转链接，web端跳转链接
    native_uri: str  # 客户端跳转链接，客户端专用跳转链接
    detail_title: str  # 详细标题，固定为空字符串
    root_reply_content: str  # 根评论内容，最顶层评论的文本内容
    source_content: str  # 源评论内容，直接回复的评论内容
    target_reply_content: str  # 目标评论内容，被回复的评论内容
    at_details: List[ReplyAtDetail]  # @的用户列表
    topic_details: List[Any]  # 话题详情，固定为空数组
    hide_reply_button: bool  # 是否隐藏回复按钮
    hide_like_button: bool  # 是否隐藏点赞按钮
    like_state: int  # 点赞状态，0=未点赞
    danmu: Optional[Any]  # 弹幕信息，固定为null
    message: str  # 消息内容，固定为空字符串


class ReplyNotification(TypedDict, total=False):
    """回复通知条目"""
    id: int  # 通知id
    user: ReplyUser  # 回复者用户信息
    item: ReplyItem  # 通知详情
    counts: int  # 通知计数，固定为1，表示单条通知
    is_multi: int  # 是否多回复，固定为0，表示单条回复
    reply_time: int  # unix时间戳，回复时间


class ReplyCursor(TypedDict, total=False):
    """回复消息游标"""
    is_end: bool  # 是否结束，false表示还有更多数据
    id: int  # 通知id，最后（旧）一条通知的id，用作下次查询的起始id
    time: int  # unix时间戳，最后一条通知的时间


class ReplyListData(TypedDict, total=False):
    """回复消息列表数据"""
    cursor: ReplyCursor  # 光标，下一次查询的指针
    items: List[ReplyNotification]  # 通知列表，数组，每个元素代表一条回复通知
    last_view_at: int  # unix时间戳，上次查看的时间


class ReplyListResponse(TypedDict, total=False):
    """回复消息列表响应"""
    code: int  # 返回值，0：成功，-101：账号未登录
    message: str  # 错误信息，默认为0
    ttl: int  # 默认为1
    data: ReplyListData


# 通知消息API的通用响应类型
MessageAPIResponse = Union[
    UnreadCountResponse,
    ReplyListResponse,
    Dict[str, Any]  # 保留兼容性
]


# URL参数类型定义

class UnreadCountParams(TypedDict, total=False):
    """未读消息数请求参数"""
    build: int  # 客户端内部版本号，非必要，默认为0
    mobi_app: str  # 平台标识，非必要，可为"web"等


class ReplyListParams(TypedDict, total=False):
    """回复消息列表请求参数"""
    build: int  # 客户端内部版本号，非必要，默认为0
    mobi_app: str  # 平台标识，非必要，可为"web"等
    id: int  # 起始id，非必要，详情见返回
    reply_time: int  # 起始时间，非必要，详情见返回
    platform: str  # 平台标识，非必要，可为"web"等
    web_location: str  # 暂时不知道是啥，非必要
