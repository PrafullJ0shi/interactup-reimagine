"""Build index.html from src/index.template.html.

Inlines the streak-ladder SVG and renders the archive list from data/archive.json.
Run from the repo root:  python scripts/build.py
"""
import html
import json
from pathlib import Path

import build_diagram

ROOT = Path(__file__).resolve().parent.parent


def archive_items():
    items = json.loads((ROOT / "data" / "archive.json").read_text(encoding="utf-8"))
    out = []
    for it in items:
        kind = "video" if it["type"] == "video" else "poster"
        out.append(
            f'<li><span>{html.escape(it["tag"])}</span>'
            f'<a href="{html.escape(it["url"])}" rel="noopener">{html.escape(it["title"])}</a> '
            f'<small>({kind})</small></li>'
        )
    return "".join(out)


def main():
    tpl = (ROOT / "src" / "index.template.html").read_text(encoding="utf-8")
    page = tpl.replace("{{STREAK_SVG}}", build_diagram.svg()).replace("{{ARCHIVE}}", archive_items())
    assert "{{" not in page, "unreplaced placeholder"
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print(f"wrote index.html ({len(page.encode())} bytes)")


if __name__ == "__main__":
    main()
