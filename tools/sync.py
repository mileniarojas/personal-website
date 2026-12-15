#!/usr/bin/env python3
"""Copy site.json into index.html and bump its savedAt stamp.

Run from the repo root after editing site.json:   python3 tools/sync.py
Then commit and push. (The page also reads site.json directly when it is
hosted, so this step just keeps index.html's built-in copy up to date.)
"""
import json, re, time, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
site = json.loads((root / "site.json").read_text(encoding="utf-8"))   # fails loudly if the JSON is broken
site["savedAt"] = int(time.time() * 1000)
(root / "site.json").write_text(json.dumps(site, ensure_ascii=False, indent=1), encoding="utf-8")

html = (root / "index.html").read_text(encoding="utf-8")
pat = re.compile(r'(<script type="application/json" id="site-data">)(.*?)(</script>)', re.S)
if not pat.search(html):
    raise SystemExit("Could not find the site-data block in index.html")
blob = json.dumps(site, ensure_ascii=False).replace("</", "<\\/")
html = pat.sub(lambda m: m.group(1) + blob + m.group(3), html, count=1)
(root / "index.html").write_text(html, encoding="utf-8")
print("Synced site.json into index.html")
