"""
bilibili动态API返回值类型定义
提供动态相关API的统一类型定义
"""

from typing import Dict, List, Optional, Any, Union, TypedDict


# 基础类型定义
class AvatarLayer(TypedDict, total=False):
    """头像层"""
    general_spec: Dict[str, Any]
    layer_config: Dict[str, Any]
    resource: Dict[str, Any]
    visible: bool


class AvatarSpec(TypedDict, total=False):
    """头像规格"""
    container_size: Dict[str, float]
    fallback_layers: Dict[str, Any]
    layers: List[AvatarLayer]


class OfficialVerify(TypedDict, total=False):
    """官方认证"""
    desc: str
    icon: Dict[str, str]
    type: int


class Pendant(TypedDict, total=False):
    """挂件"""
    expire: int
    image: str
    image_enhance: str
    image_enhance_frame: str
    name: str
    pid: int


class VIP(TypedDict, total=False):
    """VIP信息"""
    avatar_subscript: int
    avatar_subscript_url: str
    due_date: int
    label: Dict[str, Any]
    nickname_color: str
    status: int
    theme_type: int
    type: int


class ModuleAuthor(TypedDict, total=False):
    """UP主信息模块"""
    avatar: AvatarSpec
    face: str
    following: Optional[bool]
    jump_url: str
    label: str
    mid: int
    name: str
    official_verify: OfficialVerify
    pendant: Pendant
    pub_time: str
    pub_ts: int
    type: str
    vip: VIP


class StatItem(TypedDict, total=False):
    """统计项"""
    count: int
    forbidden: bool


class LikeStat(TypedDict, total=False):
    """点赞统计"""
    count: int
    forbidden: bool
    status: bool


class ModuleStat(TypedDict, total=False):
    """动态统计数据模块"""
    comment: StatItem
    forward: StatItem
    like: LikeStat


class ThreePointItem(TypedDict, total=False):
    """三点菜单项"""
    label: str
    type: str


class ModuleMore(TypedDict, total=False):
    """动态右上角三点菜单模块"""
    three_point_items: List[ThreePointItem]


class RichTextNode(TypedDict, total=False):
    """富文本节点"""
    type: str
    text: str
    emoji: Dict[str, Any]
    jump_url: str
    orig_text: str
    rid: str


class ModuleDynamicDesc(TypedDict, total=False):
    """动态文字内容"""
    rich_text_nodes: List[RichTextNode]
    text: str


class Badge(TypedDict, total=False):
    """徽章"""
    bg_color: str
    color: str
    icon_url: Optional[str]
    text: str


class ArchiveStat(TypedDict, total=False):
    """视频统计"""
    danmaku: str
    play: str


class MajorArchive(TypedDict, total=False):
    """视频信息主体"""
    aid: str
    badge: Badge
    bvid: str
    cover: str
    desc: str
    disable_preview: int
    duration_text: str
    jump_url: str
    stat: ArchiveStat
    title: str
    type: int


class DrawItem(TypedDict, total=False):
    """图文动态项"""
    height: int
    width: int
    size: int
    src: str
    tags: List[str]


class MajorDraw(TypedDict, total=False):
    """带图动态主体"""
    id: int
    items: List[DrawItem]


class OpusSummary(TypedDict, total=False):
    """图文动态内容摘要"""
    rich_text_nodes: List[RichTextNode]
    text: str


class MajorOpus(TypedDict, total=False):
    """图文动态主体"""
    fold_action: List[str]
    jump_url: str
    pics: List[Dict[str, Any]]
    summary: OpusSummary
    title: Optional[str]


class MajorCommon(TypedDict, total=False):
    """一般类型主体"""
    badge: Badge
    button: Dict[str, Any]
    cover: str
    desc: str
    id: str
    jump_url: str
    sketch: Dict[str, Any]
    style: int
    title: str


class MajorArticle(TypedDict, total=False):
    """专栏类型主体"""
    covers: List[str]
    desc: str
    id: int
    jump_url: str
    label: str
    title: str


class MajorUGCSeason(TypedDict, total=False):
    """合集信息主体"""
    aid: str
    badge: Badge
    cover: str
    desc: str
    disable_preview: int
    duration_text: str
    id: int
    is_ogv_season: bool
    jump_url: str
    season_id: int
    stat: ArchiveStat
    title: str
    type: int


class MajorPGC(TypedDict, total=False):
    """剧集信息主体"""
    badge: Badge
    cover: str
    desc: str
    episode_id: int
    jump_url: str
    season_id: int
    stat: ArchiveStat
    sub_type: int
    title: str
    type: int


