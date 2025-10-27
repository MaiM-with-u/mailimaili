"""
bilibili发布动态API模块
提供发布动态相关的API功能
"""

import json
import time
from pathlib import Path
from typing import Optional, List, Dict, Any, Union

from ...base import BaseAPI
from .types import (
    UploadImageResponse,
    CreateVoteResponse,
    TextDynamicResponse,
    ComplexDynamicResponse,
    PublishDraftResponse,
    VoteOption,
    CtrlItem,
    DynReqPic,
    DynReqTopic,
    DynReqOption,
    DynReq,
    ComplexDynamicData,
)


class DynamicPublishAPI(BaseAPI):
    """发布动态API"""

    # API端点常量
    UPLOAD_IMAGE_ENDPOINT = "/x/dynamic/feed/draw/upload_bfs"
    CREATE_VOTE_ENDPOINT = "/vote_svr/v1/vote_svr/create_vote"
    CREATE_TEXT_DYNAMIC_ENDPOINT = "/dynamic_svr/v1/dynamic_svr/create"
    CREATE_COMPLEX_DYNAMIC_ENDPOINT = "/x/dynamic/feed/create/dyn"
    PUBLISH_DRAFT_ENDPOINT = "/dynamic_draft/v1/dynamic_draft/publish_now"

    async def upload_dynamic_image(
        self,
        file_path: Union[str, Path],
        category: str = "daily",
        biz: str = "new_dyn",
        csrf: Optional[str] = None
    ) -> UploadImageResponse:
        """
        为图片动态上传图片

        Args:
            file_path: 图片文件路径
            category: 图片类型，daily(日常)/draw(绘画)/cos(摄影)，默认为daily
            biz: 业务标识，默认为"new_dyn"
            csrf: CSRF Token，如果不提供则使用客户端的

        Returns:
            上传结果响应

        Raises:
            FileNotFoundError: 文件不存在
            ValueError: 参数错误或文件格式不支持
        """
        file_path = Path(file_path)
        if not file_path.exists():
            raise FileNotFoundError(f"图片文件不存在: {file_path}")

        # 检查文件格式
        supported_formats = {'.jpg', '.jpeg', '.png', '.gif'}
        if file_path.suffix.lower() not in supported_formats:
            raise ValueError(f"不支持的文件格式: {file_path.suffix}，仅支持: {', '.join(supported_formats)}")

        # 检查文件大小 (B站限制不清楚，这里设置一个合理的上限)
        max_size = 20 * 1024 * 1024  # 20MB
        if file_path.stat().st_size > max_size:
            raise ValueError(f"文件过大: {file_path.stat().st_size} bytes，最大支持: {max_size} bytes")

        csrf_token = csrf or self.client.csrf_token
        if not csrf_token:
            raise ValueError("需要提供CSRF Token")

        # 构建multipart/form-data请求
        files = {'file_up': open(file_path, 'rb')}
        data = {
            'category': category,
            'biz': biz,
            'csrf': csrf_token
        }

        try:
            response = await self._post(
                self.UPLOAD_IMAGE_ENDPOINT,
                data=data,
                files=files
            )
            return response
        finally:
            files['file_up'].close()

    async def create_vote(
        self,
        title: str,
        options: List[Union[str, VoteOption]],
        duration: int = 259200,  # 默认3天
        choice_cnt: int = 1,
        desc: str = "",
        vote_type: int = 0,  # 0文字投票，1图片投票
        csrf: Optional[str] = None
    ) -> CreateVoteResponse:
        """
        创建投票

        Args:
            title: 投票标题
            options: 投票选项列表，每个选项可以是字符串或VoteOption对象
            duration: 投票持续秒数，默认3天(259200秒)
            choice_cnt: 最多选几项，默认1
            desc: 投票描述，可为空
            vote_type: 投票类型，0文字投票，1图片投票，默认0
            csrf: CSRF Token，如果不提供则使用客户端的

        Returns:
            创建投票结果响应

        Raises:
            ValueError: 参数错误
        """
        if len(options) < 2:
            raise ValueError("投票至少需要2个选项")

        if len(options) > 20:  # B站最多支持20个选项
            raise ValueError("投票最多支持20个选项")

        if choice_cnt < 1 or choice_cnt > len(options):
            raise ValueError("choice_cnt必须在1到选项数量之间")

        csrf_token = csrf or self.client.csrf_token
        if not csrf_token:
            raise ValueError("需要提供CSRF Token")

        # 构建选项数据
        vote_options = []
        for i, option in enumerate(options):
            if isinstance(option, str):
                vote_options.append({"desc": option})
            elif isinstance(option, dict) and "desc" in option:
                vote_options.append(option)
            else:
                raise ValueError(f"选项 {i} 格式错误")

        # 构建请求数据
        data = {
            'info[title]': title,
            'info[desc]': desc,
            'info[type]': vote_type,
            'info[choice_cnt]': choice_cnt,
            'info[duration]': duration,
        }

        # 添加选项
        for i, option in enumerate(vote_options):
            data[f'info[options][{i}][desc]'] = option['desc']
            if 'img_url' in option and option['img_url']:
                data[f'info[options][{i}][img_url]'] = option['img_url']

        data['csrf'] = csrf_token

        return await self._post(self.CREATE_VOTE_ENDPOINT, data=data)

    async def create_text_dynamic(
        self,
        content: str,
        at_users: Optional[List[Dict[str, Any]]] = None,
        up_choose_comment: bool = False,
        up_close_comment: bool = False,
        extension: Optional[Dict[str, Any]] = None,
        csrf: Optional[str] = None
    ) -> TextDynamicResponse:
        """
        发表纯文本动态

        Args:
            content: 动态内容
            at_users: @的用户列表，每个用户包含uid和在文本中的位置信息
                     格式: [{"uid": 123, "location": 10, "length": 9}, ...]
            up_choose_comment: 是否开启精选评论
            up_close_comment: 是否关闭评论区
            extension: 扩展信息，如位置信息
            csrf: CSRF Token，如果不提供则使用客户端的

        Returns:
            发表动态结果响应

        Raises:
            ValueError: 参数错误
        """
        if not content.strip():
            raise ValueError("动态内容不能为空")

        csrf_token = csrf or self.client.csrf_token
        if not csrf_token:
            raise ValueError("需要提供CSRF Token")

        # 处理@用户
        at_uids = ""
        ctrl = []

        if at_users:
            uids = []
            for user in at_users:
                if "uid" in user and "location" in user and "length" in user:
                    uids.append(str(user["uid"]))
                    ctrl.append({
                        "location": user["location"],
                        "type": 1,
                        "length": user["length"],
                        "data": str(user["uid"])
                    })
            at_uids = ",".join(uids)

        # 构建扩展信息
        extension_json = json.dumps(extension or {"emoji_type": 1, "flag_cfg": {}}, ensure_ascii=False)

        # 构建请求数据
        data = {
            'dynamic_id': 0,
            'type': 4,
            'rid': 0,
            'content': content,
            'up_choose_comment': 1 if up_choose_comment else 0,
            'up_close_comment': 1 if up_close_comment else 0,
            'extension': extension_json,
            'at_uids': at_uids,
            'ctrl': json.dumps(ctrl, ensure_ascii=False),
            'csrf_token': csrf_token,
            'csrf': csrf_token
        }

        return await self._post(self.CREATE_TEXT_DYNAMIC_ENDPOINT, data=data)

    async def create_complex_dynamic(
        self,
        content: str,
        pics: Optional[List[DynReqPic]] = None,
        topic: Optional[DynReqTopic] = None,
        close_comment: bool = False,
        up_choose_comment: bool = False,
        scene: int = 2,  # 2表示带图动态
        upload_id: Optional[str] = None,
        csrf: Optional[str] = None
    ) -> ComplexDynamicResponse:
        """
        发表复杂动态（支持图片、话题等）

        Args:
            content: 动态内容
            pics: 图片列表，最多9张
            topic: 话题信息
            close_comment: 是否关闭评论区
            up_choose_comment: 是否开启精选评论
            scene: 动态类型，1纯文本，2带图，4转发，默认2
            upload_id: 客户端生成的上传ID，如果不提供则自动生成
            csrf: CSRF Token，如果不提供则使用客户端的

        Returns:
            发表动态结果响应

        Raises:
            ValueError: 参数错误
        """
        if not content.strip():
            raise ValueError("动态内容不能为空")

        csrf_token = csrf or self.client.csrf_token
        if not csrf_token:
            raise ValueError("需要提供CSRF Token")

        # 检查图片数量
        if pics and len(pics) > 9:
            raise ValueError("最多只能上传9张图片")

        # 生成upload_id
        if not upload_id:
            current_time = int(time.time() * 1000)
            random_part = str(current_time)[-4:]  # 取最后4位作为随机数
            upload_id = f"{self.client.mid}_{current_time}_{random_part}"

        # 构建内容组件
        contents = []
        # 将内容按段落分割处理，这里简化为单个文本组件
        contents.append({
            "raw_text": content,
            "type": 1,
            "biz_id": ""
        })

        # 构建请求数据
        dyn_req = {
            "content": {
                "contents": contents
            },
            "meta": {
                "app_meta": {
                    "from": "create.dynamic.web",
                    "mobi_app": "web"
                }
            },
            "scene": scene,
            "upload_id": upload_id
        }

        # 添加图片
        if pics:
            dyn_req["pics"] = pics

        # 添加话题
        if topic:
            dyn_req["topic"] = topic

        # 添加选项
        if close_comment or up_choose_comment:
            dyn_req["option"] = {}
            if up_choose_comment:
                dyn_req["option"]["up_choose_comment"] = 1
            if close_comment:
                dyn_req["option"]["close_comment"] = 1

        # 发送请求
        url = f"{self.CREATE_COMPLEX_DYNAMIC_ENDPOINT}?csrf={csrf_token}"
        json_data = {"dyn_req": dyn_req}

        return await self._post(url, json=json_data)

    async def publish_draft(
        self,
        draft_id: Union[str, int],
        csrf: Optional[str] = None
    ) -> PublishDraftResponse:
        """
        立即发布定时动态

        Args:
            draft_id: 定时动态ID
            csrf: CSRF Token，如果不提供则使用客户端的

        Returns:
            发布结果响应

        Raises:
            ValueError: 参数错误
        """
        csrf_token = csrf or self.client.csrf_token
        if not csrf_token:
            raise ValueError("需要提供CSRF Token")

        data = {
            'draft_id': str(draft_id),
            'csrf': csrf_token
        }

        return await self._post(self.PUBLISH_DRAFT_ENDPOINT, data=data)
