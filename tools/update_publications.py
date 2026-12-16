#!/usr/bin/env python3
"""Refresh publications in site.json from OpenAlex (a free, open index of research papers).

Google Scholar has no API and blocks automated reading, so this uses OpenAlex, which lists
the same papers. It:
  * adds citation counts to every paper it finds,
  * marks a paper "Peer-reviewed" (with its DOI, journal and final title) once it is published,
  * adds any new paper or preprint it finds that isn't on the site yet.
Nothing is ever deleted. Conference abstracts are skipped.

Run from the repo root:  python3 tools/update_publications.py && python3 tools/sync.py
"""
import json, pathlib, re, urllib.request

root = pathlib.Path(__file__).resolve().parent.parent
site = json.loads((root / "site.json").read_text(encoding="utf-8"))
author = site["data"].get("openalexAuthor") or "A5109766006"
url = (f"https://api.openalex.org/works?filter=author.id:{author}&per-page=200"
       "&select=doi,title,publication_year,type,primary_location,cited_by_count,authorships")
req = urllib.request.Request(url, headers={"User-Agent": "personal-website-publications-sync"})
works = json.load(urllib.request.urlopen(req, timeout=60))["results"]

KIND = {"article": "Peer-reviewed", "review": "Peer-reviewed", "letter": "Peer-reviewed", "preprint": "Preprint"}
def doi(s): return re.sub(r"^https?://(dx\.)?doi\.org/", "", (s or "").strip().lower())
def words(s): return {w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(w) > 3}
def similar(a, b):
    A, B = words(a), words(b)
    return len(A & B) / max(1, len(A | B))
def fmt_author(name):
    if re.search(r"rojas\s+mendoza", name, re.I): return "Rojas Mendoza, B. M."
    parts = name.replace(".", " ").split()
    if len(parts) < 2: return name
    return parts[-1] + ", " + " ".join(p[0] + "." for p in parts[:-1])

pubs = site["data"]["publications"]
changed = 0
for w in works:
    kind = KIND.get(w.get("type"))
    if not kind or not w.get("title"): continue
    d = doi(w.get("doi"))
    src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
    match = next((p for p in pubs if d and doi(p.get("link")) == d), None)
    if not match:
        cands = [p for p in pubs if not p.get("link") or p.get("kind") == "Preprint"]
        best = max(cands, key=lambda p: similar(p["title"], w["title"]), default=None)
        if best and similar(best["title"], w["title"]) >= 0.45 and not (best.get("kind") == "Preprint" and kind == "Preprint" and doi(best.get("link")) != d):
            match = best
    if match:
        before = json.dumps(match, sort_keys=True)
        match["cites"] = w.get("cited_by_count") or 0
        if kind == "Peer-reviewed" and match.get("kind") != "Peer-reviewed":
            match.update(kind="Peer-reviewed", title=w["title"], link=w.get("doi") or match.get("link", ""),
                         venue=src or match.get("venue", ""), year=w.get("publication_year") or match.get("year"))
        elif not match.get("link") and w.get("doi"):
            match["link"] = w["doi"]
        changed += json.dumps(match, sort_keys=True) != before
    else:
        pubs.insert(0, {"year": w.get("publication_year"), "kind": kind, "first": False, "featured": False,
                        "title": w["title"], "authors": "; ".join(fmt_author(a["author"]["display_name"]) for a in w.get("authorships", [])),
                        "venue": src, "link": w.get("doi") or "", "summary": "", "areas": [], "toc": "",
                        "cites": w.get("cited_by_count") or 0, "fromOpenAlex": True})
        changed += 1
        print("Added:", w["title"])

(root / "site.json").write_text(json.dumps(site, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(works)} works checked, {changed} publication entries updated")
