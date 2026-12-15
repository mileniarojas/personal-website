# Professional site restructure: design

## Why
Milenia feels the professional side has "too much going on". The goal is that a visitor understands who she is in seconds and can jump straight to the section they want.

## Goals
- Menu: Home · Research · Industry · Community · Podcast · Awards & News · For Students
- Home works like a table of contents: hero intro, one card per section (a sentence plus a link), a short contact strip.
- Research keeps its PhD chapter sub-pages. Publications becomes the last sub-page, and talks (already in the data, never shown) appear there.
- Industry (was "Experience"): internships and jobs, with teaching at the bottom. Honors move off this page because Awards & News already lists them.
- Community (was "Impact"): advocacy, mentorship, community building and activism.
- Podcast: an embedded Spotify show player that shows new episodes on its own. Show: https://open.spotify.com/show/5zJWIeiaqXqe5r1tQQzyUE. Keep a "Listen on Spotify" button as a fallback.
- Awards & News: unchanged.
- For Students (was "Resources"): unchanged content.
- Contact leaves the menu. It's reachable from the Home contact strip, the footer and the existing "Get in touch" buttons.

## Non-goals / anti-goals
- Don't delete any content data. Regrouping only.
- Don't break old links (#publications, #impact, #resources, #contact, #experience must still work).
- Don't change the personal ("life") side.

## Approaches
1. **Relabel and regroup inside the existing single page (chosen).** Keep the internal tab ids (experience, impact, resources) so the editor, saved layout and old links keep working, and change only the visible labels and what each page renders.
2. **Rename the tab ids too** (industry, community, students). The URLs are cleaner, but it needs alias plumbing and migration of editor schemas. Not worth it.
3. **Multi-page site.** A bigger rewrite that would break the in-place editor.

The podcast uses Spotify's official embed iframe, the only way to show new episodes automatically on a static site without a server. Spotify and RSS hosts can't be fetched from here, and an RSS feed fetched in the browser would hit CORS limits.

## Builder notes / my calls
- Home drops the "three pillars", stats strip and timeline strip from rendering. Their data is kept.
- Research: the Publications sub-tab is added to R_TABS/SUBS, and the standalone publications panel is removed. #publications routes to the sub-tab.
- Editor labels are updated to match the new names.
