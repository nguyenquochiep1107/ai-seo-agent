from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parents[5] / "Agent đi backlink SEO"))

import wordpress_publisher as publisher


_, token = publisher._load_publisher_context()
payload, status = publisher._get_json(
    f"{publisher.POSTS_ENDPOINT}2394?context=edit&fields=ID,site_ID,title,status,URL,slug,content,modified",
    token,
)
content = str(payload.get("content", ""))
visible = re.sub(r"<[^>]+>", " ", html.unescape(content))
visible = re.sub(r"\s+", " ", visible).strip()
words = re.findall(r"[\wÀ-ỹ]+(?:[’'][\wÀ-ỹ]+)?", visible, flags=re.UNICODE)
image_urls = re.findall(r'<img\b[^>]*src=["\']([^"\']+)', content, flags=re.IGNORECASE)

print(
    json.dumps(
        {
            "http_status": status,
            "post_id": payload.get("ID"),
            "site_id": payload.get("site_ID"),
            "status": payload.get("status"),
            "title": payload.get("title"),
            "url": payload.get("URL"),
            "slug": payload.get("slug"),
            "visible_word_count": len(words),
            "h2_count": len(re.findall(r"<h2\b", content, flags=re.IGNORECASE)),
            "h3_count": len(re.findall(r"<h3\b", content, flags=re.IGNORECASE)),
            "figure_count": len(re.findall(r"<figure\b", content, flags=re.IGNORECASE)),
            "image_count": len(image_urls),
            "image_urls": image_urls,
            "target_link_count": content.count(
                "https://fuwa.com.vn/eco-enzyme-fuwa3e-vai-tro-cong-thuc/"
            ),
            "anchor_exact_count": content.count(">eco enzyme fuwa3e</a>"),
            "nofollow_count": len(
                re.findall(r"rel=[\"'][^\"']*nofollow", content, flags=re.IGNORECASE)
            ),
            "modified": payload.get("modified"),
            "token_or_secret_recorded": False,
        },
        ensure_ascii=False,
        indent=2,
    )
)
