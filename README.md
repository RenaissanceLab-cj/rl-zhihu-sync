# rl-zhihu-sync

知乎收藏夹 → 本地 Markdown。增量同步，全文保存，Obsidian 友好。

## 怎么用

两种方式，选一个：

### 如果你用 WorkBuddy

在 WorkBuddy 对话里说：

> 同步知乎收藏夹 726416412 到 /Users/xxx/Obsidian/notes

第一次用需要先装技能，说：

> 帮我从 GitHub 安装 rl-zhihu-sync 技能：https://github.com/RenaissanceLab-cj/rl-zhihu-sync

全程不需要碰终端。

### 如果你用终端

```bash
# 安装（任选一个）
pip install git+https://github.com/RenaissanceLab-cj/rl-zhihu-sync.git

# 同步
zhihu-sync -c 726416412 -n "默认收藏夹" -o ~/Obsidian/notes
```

## 跨平台

macOS / Windows / Linux 都能用。前提：
- 装了 Python 3.10+
- 装了 Chrome 浏览器
- Chrome 里已登录知乎

Windows 用户首次运行前需先**关闭 Chrome**，否则可能读不到 Cookie。

## 常见问题

| 问题 | 解决 |
|------|------|
| Cookie 过期 | 终端里跑 `zhihu-sync -r` 刷新 |
| Windows 报错 | 关掉 Chrome 再跑 |
| 被限流 | 加 `-d 5` 放慢速度 |

## 免责声明

仅供个人学习使用。请遵守知乎服务协议。

## License

MIT
