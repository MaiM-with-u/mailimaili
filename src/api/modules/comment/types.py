"""
bilibili评论API返回值类型定义
提供评论相关API的统一类型定义
"""

from typing import Dict, List, Optional, Any, Union, TypedDict


# 基础类型定义

class AvatarLayer(TypedDict, total=False):
    """头像层"""
    visible: bool
    general_spec: Dict[str, Any]
    layer_config: Dict[str, Any]
    resource: Dict[str, Any]


class AvatarSpec(TypedDict, total=False):
    """头像规格"""
    container_size: Dict[str, float]
    fallback_layers: List[AvatarLayer]


class OfficialVerify(TypedDict, total=False):
    """官方认证"""
    type: int
    desc: str
    icon: Optional[Dict[str, str]]


class Pendant(TypedDict, total=False):
    """挂件"""
    pid: int
    name: str
    image: str
    expire: int
    image_enhance: str
    image_enhance_frame: str
    n_pid: int


class Nameplate(TypedDict, total=False):
    """勋章"""
    nid: int
    name: str
    image: str
    image_small: str
    level: str
    condition: str


class VIP(TypedDict, total=False):
    """VIP信息"""
    vipType: int
    vipDueDate: int
    dueRemark: str
    accessStatus: int
    vipStatus: int
    vipStatusWarn: str
    themeType: int
    label: Dict[str, Any]
    avatar_subscript: int
    avatar_subscript_url: str
    nickname_color: str


class LevelInfo(TypedDict, total=False):
    """等级信息"""
    current_level: int
    current_min: int
    current_exp: int
    next_exp: int


class FansDetail(TypedDict, total=False):
    """粉丝详情"""
    is_fan: int
    number: int
    color: str
    name: str
    num_desc: str


class UserSailing(TypedDict, total=False):
    """用户航海"""
    pendant: Optional[Dict[str, Any]]
    cardbg: Optional[Dict[str, Any]]
    cardbg_with_focus: Optional[Dict[str, Any]]
    user_sailing_v2: Optional[Dict[str, Any]]


class Member(TypedDict, total=False):
    """评论用户信息"""
    mid: str
    uname: str
    sex: str
    sign: str
    avatar: str
    rank: str
    DisplayRank: str
    face_nft_new: int
    is_senior_member: int
    senior: Optional[Dict[str, Any]]
    level_info: LevelInfo
    pendant: Pendant
    nameplate: Nameplate
    official_verify: OfficialVerify
    vip: VIP
    fans_detail: Optional[FansDetail]
    following: int
    is_followed: int
    user_sailing: UserSailing
    is_contractor: bool
    contract_desc: str
    nft_interaction: Optional[Dict[str, Any]]
    avatar_item: Optional[Dict[str, Any]]


class Emote(TypedDict, total=False):
    """表情"""
    id: int
    package_id: int
    state: int
    type: int
    attr: int
    text: str
    url: str
    meta: Dict[str, Any]
    mtime: int
    jump_title: str


class Content(TypedDict, total=False):
    """评论内容"""
    message: str
    plat: int
    device: str
    members: List[Dict[str, Any]]
    emote: Dict[str, Emote]
    jump_url: Dict[str, Any]
    max_line: int


class Count(TypedDict, total=False):
    """评论统计"""
    count: int
    rcount: int


class Folder(TypedDict, total=False):
    """折叠信息"""
    has_folded: bool
    is_folded: bool
    rule: str


class UpAction(TypedDict, total=False):
    """UP主操作"""
    like: bool
    reply: bool


class ReplyControl(TypedDict, total=False):
    """回复控制"""
    max_line: int
    time_desc: str
    location: str
    up_reply: Optional[bool]
    sub_reply_entry_text: Optional[str]
    sub_reply_title_text: Optional[str]


class CardLabel(TypedDict, total=False):
    """卡片标签"""
    rpid: int
    text_content: str
    text_color_day: str
    text_color_night: str
    label_color_day: str
    label_color_night: str
    image: str
    type: int
    background: str
    background_width: int
    background_height: int
    jump_url: str


