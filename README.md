# rl-zhihu-sync

知乎收藏夹 → 本地 Markdown。增量同步，全文保存。

---

## 第一步：找到你的收藏夹地址

1. 浏览器打开知乎，登录
2. 点击头像 → 收藏夹 → 点进你想同步的那个收藏夹
3. 地址栏整个网址复制下来。类似 `https://www.zhihu.com/collection/xxxxx`，全选复制就行

---

## 第二步：选一种方式同步

以下两种方式**二选一**，不用都做。

### 方式一：WorkBuddy（推荐，最简单）

在 WorkBuddy 对话里说：

**装技能（只做一次）：**

> 帮我从 GitHub 安装 rl-zhihu-sync 技能：https://github.com/RenaissanceLab-cj/rl-zhihu-sync

**同步（每次用的时候）：**

> 同步知乎收藏夹 https://www.zhihu.com/collection/xxxxx 到 /Users/你的用户名/你的文件夹

把网址换成你第一步复制的，路径换成你电脑上的目标文件夹。

> **文件夹路径怎么找？**
> - **macOS**：访达里找到目标文件夹，右键 → 按住 Option →「将"xxx"拷贝为路径名称」
> - **Windows**：资源管理器里点进目标文件夹，点击地址栏，全选复制

---

### 方式二：终端

在终端里运行：

```bash
# 安装（只做一次）
pip install git+https://github.com/RenaissanceLab-cj/rl-zhihu-sync.git

# 同步（每次用的时候）
zhihu-sync -c https://www.zhihu.com/collection/xxxxx -n "默认收藏夹" -o "你的文件夹路径"
```

把网址换成你第一步复制的，路径换成你电脑上的目标文件夹。

> **路径怎么写？**
> - **macOS**：`/Users/你的用户名/Documents/Obsidian`
> - **Windows**：`C:\Users\你的用户名\Documents\Obsidian`

---

## 跨平台

macOS / Windows / Linux 都行。前提：Python 3.10+，Chrome 已登录知乎。

**Windows**：首次运行前先关掉 Chrome。

---

## 常见问题

| 问题 | 解决 |
|------|------|
| Cookie 过期 | 终端跑 `zhihu-sync -r` |
| Windows 报错 | 关 Chrome 再跑 |
| 被限流 | 加 `-d 5` |

---

## License

MIT
