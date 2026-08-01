"""CLI 入口 — zhihu-sync 命令。"""

import argparse
import json
import os
import platform
import sys
import time
from datetime import datetime

import requests

from .cookies import load_cookies
from .api import fetch_collection
from .sync import sync_collection

_PLATFORM_UA = {
    "Darwin": "(Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko)",
    "Windows": "(Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)",
    "Linux": "(X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko)",
}
_os_key = platform.system()
_ua_platform = _PLATFORM_UA.get(_os_key, _PLATFORM_UA["Windows"])
USER_AGENT = f"Mozilla/5.0 {_ua_platform} Chrome/150.0.0.0 Safari/537.36"


def _get_session() -> requests.Session:
    session = requests.Session()
    session.trust_env = False
    return session


def main():
    # 全局禁用代理
    os.environ["NO_PROXY"] = "*"
    os.environ["no_proxy"] = "*"

    parser = argparse.ArgumentParser(
        description="知乎收藏夹增量同步工具 — 将收藏内容下载为本�� Markdown 文件",
    )
    parser.add_argument(
        "--config", "-c",
        help="JSON 配置文件路径（含 collections 和 output_dir）",
    )
    parser.add_argument(
        "--collection-id",
        help="单个收藏夹 ID（可与 --name 配合使用，不需要 --config）",
    )
    parser.add_argument(
        "--name", "-n",
        default="默认收藏夹",
        help="收藏夹名称（配合 --collection-id 使用，默认: 默认收藏夹）",
    )
    parser.add_argument(
        "--output-dir", "-o",
        help="输出目录（覆盖配置文件中的 output_dir）",
    )
    parser.add_argument(
        "--delay", "-d",
        type=float,
        default=3,
        help="请求间隔秒数（默认: 3）",
    )
    parser.add_argument(
        "--refresh-cookies", "-r",
        action="store_true",
        help="强制从 Chrome 重新提取 cookies",
    )
    args = parser.parse_args()

    # 加载配置
    if args.config:
        if not os.path.exists(args.config):
            print(f"❌ 配置文件不存在: {args.config}")
            sys.exit(1)
        with open(args.config, "r", encoding="utf-8") as f:
            config = json.load(f)
        collections = config["collections"]
        output_base = args.output_dir or config.get("output_dir", "")
        delay = args.delay if args.delay != 3 else config.get("request_delay", args.delay)
    elif args.collection_id:
        collections = [{"id": args.collection_id, "name": args.name}]
        output_base = args.output_dir or "."
        delay = args.delay
    else:
        print("❌ 请指定 --config 或 --collection-id")
        print("示例:")
        print("  zhihu-sync --config my_config.json")
        print("  zhihu-sync --collection-id 686389221 --name 我的收藏 --output-dir ~/Obsidian")
        sys.exit(1)

    if not output_base:
        print("❌ 未指定输出目录，请使用 --output-dir 或在配置文件中设置 output_dir")
        sys.exit(1)

    print(f"{'=' * 60}")
    print(f"🕐 知乎收藏夹增量同步 — rl-zhihu-sync v1.0.0")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📂 输出根目录: {output_base}")
    print(f"📚 收藏夹数量: {len(collections)}")
    print(f"{'=' * 60}")

    cookies = load_cookies(force_refresh=args.refresh_cookies)
    session = _get_session()

    print("\n🔌 测试 API 连通性...")
    try:
        test_data = fetch_collection(
            session, cookies, USER_AGENT, collections[0]["id"], offset=0, limit=1
        )
        test_items = test_data.get("data", [])
        print(f"   ✅ API 连通，测试获取到 {len(test_items)} 条数据")
    except Exception as e:
        print(f"   ❌ API 测试失败: {e}")
        sys.exit(1)

    total_new = 0
    for i, collection in enumerate(collections, 1):
        print(f"\n[{i}/{len(collections)}] 处理中...")
        new_count = sync_collection(
            session, cookies, USER_AGENT, collection, output_base, delay
        )
        total_new += new_count
        if i < len(collections):
            time.sleep(delay)

    print(f"\n{'=' * 60}")
    print(f"✅ 同步完成！共新增 {total_new} 篇")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