class CommentItem(TypedDict, total=False):
    """评论条目"""
    rpid: int
    oid: int
    type: int
    mid: int
    root: int
    parent: int
    dialog: int
    count: int
    rcount: int
    floor: Optional[int]
    state: int
    fansgrade: int
    attr: int
    ctime: int
    rpid_str: str
    oid_str: str
    root_str: str
    parent_str: str
    dialog_str: str
    like: int
    action: int
    member: Member
    content: Content
    replies: Optional[List[Dict[str, Any]]]
    assist: int
    folder: Folder
    up_action: UpAction
    show_follow: bool
    invisible: bool
    reply_control: ReplyControl
    show_bvid: Optional[bool]
    card_label: Optional[List[CardLabel]]
    dynamic_id_str: str
    note_cvid_str: str
    track_info: str


class Page(TypedDict, total=False):
    """页面信息"""
    num: int
    size: int
    count: int
    acount: int


class Config(TypedDict, total=False):
    """评论区显示控制"""
    showadmin: int
    showentry: int
    showfloor: int
    showtopic: int
    show_up_flag: bool
    read_only: bool
    show_del_log: bool


class Control(TypedDict, total=False):
    """评论区输入属性"""
    input_disable: bool
    root_input_text: str
    child_input_text: str
    bg_text: str
    web_selection: bool
    answer_guide_text: str
    answer_guide_icon_url: str
    answer_guide_ios_url: str
    answer_guide_android_url: str
    show_type: int
    show_text: str
    disable_jump_emote: bool
    giveup_input_text: str
    screenshot_icon_state: int
    upload_picture_icon_state: int
    enable_charged: bool
    enable_cm_biz_helper: bool
    preload_resources: Optional[Dict[str, Any]]
    empty_page: Optional[Dict[str, Any]]


class Upper(TypedDict, total=False):
    """UP主信息"""
    mid: int


class Notice(TypedDict, total=False):
    """评论区公告信息"""
    content: str
    id: int
    link: str
    title: str


class Top(TypedDict, total=False):
    """置顶信息"""
    admin: Optional[CommentItem]
    upper: Optional[CommentItem]
    vote: Optional[CommentItem]


class TopReplies(TypedDict, total=False):
    """置顶评论"""
    pass  # 这个字段在文档中为空


class LotteryCard(TypedDict, total=False):
    """抽奖评论"""
    pass  # 这个字段在文档中为空


class UpSelection(TypedDict, total=False):
    """UP主精选"""
    pending_count: int
    ignore_count: int


class Effects(TypedDict, total=False):
    """效果"""
    preloading: str


class Cm(TypedDict, total=False):
    """广告"""
    pass


class CmInfo(TypedDict, total=False):
    """广告控制"""
    pass


class ContextFeature(TypedDict, total=False):
    """上下文特征"""
    pass


class Callbacks(TypedDict, total=False):
    """回调"""
    pass


class EsportsGradeCard(TypedDict, total=False):
    """电竞等级卡片"""
    pass


class CommentListResponse(TypedDict, total=False):
    """评论列表响应"""
    code: int
    message: str
    ttl: int
    data: Dict[str, Any]


class CommentData(TypedDict, total=False):
    """评论数据"""
    page: Page
    config: Config
    replies: Optional[List[CommentItem]]
    hots: Optional[List[CommentItem]]
    upper: Upper
    top: Optional[Top]
    top_replies: Optional[List[CommentItem]]
    notice: Optional[Notice]
    vote: int
    blacklist: int
    assist: int
    mode: int
    support_mode: List[int]
    folder: Dict[str, Any]
    lottery_card: Optional[LotteryCard]
    show_bvid: bool
    control: Control
    cursor: Optional[Dict[str, Any]]
    up_selection: Optional[UpSelection]
    cm: Optional[Cm]
    cm_info: Optional[CmInfo]
    effects: Optional[Effects]
    lottery: int
    note: int
    esports_grade_card: Optional[EsportsGradeCard]
    callbacks: Optional[Callbacks]
    context_feature: str


