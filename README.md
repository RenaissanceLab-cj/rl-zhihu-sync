# rl-zhihu-sync

知乎收藏夹增量同步工具 — 将收藏内容下载为本地 Markdown 文件。

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 功能

- 📥 将知乎收藏夹内容同步为本地 Markdown 文件
- 🔄 增量同步，已下载的文章自动跳过
- 📝 完整正文（非摘要），HTML 自动转 Markdown
- 🔑 自动从 Chrome 提取知乎 Cookie，缓存复用
- 🖥️ 跨平台支持（macOS / Windows / Linux）
- 📂 完美适配 Obsidian，每个收藏夹一个文件夹

## 安装

```bash
pip install rl-zhihu-sync
```

或者用 pipx（推荐，隔离环境）：

```bash
pipx install rl-zhihu-sync
```

## 首次使用

首次运行时需要从 Chrome 提取知乎 Cookie（需要 macOS Keychain / Windows DPAPI 权限）：

```bash
zhihu-sync --collection-id 686389221 --name "我的收藏" --output-dir ~/Obsidian/notes
```

运行后 Cookie 会自动缓存到 `~/.zhihu_cookies_cache.json`，后续无需重复提取。

## 日常使用

### 命令行模式

```bash
# 单个收藏夹
zhihu-sync -c 686389221 -n "我的收藏" -o ~/Obsidian/notes

# 使用配置文件
zhihu-sync --config my_config.json
```

### 配置文件格式

```json
{
    "collections": [
        {"id": "686389221", "name": "技术文章"},
        {"id": "726416412", "name": "阅读笔记"}
    ],
    "output_dir": "/Users/me/Obsidian/notes",
    "request_delay": 3
}
```

### WorkBuddy 用户

如果你在用 [WorkBuddy](https://workbuddy.ai)，不需要 pip 安装：

1. 在 WorkBuddy 对话里说：

   > 帮我从 GitHub 安装 rl-zhihu-sync 技能：https://github.com/RenaissanceLab-cj/rl-zhihu-sync

2. 安装完成后，直接说「同步知乎」并提供收藏夹 ID 和输出目录即可，例如：

   > 同步知乎收藏��� 726416412 到 /Users/me/Obsidian/notes

WorkBuddy 会自动处理 Cookie 提取和增量同步，全程无需打开终端。

## 命令行参数

| 参数 | 简写 | 说明 |
|------|------|------|
| `--config` | `-c` | JSON 配置文件路径 |
| `--collection-id` | | 单个收藏夹 ID |
| `--name` | `-n` | 收藏夹名称（默认: 默认收藏夹） |
| `--output-dir` | `-o` | 输出目录 |
| `--delay` | `-d` | 请求间隔秒数（默认: 3） |
| `--refresh-cookies` | `-r` | 强制重新提取 Cookie |

## 常见问题

| 问题 | 解决 |
|------|------|
| Cookie 过期 (401) | 运行 `zhihu-sync -r` 重新提取 |
| Windows 无法读取 Chrome | 先关闭 Chrome 再运行 |
| 请求频率过高 (403) | 增加延迟 `--delay 5` |
| 缺少依赖 | `pip install browser-cookie3 requests` |

## 免责声明

本工具仅供个人学习使用。请遵守知乎服务协议，勿用于商业用途或大规模批量抓取。

## License

MIT
