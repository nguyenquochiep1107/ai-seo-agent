from __future__ import annotations

import html
import re
from html.parser import HTMLParser
from pathlib import Path


class VisibleTextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.paragraphs: list[str] = []
        self._paragraph: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "p":
            self._paragraph = []

    def handle_data(self, data: str) -> None:
        self.parts.append(data)
        if self._paragraph is not None:
            self._paragraph.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "p" and self._paragraph is not None:
            self.paragraphs.append(" ".join(self._paragraph))
            self._paragraph = None


path = Path(__file__).with_name("DRAFT_BODY_TEMPLATE.html")
source = path.read_text(encoding="utf-8")
parser = VisibleTextParser()
parser.feed(source)
visible = re.sub(r"\s+", " ", " ".join(parser.parts)).strip()
visible = re.sub(r"__MEDIA_H2_[1-4]__", " ", visible)
words = re.findall(r"[\wÀ-ỹ]+(?:[’'][\wÀ-ỹ]+)?", visible, flags=re.UNICODE)
paragraph_words = [len(re.findall(r"[\wÀ-ỹ]+", item, flags=re.UNICODE)) for item in parser.paragraphs]
conclusion = parser.paragraphs[-1] if parser.paragraphs else ""
conclusion_words = len(re.findall(r"[\wÀ-ỹ]+", conclusion, flags=re.UNICODE))
print({
    "visible_word_count": len(words),
    "paragraph_count": len(parser.paragraphs),
    "longest_paragraph_words": max(paragraph_words, default=0),
    "conclusion_word_count": conclusion_words,
    "h2_count": len(re.findall(r"<h2\b", source)),
    "h3_count": len(re.findall(r"<h3\b", source)),
    "figure_count": len(re.findall(r"<figure\b", source)),
    "target_link_count": source.count("https://fuwa.com.vn/eco-enzyme-fuwa3e-vai-tro-cong-thuc/"),
    "placeholder_count": len(re.findall(r"__MEDIA_H2_[1-4]__", source)),
})
