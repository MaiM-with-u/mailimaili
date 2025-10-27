# mailimaili

给麦麦提供使用bilibili账号的能力的项目

## 安装

本项目使用 [uv](https://github.com/astral-sh/uv) 进行依赖管理和项目管理。

### 安装 uv

```bash
# 使用 pip 安装 uv
pip install uv

# 或使用其他方式安装，请参考 uv 官方文档
```

### 安装项目

```bash
# 克隆项目
git clone <repository-url>
cd mailimaili

# 安装项目及其依赖
uv sync
```

### 开发环境设置

```bash
# 激活虚拟环境
uv shell

# 运行测试
uv run pytest

# 格式化代码
uv run ruff format .

# 代码检查
uv run ruff check . --fix
```

## 配置

项目使用 TOML 配置文件来管理各项设置。请复制 `config-template.toml` 为 `config.toml` 并根据需要修改配置：

```bash
cp config-template.toml config.toml
```

配置文件包含以下主要部分：

- `api`: bilibili API 相关配置
- `mai`: 麦麦（mai-bot）相关配置
- `database`: 数据库配置
- `logging`: 日志配置
- `proxy`: 代理配置
- `custom`: 自定义配置

### API 配置示例

```toml
[api]
uid = 123456  # 你的 bilibili 用户 ID
sessdata = "your_sessdata_here"  # 从 Cookie 中获取的 SESSDATA（必需）
csrf = "your_csrf_here"  # 从 Cookie 中获取的 bili_jct (CSRF token，预留配置，暂时未使用)
```

### 获取配置信息

1. **uid**: 访问 bilibili 个人主页，URL 中的数字即为 uid
2. **SESSDATA**: 在浏览器开发者工具Application标签页中查看 Cookie，找到 `SESSDATA` 字段的值（必需）
3. **csrf**: 在浏览器开发者工具Application标签页中查看 Cookie，找到 `bili_jct` 字段的值（预留配置，暂时未使用，可选）

## 文档

- [API文档](doc/bilibili-api-docs.md) - 完整的bilibili API使用指南

## 接口参考

[bilibili-API-collect](https://github.com/SocialSisterYi/bilibili-API-collect) - bilibili API收集整理