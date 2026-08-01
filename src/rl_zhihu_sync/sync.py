"""同步逻辑：从收藏夹拉取内容并写入 Markdown 文件。"""

import os
import re
import time
from pathlib import Path
from datetime import datetime

import requests

from .api import fetch_collection, fetch_full_content
from .markdown import html_to_markdown


def scan_existing_files(output_dir: str) -> set[str]:
    """扫描已有 Markdown 文件，通过 frontmatter source 字段去重。"""
    existing: set[str] = set()
    if not os.path.exists(output_dir):
        return existing
    for f in Path(output_dir).glob("*.md"):
        try:
            content = f.read_text(encoding="utf-8")
            match = re.search(r"^source:\s*(.+)$", content, re.MULTILINE)
            if match:
                existing.add(match.group(1).strip())
        except Exception:
            continue
    return existing


def sanitize_filename(title: str) -> str:
    """去除文件名中的非法字符，截断到 80 字符。"""
    safe = re.sub(r'[\\/:*?"<>|]', "_", title)
    safe = safe.strip().strip(".")[:80]
    return safe if safe else "无标题"


def convert_to_markdown(
    item: dict, full_content: str, full_title: str | None
) -> tuple[str, str]:
    """将收藏项和全文内容转换为 Markdown。

    Returns:
        (filename, markdown_text)
    """
    item_type = item.get("type", "answer")

    if full_title:
        title = full_title
    elif "question" in item:
        title = item["question"].get("title", "无标题")
    else:
        title = item.get("excerpt_title", "无标题")

    author = item.get("author", {}).get("name", "未知作者")
    url = item.get("url", "")

    if full_content and len(full_content) > 50:
        content = html_to_markdown(full_content)
    else:
        excerpt = item.get("excerpt", "")
        content = html_to_markdown(excerpt)
        if not full_content:
            print(f"      ⚠️  未获取到全文，仅保留摘要")

    filename = sanitize_filename(title)

    markdown_text = f"""---
title: {title}
author: {author}
source: {url}
type: {item_type}
date: {datetime.now().strftime('%Y-%m-%d')}
---

# {title}

**作者**：{author}

{content}

---

> 原文链接：{url}
"""
    return filename, markdown_text


def sync_collection(
    session: requests.Session,
    cookies: dict,
    user_agent: str,
    collection: dict,
    output_base: str,
    delay: float = 2,
) -> int:
    """同步单个收藏夹。

    Returns:
        新增文章数量
    """
    collection_id = collection["id"]
    collection_name = collection["name"]
    safe_name = collection_name.replace(" ", "-")
    output_dir = os.path.join(output_base, f"知乎收藏夹-{safe_name}")

    print(f"\n{'=' * 60}")
    print(f"📥 收藏夹: {collection_name} (ID: {collection_id})")
    print(f"📂 输出目录: {output_dir}")

    existing = scan_existing_files(output_dir)
    print(f"📦 已有文件: {len(existing)} 篇")

    os.makedirs(output_dir, exist_ok=True)

    offset = 0
    new_count = 0
    skip_count = 0
    fail_count = 0
    page = 0

    while True:
        page += 1
        print(f"\n📡 获取第 {page} 页 (offset={offset})...")

        try:
            data = fetch_collection(session, cookies, user_agent, collection_id, offset=offset)
        except Exception as e:
            print(f"❌ 获取失败: {e}")
            break

        if isinstance(data, dict) and "error" in data:
            print(f"❌ API 错误: {data['error']}")
            break

        items = data.get("data", [])
        if not items:
            print("📭 没有更多数据")
            break

        for item in items:
            url = item.get("url", "")
            if url and url in existing:
                skip_count += 1
                continue

            item_type = item.get("type", "answer")

            full_content, full_title = fetch_full_content(
                session, cookies, user_agent, url, item_type
            )

            if not full_content or len(full_content) < 50:
                fail_count += 1

            filename, markdown = convert_to_markdown(item, full_content, full_title)

            filepath = os.path.join(output_dir, f"{filename}.md")
            counter = 1
            while os.path.exists(filepath):
                filepath = os.path.join(output_dir, f"{filename}_{counter}.md")
                counter += 1

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(markdown)

            new_count += 1
            clen = len(full_content) if full_content else 0
            status = "✅" if clen > 50 else "⚠️"
            print(f"  {status} {filename} ({clen} chars)")

            time.sleep(delay)

        paging = data.get("paging", {})
        if paging.get("is_end", True):
            print("📄 已到最后一页")
            break

        offset += 20

    print(f"\n📊 结果: 新增 {new_count} 篇, 跳过 {skip_count} 篇（已存在）")
    if fail_count > 0:
        print(f"   ⚠️  {fail_count} 篇未获取到全文，仅保留摘要")
    return new_count
