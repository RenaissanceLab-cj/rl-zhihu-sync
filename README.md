# rl-zhihu-sync

知乎收藏夹 → 本地 Markdown。增量同步，全文保存。

---

## 怎么用

### 如果你用 WorkBuddy（推荐，最简单）

在 WorkBuddy 对话里说两句话就行：

**第一次用（装技能）：**

> 帮我从 GitHub 安装 rl-zhihu-sync 技能：https://github.com/RenaissanceLab-cj/rl-zhihu-sync

**每次同步：**

> 同步知乎收藏夹 726416412 到 /Users/你的用户名/Obsidian/你的仓库名

把数字换成你自己的收藏夹 ID，把路径换成你自己的文件夹地址。

**怎么找到你自己的文件夹地址？**

- **macOS**: 打开访达，找到你的 Obsidian 仓库文件夹，右键 → 按住 Option 键 → 「将"xxx"拷贝为路径名称」，然后粘贴出来
- **Windows**: 打开资源管理器，找到你的 Obsidian 仓库文件夹，点击地址栏，复制完整路径（类似 `C:\Users\你的用户名\Documents\Obsidian`）

如果不用 Obsidian，就用你希望保存到的任意文件夹路径。

### 如果你用终端

```bash
# 1. 安装
pip install git+https://github.com/RenaissanceLab-cj/rl-zhihu-sync.git

# 2. 同步
zhihu-sync -c 726416412 -n "默认收藏夹" -o "你的文件夹路径"
```

路径格式：macOS 用 `/Users/xxx/xxx`，Windows 用 `C:\Users\xxx\xxx`。

---

## 跨平台

macOS / Windows / Linux 都能用。前提：
- Python 3.10+
- Chrome 浏览器（已登录知乎）

**Windows 注意**：首次运行前先关掉 Chrome，否则可能读不到 Cookie。

---

## 常见问题

| 问题 | 怎么解决 |
|------|---------|
| Cookie 过期 | 终端跑 `zhihu-sync -r` 刷新 |
| Windows 报错 | 关掉 Chrome 再跑 |
| 下载太慢被限流 | 加 `-d 5` 放慢请求速度 |

---

## License

MIT
