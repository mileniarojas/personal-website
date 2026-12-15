# Milenia Rojas Mendoza: personal website

A single-page site (`index.html`) that renders everything from one data file (`site.json`).
No build step, no dependencies. It works on any static host, including GitHub Pages.

```
index.html   the page: layout, styles and code, plus a built-in copy of the data
site.json    all of the content (the file you edit most)
img/         photos used by the site
files/       downloadable files (the CV PDF)
tools/sync.py  keeps index.html's built-in copy of the data in step with site.json
```

## Put it online with GitHub Pages (free)

1. Create a new repository on GitHub (for example `milenia-site`).
   - Public is required for free GitHub Pages. Everything in the repo, including the CV PDF, will be public.
2. Upload these files, keeping the folder structure (drag and drop in the browser, or use git).
3. In the repo go to **Settings → Pages → Build and deployment**, choose **Deploy from a branch**, branch `main`, folder `/ (root)`, then Save.
4. After a minute the site is live at `https://<your-username>.github.io/<repo-name>/`.
   Name the repo `<your-username>.github.io` if you want the shorter `https://<your-username>.github.io/`.

Using git from a terminal:

```bash
cd milenia-site
git init -b main
git add .
git commit -m "Initial site"
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

## Everyday updates

1. Edit `site.json` (GitHub's web editor works: open the file and click the pencil icon).
2. Optional but tidy: run `python3 tools/sync.py` to refresh the copy built into `index.html`.
3. Commit. GitHub Pages republishes in about a minute.

Preview locally before pushing: `python3 -m http.server 8000`, then open http://localhost:8000.
Opening `index.html` by double-click also works, but the browser then shows only the built-in data, not `site.json`.

## Where things live in `site.json`

| What to change | Where |
| --- | --- |
| Page headings and intro text | `pages.work.<tab>` (for example `pages.work.resources`, `pages.work.podcast`) |
| Home-page hero line | `pages.work.home.intro` |
| Home timeline extras | `data.timeline` (label, kind, `start`/`end` as `YYYY-MM`) |
| Experience and case studies | `data.experience`, `data.cases` |
| Research path | `data.researchPath` |
| Publications | `data.pubs` and related lists |
| Awards, fellowships and press | `data.awards`, `data.press` |
| Podcast episodes and highlights | `data.episodes`, `data.podcastInfo`, `data.podcastLink` |
| Student resources | `data.resources` (`kind` is one of Scholarships, Fellowships, College access, Guides & support) |
| Personal-side tabs shown or hidden | `layout.nav.life` (`"show": false` hides a tab) |

Tip: search the file for a phrase you can see on the page to find where it lives.

## Photos

Put image files in `img/` and refer to them in `site.json` as `"img/your-photo.jpg"`.
Resize to about 1800 px on the long side to keep pages fast.
The current photos are placeholders: replace `img/*.jpg` and update the paths under `pages.home` (`heroPhoto`, `collage`).

## About the "Edit site" button

While the site was hosted inside Claude it had a built-in "Edit site" panel. That panel only appears inside a Claude
account, so on GitHub Pages you edit `site.json` instead (see above). You can also give `site.json` and `index.html` to
Claude (or any editor) and ask for changes, then commit the result.

## Things worth checking before sharing widely

- Placeholder photos in `img/` are not yours. Replace them.
- Claims to confirm against your CV: the Microsoft/OpenMinds wording, the H2IVE role title, and the Kreider/round-robin summary.
- Resource links and deadlines on the Resources tab change over time.
