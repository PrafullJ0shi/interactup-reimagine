"""Check every external link in index.html and immersion.html and report its HTTP status.

Run:  python scripts/check_links.py
Uses only the standard library. Exit code 1 if any link returns 4xx/5xx.
"""
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (link check)"}


def status(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if method == "GET" or e.code not in (403, 405):
                return e.code
        except Exception as e:  # network errors
            if method == "GET":
                return f"error: {e.__class__.__name__}"
    return "unknown"


def main():
    html = "".join((ROOT / p).read_text(encoding="utf-8") for p in ("index.html", "immersion.html"))
    links = sorted(set(re.findall(r'href="(https?://[^"]+)"', html)))
    bad = 0
    for url in links:
        s = status(url.replace("&amp;", "&"))
        ok = isinstance(s, int) and s < 400
        bad += not ok
        print(f"{'ok ' if ok else 'BAD'}  {s}  {url}")
    print(f"\n{len(links)} links, {bad} failing")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