class MajorLiveRcmd(TypedDict, total=False):
    """直播推荐主体"""
    content: str


class MajorCourses(TypedDict, total=False):
    """课程信息主体"""
    badge: Badge
    button: Dict[str, Any]
    cover: str
    desc: str
    id: int
    jump_url: str
    sub_title: str
    title: str


class MajorMusic(TypedDict, total=False):
    """音频信息主体"""
    cover: str
    id: int
    jump_url: str
    label: str
    title: str


class MajorLive(TypedDict, total=False):
    """直播主体"""
    badge: Badge
    cover: str
    desc_first: str
    desc_second: str
    id: int
    jump_url: str
    live_state: int
    reserve_type: int
    title: str


class MajorUpowerCommon(TypedDict, total=False):
    """充电相关主体"""
    background: Dict[str, Any]
    button: Dict[str, Any]
    icon: Dict[str, Any]
    title: str


class MajorNone(TypedDict, total=False):
    """动态失效主体"""
    tips: str


class ModuleDynamicMajor(TypedDict, total=False):
    """动态主体对象"""
    type: str
    ugc_season: MajorUGCSeason
    article: MajorArticle
    draw: MajorDraw
    archive: MajorArchive
    live_rcmd: MajorLiveRcmd
    common: MajorCommon
    pgc: MajorPGC
    courses: MajorCourses
    music: MajorMusic
    opus: MajorOpus
    live: MajorLive
    none: MajorNone
    upower_common: MajorUpowerCommon


class AdditionalButton(TypedDict, total=False):
    """附加内容按钮"""
    jump_style: Dict[str, str]
    jump_url: str
    type: int
    check: Dict[str, str]
    status: int
    uncheck: Dict[str, str]


class AdditionalCommon(TypedDict, total=False):
    """一般类型附加内容"""
    button: AdditionalButton
    cover: str
    desc1: str
    desc2: str
    head_text: str
    id_str: str
    jump_url: str
    style: int
    sub_type: str
    title: str


class AdditionalGoodsItem(TypedDict, total=False):
    """商品项"""
    cover: str
    id: int
    jump_url: str
    name: str
    price: str


class AdditionalGoods(TypedDict, total=False):
    """商品附加内容"""
    items: List[AdditionalGoodsItem]


class AdditionalReserveDesc(TypedDict, total=False):
    """预约描述"""
    text: str
    visible: bool


class AdditionalReserve(TypedDict, total=False):
    """预约信息附加内容"""
    button: AdditionalButton
    desc1: AdditionalReserveDesc
    desc2: AdditionalReserveDesc
    desc3: Optional[AdditionalReserveDesc]
    jump_url: str
    reserve_total: int
    rid: int
    state: int
    stype: int
    title: str
    up_mid: int


class AdditionalVoteOption(TypedDict, total=False):
    """投票选项"""
    desc: str
    idx: int
    title: str


class AdditionalVote(TypedDict, total=False):
    """投票信息附加内容"""
    choice_cnt: int
    default_share: int
    desc: str
    end_time: int
    join_num: int
    options: List[AdditionalVoteOption]
    status: int
    title: str
    uid: int


class AdditionalUGC(TypedDict, total=False):
    """视频信息附加内容"""
    cover: str
    desc: str
    duration: str
    head_text: str
    id_str: str
    jump_url: str
    title: str


class AdditionalMatch(TypedDict, total=False):
    """比赛信息附加内容"""
    match_info: Dict[str, Any]


class AdditionalUpowerLottery(TypedDict, total=False):
    """充电专属抽奖信息附加内容"""
    lottery_info: Dict[str, Any]


class ModuleDynamicAdditional(TypedDict, total=False):
    """相关内容卡片信息"""
    type: str
    common: Optional[AdditionalCommon]
    reserve: Optional[AdditionalReserve]
    goods: Optional[AdditionalGoods]
    vote: Optional[AdditionalVote]
    ugc: Optional[AdditionalUGC]
    match: Optional[AdditionalMatch]
    upower_lottery: Optional[AdditionalUpowerLottery]


class TopicInfo(TypedDict, total=False):
    """话题信息"""
    id: int
    jump_url: str
    name: str


class ModuleDynamic(TypedDict, total=False):
    """动态内容信息模块"""
    additional: Optional[ModuleDynamicAdditional]
    desc: Optional[ModuleDynamicDesc]
    major: Optional[ModuleDynamicMajor]
    topic: Optional[TopicInfo]


