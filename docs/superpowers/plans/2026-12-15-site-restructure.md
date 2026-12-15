# Professional Site Restructure Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Simplify the professional side to seven menu items with a table-of-contents Home, Publications under Research, and a live Spotify podcast player.

**Architecture:** Single-page static site. All rendering lives in `index.html` (`renderWork()`, `renderResearch()`, `renderExperience()`, `setTab()`), and content lives in `site.json`, which `tools/sync.py` embeds into `index.html`. Internal tab ids stay the same; only labels and rendered blocks change.

**Tech Stack:** Vanilla HTML/CSS/JS. Playwright (preinstalled) for checks. Python for sync.

**Spec:** `docs/superpowers/specs/2026-12-15-site-restructure-design.md`

## Global Constraints
- Menu labels, exactly: `Home`, `Research`, `Industry`, `Community`, `Podcast`, `Awards & News`, `For Students`.
- Spotify show id: `5zJWIeiaqXqe5r1tQQzyUE`. Embed URL: `https://open.spotify.com/embed/show/5zJWIeiaqXqe5r1tQQzyUE`. Show URL: `https://open.spotify.com/show/5zJWIeiaqXqe5r1tQQzyUE`.
- No content data is deleted from `site.json`.
- After any `site.json` edit, run `python3 tools/sync.py`.

## Review Focus
1. Old hash links (`#publications`, `#contact`, `#impact`, `#resources`, `#experience`) must still open the right page.
2. Spotify iframe blocked (offline or CSP): the "Listen on Spotify" button must still show.
3. Edit mode: `layout.nav.work` saved labels or order could override the new labels. It is null today, so nothing to migrate.
4. The research pager (Previous/Next) must reach Publications as the last chapter.
5. Phone width (390px): the menu and Home cards must not scroll horizontally.

All five are asserted in `check-restructure.js` (Task 1).

---

### Task 1: Restructure and verify

**Files:**
- Modify: `index.html`, `site.json`
- Test: scratchpad `check-restructure.js` (Playwright against `http://localhost:8765`)

- [ ] **Step 1: Write the failing check.** It asserts:
  - The visible `.links.work-only a` texts equal the 7 labels in order.
  - `#publications` shows the research panel with the publications subpane visible and `aria-current` on the rs-tab.
  - `#contact`, `#impact`, `#resources` and `#experience` each open their panel.
  - Home has 6 `.pw-toc` cards linking research/experience/impact/podcast/awards/resources.
  - The podcast panel has an `iframe[src*="open.spotify.com/embed/show/5zJWIeiaqXqe5r1tQQzyUE"]` and an `a[href*="open.spotify.com/show/"]`.
  - The experience panel has no `#honors`.
  - At 390px wide, `scrollWidth <= innerWidth`.
  - There are no console errors.
- [ ] **Step 2: Run it.** Expected: FAIL on the nav labels.
- [ ] **Step 3: Implement.**
  - Nav HTML: drop the publications and contact links, and relabel experience/impact/resources.
  - Remove `#tab-publications`. Add `publications: "research"` to SUBS and `["publications","Publications"]` to the end of R_TABS. Move the publications blocks (intro, list, plus a new "talks" block from `SITE.data.talks`) into an `rPubs()` sub-renderer ending in `rNext`.
  - Home blocks become hero, `toc` (6 `.pw-toc` cards from a `SECTIONS` const of `[tab, label, sentence]`), contact strip and quote.
  - Experience drops the `honors` block.
  - Podcast "about" block gets the iframe (height 352, `loading="lazy"`) and the Spotify button. Add `podcastSpotify` to `site.json`.
  - Footer gets a Contact link. Update editor SCHEMAS labels and the `phdProjects`/`pillars` tab selects.
  - Run `tools/sync.py`.
- [ ] **Step 4: Run the check.** Expected: PASS. Take a screenshot of Home and Podcast.
- [ ] **Step 5: Commit, push, and republish the Artifact.**
