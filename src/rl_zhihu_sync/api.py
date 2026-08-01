"""知乎 API 请求模块。"""

import re
import requests
from .cookies import clear_cookies_cache

API_VERSION = "3.0.40"


def _api_headers(user_agent: str) -> dict:
    return {
        "User-Agent": user_agent,
        "Accept": "application/json, text/plain, */*",
        "Referer": "https://www.zhihu.com/",
        "x-api-version": API_VERSION,
        "x-requested-with": "fetch",
    }


def fetch_collection(
    session: requests.Session,
    cookies: dict,
    user_agent: str,
    collection_id: str,
    offset: int = 0,
    limit: int = 20,
) -> dict:
    """获取收藏夹内容列表。"""
    url = f"https://www.zhihu.com/api/v4/collections/{collection_id}/contents"
    params = {"offset": offset, "limit": limit}
    resp = session.get(
        url, params=params, headers=_api_headers(user_agent), cookies=cookies, timeout=15
    )

    if resp.status_code == 401:
        clear_cookies_cache()
        raise Exception(
            "401 - Cookie 已过期，缓存已清除。请运行: zhihu-sync --refresh-cookies"
        )
    if resp.status_code == 403:
        raise Exception("403 Forbidden - 请求频率过高，请增加延迟时间")
    if resp.status_code != 200:
        raise Exception(f"HTTP {resp.status_code}: {resp.text[:200]}")

    return resp.json()


def fetch_full_content(
    session: requests.Session,
    cookies: dict,
    user_agent: str,
    item_url: str,
    item_type: str,
) -> tuple[str, str | None]:
    """根据收藏项的 URL 和类型，从知乎 API 获取全文内容。

    Returns:
        (content, title) — title 可能为 None（回答类型不需要单独标题）
    """
    headers = _api_headers(user_agent)

    if item_type in ("article", "zvideo"):
        match = re.search(r"/p/(\d+)", item_url)
        if match:
            post_id = match.group(1)
            resp = session.get(
                f"https://www.zhihu.com/api/v4/articles/{post_id}",
                headers=headers,
                cookies=cookies,
                timeout=15,
            )
            if resp.status_code == 200:
                data = resp.json()
                return data.get("content", ""), data.get("title", "")
            else:
                print(f"      ⚠️  文章 API 返回 {resp.status_code}，跳过全���获取")

    elif item_type == "answer":
        match = re.search(r"/answer/(\d+)", item_url)
        if match:
            answer_id = match.group(1)
            resp = session.get(
                f"https://www.zhihu.com/api/v4/answers/{answer_id}",
                params={"include": "content,excerpt,is_normal,voteup_count"},
                headers=headers,
                cookies=cookies,
                timeout=15,
            )
            if resp.status_code == 200:
                data = resp.json()
                return data.get("content", ""), None
            else:
                print(f"      ⚠️  回答 API 返回 {resp.status_code}，跳过全文获取")

    return "", None
