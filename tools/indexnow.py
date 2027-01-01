#!/usr/bin/env python3
"""Tells Yandex and Bing about new and changed pages (IndexNow). A push sends every page, a scheduled run only today's ones."""
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

CFG = json.loads((Path(__file__).resolve().parents[1] / "site" / "site.json").read_text(encoding="utf-8"))
HOST = "aviamastersgh.github.io"
SITE, KEY = f"https://{HOST}/{CFG['repo']}/", CFG["indexnow"]


def get(url):
    return urllib.request.urlopen(url, timeout=20).read().decode()


def main():
    now = datetime.now(timezone.utc)
    scheduled = os.environ.get("GITHUB_EVENT_NAME") == "schedule"
    if scheduled and now.hour >= 12:
        return print("not the morning run, skipped")
    urls = [u for u, d in re.findall(r"<loc>([^<]+)</loc><lastmod>([\d-]+)", get(SITE + "sitemap.xml")) if not scheduled or d == now.strftime("%Y-%m-%d")]
    if not urls or get(f"{SITE}{KEY}.txt").strip() != KEY:
        return print("nothing to send")
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{SITE}{KEY}.txt", "urlList": urls}).encode()
    for name, url in (("Yandex", "https://yandex.com/indexnow"), ("Bing", "https://www.bing.com/indexnow")):
        try:
            code = urllib.request.urlopen(urllib.request.Request(url, body, {"Content-Type": "application/json; charset=utf-8"}), timeout=30).status
        except urllib.error.HTTPError as e:
            code = e.code
        except OSError as e:
            code = e
        print(name, len(urls), "pages:", code)


if __name__ == "__main__":
    main()