class CommentReplyResponse(TypedDict, total=False):
    """评论回复响应"""
    code: int
    message: str
    ttl: int
    data: Dict[str, Any]


class CommentReplyData(TypedDict, total=False):
    """评论回复数据"""
    config: Config
    control: Control
    page: Dict[str, Any]  # 简化的page对象
    replies: List[CommentItem]
    root: CommentItem
    show_bvid: bool
    upper: Upper


class CommentDialogResponse(TypedDict, total=False):
    """评论对话树响应"""
    code: int
    message: str
    ttl: int
    data: Dict[str, Any]


class CommentDialogData(TypedDict, total=False):
    """评论对话树数据"""
    cursor: Dict[str, Any]
    dialog: Dict[str, Any]
    replies: List[CommentItem]
    assist: int
    blacklist: int
    vote: int
    lottery: int
    config: Config
    upper: Upper
    show_bvid: bool
    control: Control
    note: int


class CommentHotResponse(TypedDict, total=False):
    """评论热评响应"""
    code: int
    message: str
    ttl: int
    data: Dict[str, Any]


class CommentHotData(TypedDict, total=False):
    """评论热评数据"""
    page: Dict[str, Any]  # 简化的page对象
    replies: List[CommentItem]


class CommentCountResponse(TypedDict, total=False):
    """评论总数响应"""
    code: int
    message: str
    ttl: int
    data: Dict[str, Any]


class CommentCountData(TypedDict, total=False):
    """评论总数数据"""
    count: int


# 评论操作相关类型定义

class CommentAddRequest(TypedDict, total=False):
    """发表评论请求"""
    access_key: str  # APP登录Token（APP方式必要）
    type: int  # 评论区类型代码
    oid: int  # 目标评论区id
    root: int  # 根评论rpid（二级评论以上使用）
    parent: int  # 父评论rpid（二级评论同根评论id，大于二级评论为要回复的评论id）
    message: str  # 发送评论内容（最大1000字符）
    plat: int  # 发送平台标识（默认为1）
    csrf: str  # CSRF Token（Cookie方式必要）


class CommentAddData(TypedDict, total=False):
    """发表评论响应数据"""
    success_action: int
    success_toast: str
    need_captcha: bool
    url: str
    rpid: int
    rpid_str: str
    dialog: int
    dialog_str: str
    root: int
    root_str: str
    parent: int
    parent_str: str
    emote: Dict[str, Emote]
    reply: Optional[CommentItem]


class CommentAddResponse(TypedDict, total=False):
    """发表评论响应"""
    code: int
    message: str
    ttl: int
    data: CommentAddData


class CommentActionRequest(TypedDict, total=False):
    """点赞/取消点赞评论请求"""
    access_key: str  # APP登录Token（APP方式必要）
    type: int  # 评论区类型代码
    oid: int  # 目标评论区id
    rpid: int  # 目标评论rpid
    action: int  # 操作代码（0：取消赞，1：点赞）
    csrf: str  # CSRF Token（Cookie方式必要）


class CommentActionResponse(TypedDict, total=False):
    """点赞/取消点赞评论响应"""
    code: int
    message: str
    ttl: int


class CommentHateRequest(TypedDict, total=False):
    """点踩/取消点踩评论请求"""
    access_key: str  # APP登录Token（APP方式必要）
    type: int  # 评论区类型代码
    oid: int  # 目标评论区id
    rpid: int  # 目标评论rpid
    action: int  # 操作代码（0：取消踩，1：点踩）
    csrf: str  # CSRF Token（Cookie方式必要）


class CommentHateResponse(TypedDict, total=False):
    """点踩/取消点踩评论响应"""
    code: int
    message: str
    ttl: int