class ModuleInteraction(TypedDict, total=False):
    """热度评论模块"""
    items: List[Dict[str, Any]]


class ModuleFold(TypedDict, total=False):
    """动态折叠信息模块"""
    type: str
    ids: List[str]


class ModuleDispute(TypedDict, total=False):
    """争议小黄条模块"""
    text: str
    url: str


class ModuleTag(TypedDict, total=False):
    """置顶信息模块"""
    text: str


class DynamicModules(TypedDict, total=False):
    """动态模块化数据"""
    module_author: ModuleAuthor
    module_dynamic: ModuleDynamic
    module_more: ModuleMore
    module_stat: ModuleStat
    module_interaction: Optional[ModuleInteraction]
    module_fold: Optional[ModuleFold]
    module_dispute: Optional[ModuleDispute]
    module_tag: Optional[ModuleTag]


class DynamicItem(TypedDict, total=False):
    """动态条目"""
    id_str: str  # 动态ID字符串
    type: str  # 动态类型
    modules: DynamicModules  # 模块化数据
    visible: bool  # 是否可见
    orig: Optional[Dict[str, Any]]  # 源动态（转发动态时）


class DynamicListResponse(TypedDict, total=False):
    """动态列表响应"""
    has_more: bool  # 是否有更多
    items: List[DynamicItem]  # 动态列表
    offset: Optional[int]  # 分页偏移量
    update_num: Optional[int]  # 更新数量
    update_baseline: Optional[str]  # 更新基准


class DynamicUpdateResponse(TypedDict, total=False):
    """检测新动态响应"""
    update_num: int  # 新动态数量


# 动态API的通用响应类型
DynamicAPIResponse = Union[
    DynamicListResponse,
    DynamicUpdateResponse,
    Dict[str, Any]  # 保留兼容性
]


# 动态类型常量
class DynamicType:
    """动态类型枚举"""
    AV = "DYNAMIC_TYPE_AV"  # 视频
    DRAW = "DYNAMIC_TYPE_DRAW"  # 图文动态
    ARTICLE = "DYNAMIC_TYPE_ARTICLE"  # 专栏
    FORWARD = "DYNAMIC_TYPE_FORWARD"  # 转发


# 动态主体类型常量
class MajorType:
    """动态主体类型枚举"""
    UGC_SEASON = "MAJOR_TYPE_UGC_SEASON"  # 合集信息
    ARTICLE = "MAJOR_TYPE_ARTICLE"  # 专栏类型
    DRAW = "MAJOR_TYPE_DRAW"  # 带图动态
    ARCHIVE = "MAJOR_TYPE_ARCHIVE"  # 视频信息
    LIVE_RCMD = "MAJOR_TYPE_LIVE_RCMD"  # 直播状态
    COMMON = "MAJOR_TYPE_COMMON"  # 一般类型
    PGC = "MAJOR_TYPE_PGC"  # 剧集信息
    COURSES = "MAJOR_TYPE_COURSES"  # 课程信息
    MUSIC = "MAJOR_TYPE_MUSIC"  # 音频信息
    OPUS = "MAJOR_TYPE_OPUS"  # 图文动态
    LIVE = "MAJOR_TYPE_LIVE"  # 直播
    NONE = "MAJOR_TYPE_NONE"  # 动态失效
    UPOWER_COMMON = "MAJOR_TYPE_UPOWER_COMMON"  # 充电相关


# 相关内容卡片类型常量
class AdditionalType:
    """相关内容卡片类型枚举"""
    COMMON = "ADDITIONAL_TYPE_COMMON"  # 一般类型
    RESERVE = "ADDITIONAL_TYPE_RESERVE"  # 预约信息
    GOODS = "ADDITIONAL_TYPE_GOODS"  # 商品内容
    VOTE = "ADDITIONAL_TYPE_VOTE"  # 投票信息
    UGC = "ADDITIONAL_TYPE_UGC"  # 视频信息
    MATCH = "ADDITIONAL_TYPE_MATCH"  # 比赛信息
    UPOWER_LOTTERY = "ADDITIONAL_TYPE_UPOWER_LOTTERY"  # 充电专属抽奖


# 类型别名
UserID = Union[str, int]


# 发布动态相关类型定义

class UploadImageRequest(TypedDict, total=False):
    """上传图片请求"""
    file_up: str  # 图片文件路径
    category: str  # 图片类型: daily/daily, draw, cos
    biz: str  # 业务标识
    csrf: str  # CSRF Token


