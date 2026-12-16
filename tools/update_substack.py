#!/usr/bin/env python3
"""Pull posts from your Substack into the Perspectives tab.

Reads data.substack (e.g. "https://yourname.substack.com") from site.json,
downloads its public RSS feed, and stores the posts in data.perspectives
(newest first). Posts you added by hand (without "source": "substack") are kept.

Run from the repo root:   python3 tools/update_substack.py
Testing without network:  python3 tools/update_substack.py --feed-file feed.xml
Then run tools/sync.py, commit and push (the GitHub workflow does all of this daily).
"""
import html, json, pathlib, re, sys, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

root = pathlib.Path(__file__).resolve().parent.parent
site = json.loads((root / "site.json").read_text(encoding="utf-8"))
base = str(site.get("data", {}).get("substack") or "").strip().rstrip("/")

if "--feed-file" in sys.argv:
    xml = pathlib.Path(sys.argv[sys.argv.index("--feed-file") + 1]).read_bytes()
elif not base:
    print("No Substack URL set (data.substack is empty); nothing to do.")
    sys.exit(0)
else:
    req = urllib.request.Request(base + "/feed", headers={"User-Agent": "personal-website-feed-reader"})
    xml = urllib.request.urlopen(req, timeout=30).read()

def clean(t, n=220):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t or ""))
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[: n].rsplit(" ", 1)[0] + "…"

posts = []
for it in ET.fromstring(xml).iter("item"):
    title = (it.findtext("title") or "").strip()
    link = (it.findtext("link") or "").strip()
    if not title or not link:
        continue
    date = ""
    try:
        date = parsedate_to_datetime(it.findtext("pubDate") or "").strftime("%b %-d, %Y")
    except Exception:
        pass
    posts.append({"title": title, "teaser": clean(it.findtext("description")), "date": date,
                  "link": link, "published": True, "source": "substack"})

data = site.setdefault("data", {})
manual = [p for p in data.get("perspectives", []) if p.get("source") != "substack"]
data["perspectives"] = posts + manual
(root / "site.json").write_text(json.dumps(site, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Stored {len(posts)} Substack post(s); kept {len(manual)} hand-added item(s).")