class CommentDeleteRequest(TypedDict, total=False):
    """删除评论请求"""
    access_key: str  # APP登录Token（APP方式必要）
    type: int  # 评论区类型代码
    oid: int  # 目标评论区id
    rpid: int  # 目标评论rpid
    csrf: str  # CSRF Token（Cookie方式必要）


class CommentDeleteResponse(TypedDict, total=False):
    """删除评论响应"""
    code: int
    message: str
    ttl: int


class CommentTopRequest(TypedDict, total=False):
    """置顶/取消置顶评论请求"""
    access_key: str  # APP登录Token（APP方式必要）
    type: int  # 评论区类型代码
    oid: int  # 目标评论区id
    rpid: int  # 目标评论rpid
    action: int  # 操作代码（0：取消置顶，1：设为置顶）
    csrf: str  # CSRF Token（Cookie方式必要）


class CommentTopResponse(TypedDict, total=False):
    """置顶/取消置顶评论响应"""
    code: int
    message: str
    ttl: int


class CommentReportRequest(TypedDict, total=False):
    """举报评论请求"""
    access_key: str  # APP登录Token（APP方式必要）
    type: int  # 评论区类型代码
    oid: int  # 目标评论区id
    rpid: int  # 目标评论rpid
    reason: int  # 举报类型
    content: str  # 其他举报备注（reason=0时有效）
    csrf: str  # CSRF Token（Cookie方式必要）


class CommentReportResponse(TypedDict, total=False):
    """举报评论响应"""
    code: int
    message: str
    ttl: int


# 评论API的通用响应类型
CommentAPIResponse = Union[
    CommentListResponse,
    CommentReplyResponse,
    CommentDialogResponse,
    CommentHotResponse,
    CommentCountResponse,
    CommentAddResponse,
    CommentActionResponse,
    CommentHateResponse,
    CommentDeleteResponse,
    CommentTopResponse,
    CommentReportResponse,
    Dict[str, Any]  # 保留兼容性
]


# 类型别名
CommentID = Union[str, int]
TargetID = Union[str, int]


# 评论区类型代码常量
class CommentType:
    """评论区类型枚举"""
    VIDEO = 1  # 视频
    PHOTO = 11  # 图片
    ARTICLE = 12  # 专栏
    AUDIO = 14  # 音频
    VIDEO_LIST = 19  # 视频列表
    ACTIVITY = 20  # 活动
    AUDIO_LIST = 21  # 音频列表
    LIVE = 17  # 直播


# 排序方式常量
class CommentSort:
    """评论排序方式枚举"""
    TIME = 0  # 按时间
    HOT = 1  # 按热度
    REPLY = 2  # 按回复数


# 举报理由常量
class CommentReportReason:
    """评论举报理由枚举"""
    OTHER = 0  # 其他
    AD_SPAM = 1  # 垃圾广告
    PORNOGRAPHY = 2  # 色情
    FLOODING = 3  # 刷屏
    INCITING_CONFLICT = 4  # 引战
    SPOILER = 5  # 剧透
    POLITICAL = 6  # 政治
    PERSONAL_ATTACK = 7  # 人身攻击
    IRRELEVANT_CONTENT = 8  # 内容不相关
    ILLEGAL = 9  # 违法违规
    VULGAR = 10  # 低俗
    ILLEGAL_WEBSITE = 11  # 非法网站
    FRAUD_SCAM = 12  # 赌博诈骗
    MISINFORMATION = 13  # 传播不实信息
    INCITING_ILLEGAL = 14  # 怂恿教唆信息
    PRIVACY_VIOLATION = 15  # 侵犯隐私
    FLOOR_GRABBING = 16  # 抢楼
    BAD_CONTENT_MINORS = 17  # 青少年不良信息


# 操作代码常量
class CommentActionCode:
    """评论操作代码枚举"""
    CANCEL = 0  # 取消
    ACTION = 1  # 执行操作


# 平台标识常量
class CommentPlatform:
    """评论平台标识枚举"""
    WEB = 1  # web端
    ANDROID = 2  # 安卓客户端
    IOS = 3  # ios客户端
    WP = 4  # wp客户端
