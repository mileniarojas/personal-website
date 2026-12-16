#!/usr/bin/env python3
"""Pull every Hydrogen Innovators Podcast episode into the Podcast tab.

Downloads the show's public Buzzsprout RSS feed and stores the episodes in
data.episodes (newest first), each linking to its Buzzsprout episode page.

Run from the repo root:   python3 tools/update_podcast.py
Testing without network:  python3 tools/update_podcast.py --feed-file feed.xml
Then run tools/sync.py, commit and push (the GitHub workflow does all of this daily).
"""
import json, pathlib, re, sys, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://feeds.buzzsprout.com/2121087.rss"
root = pathlib.Path(__file__).resolve().parent.parent
site = json.loads((root / "site.json").read_text(encoding="utf-8"))

if "--feed-file" in sys.argv:
    xml = pathlib.Path(sys.argv[sys.argv.index("--feed-file") + 1]).read_bytes()
else:
    req = urllib.request.Request(FEED, headers={"User-Agent": "personal-website-feed-reader"})
    xml = urllib.request.urlopen(req, timeout=30).read()

eps = []
for it in ET.fromstring(xml).iter("item"):
    raw = re.sub(r"\s+", " ", it.findtext("title") or "").strip()
    if not raw:
        continue
    parts = [p.strip() for p in raw.split("|")]
    num = re.sub(r"(?i)^episode\s*", "", parts[0]) if len(parts) >= 3 else ""
    guest = parts[1] if len(parts) >= 3 else ""
    title = " | ".join(parts[2:]) if len(parts) >= 3 else raw
    enc = it.find("enclosure")
    link = (it.findtext("link") or "").strip()
    if not link and enc is not None:
        link = re.sub(r"\.mp3(\?.*)?$", "", enc.get("url", ""))
    date = ""
    try:
        date = parsedate_to_datetime(it.findtext("pubDate") or "").strftime("%b %Y")
    except Exception:
        pass
    eps.append({"num": num, "title": title, "guest": guest, "date": date, "link": link, "source": "buzzsprout"})

data = site.setdefault("data", {})
manual = [e for e in data.get("episodes", []) if e.get("source") != "buzzsprout"]
data["episodes"] = eps + manual
(root / "site.json").write_text(json.dumps(site, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Stored {len(eps)} podcast episode(s); kept {len(manual)} hand-added item(s).")
