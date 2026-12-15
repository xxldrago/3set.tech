#!/usr/bin/env python3
"""Extract readable text from saved HTML pages without third-party deps."""
import sys
from html.parser import HTMLParser
from pathlib import Path

BLOCK_TAGS = {
    "p", "div", "section", "article", "header", "footer", "main", "aside",
    "h1", "h2", "h3", "h4", "h5", "h6", "li", "ul", "ol", "table", "tr",
    "blockquote", "pre", "br", "hr", "figure", "figcaption", "nav",
}
SKIP_TAGS = {"script", "style", "noscript", "svg", "template"}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip_depth += 1
        elif tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS:
            self.skip_depth = max(0, self.skip_depth - 1)
        elif tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data):
        if self.skip_depth == 0:
            self.parts.append(data)


def extract(path: Path) -> str:
    parser = TextExtractor()
    parser.feed(path.read_text(encoding="utf-8", errors="replace"))
    lines = []
    for raw in "".join(parser.parts).splitlines():
        line = " ".join(raw.split())
        if line:
            lines.append(line)
    return "\n".join(lines) + "\n"


def main() -> int:
    for name in sys.argv[1:]:
        source = Path(name)
        target = source.with_suffix(".txt")
        text = extract(source)
        target.write_text(text, encoding="utf-8")
        print(f"{source.name} -> {target.name} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