class UploadImageResponse(TypedDict, total=False):
    """上传图片响应"""
    code: int
    message: str
    ttl: int
    data: Dict[str, Any]


class UploadImageData(TypedDict, total=False):
    """上传图片数据"""
    image_url: str
    image_width: int
    image_height: int
    img_size: float


class VoteOption(TypedDict, total=False):
    """投票选项"""
    desc: str  # 选项文字内容
    img_url: Optional[str]  # 选项图片URL


class CreateVoteRequest(TypedDict, total=False):
    """创建投票请求"""
    info: Dict[str, Any]  # 投票信息
    csrf: str  # CSRF Token


class VoteInfo(TypedDict, total=False):
    """投票信息"""
    title: str  # 投票标题
    desc: str  # 投票描述
    type: int  # 投票类型: 0文字, 1图片
    choice_cnt: int  # 最多选几项
    duration: int  # 投票持续秒数
    options: List[VoteOption]  # 投票选项


class CreateVoteResponse(TypedDict, total=False):
    """创建投票响应"""
    code: int
    msg: str
    message: str
    data: Dict[str, Any]


class CreateVoteData(TypedDict, total=False):
    """创建投票数据"""
    vote_id: int
    _gt_: int


class CtrlItem(TypedDict, total=False):
    """动态控制项 (用于@用户等)"""
    location: int  # 从全文第几个字开始变蓝
    type: int  # 类型 (1: @用户)
    length: int  # 这一段变蓝多少字
    data: str  # 链接目标 (@的用户mid)


class TextDynamicRequest(TypedDict, total=False):
    """纯文本动态请求"""
    dynamic_id: int
    type: int
    rid: int
    content: str  # 动态内容
    up_choose_comment: int
    up_close_comment: int
    extension: str  # 位置信息 JSON字符串
    at_uids: str  # @的用户UIDs, 用逗号分隔
    ctrl: List[CtrlItem]  # 特殊格式控制
    csrf_token: str
    csrf: str


class TextDynamicResponse(TypedDict, total=False):
    """纯文本动态响应"""
    code: int
    message: str
    data: Dict[str, Any]


class TextDynamicData(TypedDict, total=False):
    """纯文本动态数据"""
    result: int
    errmsg: str
    dynamic_id: int
    create_result: int
    dynamic_id_str: str
    _gt_: int


class DynReqContent(TypedDict, total=False):
    """复杂动态内容"""
    contents: List[Dict[str, Any]]  # 动态组件对象有序数组


class DynReqPic(TypedDict, total=False):
    """复杂动态图片"""
    img_height: int
    img_width: int
    img_size: float
    img_src: str


class DynReqTopic(TypedDict, total=False):
    """复杂动态话题"""
    from_source: str
    from_topic_id: int
    id: int
    name: str


class DynReqOption(TypedDict, total=False):
    """复杂动态选项"""
    up_choose_comment: int
    close_comment: int


class DynReq(TypedDict, total=False):
    """复杂动态请求本体"""
    attach_card: Optional[Dict[str, Any]]  # 特殊卡片
    content: DynReqContent  # 动态内容
    meta: Dict[str, Any]  # 元信息
    scene: int  # 动态类型: 1纯文本, 2带图, 4转发
    pics: List[DynReqPic]  # 携带图片
    topic: Optional[DynReqTopic]  # 话题
    option: Optional[DynReqOption]  # 互动设置
    upload_id: str  # 客户端生成的ID


class ComplexDynamicRequest(TypedDict, total=False):
    """复杂动态请求"""
    dyn_req: DynReq
    csrf: str  # URL参数中的CSRF


class ComplexDynamicResponse(TypedDict, total=False):
    """复杂动态响应"""
    code: int
    message: str
    ttl: int
    data: Dict[str, Any]


class ComplexDynamicData(TypedDict, total=False):
    """复杂动态数据"""
    result: int
    message: str
    dyn_id: int
    dyn_id_str: str
    dyn_type: int  # 1转发, 2图文
    dyn_rid: int
    share_window: Optional[Dict[str, Any]]


class PublishDraftRequest(TypedDict, total=False):
    """发布定时动态请求"""
    draft_id: str  # 定时动态ID
    csrf: str  # CSRF Token


class PublishDraftResponse(TypedDict, total=False):
    """发布定时动态响应"""
    code: int
    data: Dict[str, Any]
    message: str
    ttl: int
