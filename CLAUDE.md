# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

mailimaili 是一个为麦麦（mai-bot）提供使用bilibili账号能力的Python项目。该项目提供了完整的bilibili API客户端，支持评论、动态、消息等功能，采用现代化的异步架构设计。

## 常用开发命令

### 环境设置
```bash
# 安装依赖
uv sync

# 激活虚拟环境
uv shell
```

### 开发工具
```bash
# 运行测试
uv run pytest

# 代码格式化
uv run ruff format .

# 代码检查
uv run ruff check . --fix

# 运行示例
python -m src.api.example
```

### 测试
```bash
# 运行所有测试
uv run pytest

# 运行特定测试文件
uv run pytest tests/api/dynamic/

# 运行特定测试类
uv run pytest tests/api/dynamic/test_dynamic_api.py::TestDynamicAPI

# 显示测试输出（不捕获print语句）
uv run pytest -s
```

## 架构设计

### 双层API架构
项目采用双重API设计，提供灵活的使用方式：

1. **BilibiliClient** - 底层HTTP客户端（`src/api/bilibili_client.py`）
   - 提供通用的HTTP请求方法
   - 支持会话管理和认证
   - 可直接调用bilibili原生API

2. **BilibiliAPI** - 高级统一接口（`src/api/__init__.py`）
   - 静态加载所有功能模块
   - 提供模块化的API调用
   - 统一的异步上下文管理

### 模块化设计
每个功能独立成模块，基于BaseAPI基类（`src/api/base.py`）：
- `comment/` - 评论功能模块
- `dynamic/` - 动态功能模块
- `message/` - 消息功能模块

每个模块包含：
- `api.py` - 主要API接口
- `types.py` - 类型定义
- `action.py` - 操作函数
- `list.py` - 列表获取

### 配置系统
配置文件采用TOML格式（`config-template.toml`），支持：
- 点分隔键值访问（`api.sessdata`）
- 自动配置验证和错误提示
- 日志轮转和配置

## 重要开发约定

### 代码风格
- 使用ruff进行代码格式化和检查
- 最大行长度：120字符
- 使用双引号字符串
- 支持魔法尾随逗号

### 异步模式
- 所有API调用基于aiohttp异步处理
- 支持async with上下文管理
- pytest配置支持异步测试

### 配置要求
运行前必须配置：
- `api.uid` - bilibili用户ID
- `api.sessdata` - 从浏览器Cookie获取的认证令牌

## 关键文件结构

```
src/
├── api/                     # API模块
│   ├── bilibili_client.py   # 底层HTTP客户端
│   ├── __init__.py          # 统一API接口
│   ├── base.py             # 基类定义
│   └── modules/            # 功能模块
├── utils/                   # 工具模块
│   ├── config.py           # 配置管理
│   └── logger.py           # 日志管理
tests/                      # 测试目录
doc/bilibili-api-docs.md   # API文档
```

## 扩展新功能

添加新API模块的步骤：
1. 在`src/api/modules/`下创建新目录
2. 创建`api.py`继承`BaseAPI`
3. 创建`types.py`定义类型
4. 在`src/api/__init__.py`中导入新模块
5. 在`BilibiliAPI`类中初始化模块