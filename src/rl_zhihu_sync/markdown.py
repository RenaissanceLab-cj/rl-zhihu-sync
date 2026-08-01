"""HTML 清洗与 Markdown 转换。"""

import re


def html_to_markdown(html_text: str) -> str:
    """将知乎 HTML 正文转换为 Markdown。"""
    if not html_text:
        return ""

    # 移除 noscript
    html_text = re.sub(r"<noscript>.*?</noscript>", "", html_text, flags=re.DOTALL)

    # 图片：data-original / src
    html_text = re.sub(
        r'<img[^>]*?(?:data-original|data-default-watermark-src|src)="([^"]*)"[^>]*/?>',
        r"\n![](\1)\n",
        html_text,
    )

    # 换行
    html_text = re.sub(r"<br\s*/?>", "\n", html_text)
    html_text = re.sub(r"</p>", "\n\n", html_text)
    html_text = re.sub(r"</h[1-6]>", "\n\n", html_text)
    html_text = re.sub(r"</li>", "\n", html_text)
    html_text = re.sub(r"</blockquote>", "\n", html_text)

    # 标题
    for i in range(1, 7):
        html_text = re.sub(rf"<h{i}[^>]*>", "#" * i + " ", html_text)

    # 粗体
    html_text = re.sub(r"<(?:b|strong)[^>]*>", "**", html_text)
    html_text = re.sub(r"</(?:b|strong)>", "**", html_text)

    # 斜体
    html_text = re.sub(r"<(?:i|em)[^>]*>", "*", html_text)
    html_text = re.sub(r"</(?:i|em)>", "*", html_text)

    # 列表项
    html_text = re.sub(r"<li[^>]*>", "- ", html_text)

    # 链接
    html_text = re.sub(
        r'<a[^>]*href="([^"]*)"[^>]*>(.*?)</a>',
        r"[\2](\1)",
        html_text,
    )

    # 引用
    html_text = re.sub(r"<blockquote[^>]*>", "> ", html_text)

    # 剩余标签全部清除
    html_text = re.sub(r"<[^>]+>", "", html_text)

    # HTML 实体解码
    html_text = html_text.replace("&amp;", "&")
    html_text = html_text.replace("&lt;", "<")
    html_text = html_text.replace("&gt;", ">")
    html_text = html_text.replace("&quot;", '"')
    html_text = html_text.replace("&#39;", "'")
    html_text = re.sub(r"&nbsp;", " ", html_text)

    # 清理多余空行
    html_text = re.sub(r"\n{3,}", "\n\n", html_text)
    html_text = html_text.strip()

    return html_text
