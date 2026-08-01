"""Cookie 管理：从 Chrome 提取、缓存、加载、清除。"""

import json
import os
from datetime import datetime

COOKIE_CACHE_PATH = os.path.expanduser("~/.zhihu_cookies_cache.json")


def save_cookies_cache(cookies: dict) -> None:
    """缓存 cookies 到文件，后续运行无需再访问 Keychain。"""
    cache = {
        "cookies": cookies,
        "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": "chrome",
    }
    try:
        with open(COOKIE_CACHE_PATH, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
        print(f"💾 Cookies 已缓存到 {COOKIE_CACHE_PATH}")
    except Exception as e:
        print(f"⚠️  无法缓存 cookies: {e}")


def load_cookies_cache() -> dict | None:
    """从缓存文件读取 cookies。"""
    if not os.path.exists(COOKIE_CACHE_PATH):
        return None
    try:
        with open(COOKIE_CACHE_PATH, "r", encoding="utf-8") as f:
            cache = json.load(f)
        cookies = cache.get("cookies", {})
        if cookies.get("z_c0"):
            saved_at = cache.get("saved_at", "unknown")
            print(f"📂 从缓存加载 cookies（保存于 {saved_at}）")
            return cookies
    except Exception:
        pass
    return None


def clear_cookies_cache() -> None:
    """Cookie 过期时清除缓存。"""
    try:
        if os.path.exists(COOKIE_CACHE_PATH):
            os.remove(COOKIE_CACHE_PATH)
            print("🗑️  已清除过期的 cookie 缓存")
    except Exception:
        pass


def extract_cookies_from_browser() -> dict | None:
    """通过 browser-cookie3 从 Chrome 提取 cookies（需要 Keychain 权限）。"""
    try:
        import browser_cookie3
    except ImportError:
        print("❌ 缺少依赖 browser-cookie3，请运行: pip install browser-cookie3")
        return None
    except Exception as e:
        print(f"❌ 无法加载 browser-cookie3: {e}")
        return None

    try:
        cj = browser_cookie3.chrome(domain_name="zhihu.com")
    except PermissionError:
        print("❌ 无法读取 Chrome cookies（文件被锁定）")
        print("   Windows 用户请先关闭 Chrome 浏览器再重试")
        return None
    except Exception as e:
        print(f"❌ 无法读取 Chrome cookies: {e}")
        print("   请确保 Chrome 已安装且已登录知乎")
        return None

    cookies = {}
    for cookie in cj:
        cookies[cookie.name] = cookie.value

    return cookies if cookies else None


def load_cookies(force_refresh: bool = False) -> dict:
    """加载 cookies：优先��缓存，缓存不存在或强制刷新时从 Chrome 提取。"""
    import sys
    import os as _os

    # 1. 尝试缓存
    if not force_refresh:
        cached = load_cookies_cache()
        if cached and cached.get("z_c0"):
            print(f"🔑 加载了 {len(cached)} 个知乎 cookies（来自缓存）")
            return cached
        elif cached:
            print("⚠️  缓存的 cookies 缺少 z_c0，尝试重新提取...")

    # 2. 从 Chrome 提取
    print("🔑 从 Chrome 提取 cookies...")
    cookies = extract_cookies_from_browser()

    if not cookies:
        # 3. 最后手段：用旧缓存（哪怕可能过期）
        if not force_refresh:
            cached = load_cookies_cache()
            if cached:
                print("⚠️  无法从浏览器提取 cookies，使用旧缓存（可能已过期）")
                return cached
        print("❌ 无法获取知乎 cookies")
        print("   请在终端中运行一次以提取 cookies：")
        print(f"   zhihu-sync --refresh-cookies")
        sys.exit(1)

    print(f"🔑 从 Chrome 加载了 {len(cookies)} 个知乎 cookies")

    if "z_c0" not in cookies:
        print("⚠️  警告: 未找到 z_c0 cookie，可能未登录知乎或登录已过期")

    # 4. 缓存
    save_cookies_cache(cookies)

    return cookies
