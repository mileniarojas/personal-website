// Playwright check for the professional-site restructure. Run: node tests/check-restructure.js (server on :8765)
const { chromium } = require('playwright');
const BASE = process.env.BASE || 'http://localhost:8765/';
const fails = [];
const ok = (c, m) => { if (!c) fails.push(m); };
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/spotify|Failed to load resource/i.test(m.text())) errs.push(m.text()); });
  await p.goto(BASE); await p.waitForTimeout(800);
  const labels = await p.$$eval('.links.work-only a', as => as.filter(a => a.offsetParent).map(a => a.textContent.trim()));
  ok(JSON.stringify(labels) === JSON.stringify(['Home', 'Research', 'Industry', 'Community', 'Podcast', 'Awards & News', 'For Students', 'Contact']), 'nav labels: ' + JSON.stringify(labels));
  const toc = await p.$$eval('#tab-home .pw-toc', as => as.map(a => a.dataset.tab));
  ok(JSON.stringify(toc) === JSON.stringify(['research', 'experience', 'impact', 'podcast', 'awards', 'resources']), 'home toc: ' + JSON.stringify(toc));
  ok(await p.$('#tab-home a[data-tab="contact"]'), 'home contact link');
  ok(await p.$('#tab-home img.lab-portrait[src*="me-portrait"]'), 'home portrait');
  ok(await p.$('footer a[data-tab="contact"]'), 'footer contact link');
  const visible = async (hash) => { await p.goto(BASE + '#' + hash); await p.waitForTimeout(400); return p.evaluate(() => [...document.querySelectorAll('.panel')].filter(x => !x.hidden).map(x => x.dataset.tab)); };
  ok(JSON.stringify(await visible('publications')) === '["research"]', '#publications -> research');
  ok(await p.$('#tab-research #research-publications .lab-pub'), 'publication cards shown');
  ok(await p.$('#tab-research #research-publications .rs-talks'), 'talks shown');
  ok(JSON.stringify(await visible('research')) === '["research"]' && !(await p.$('#tab-research .rs-tabs')), 'research has no sub-tabs');
  ok((await p.$$('#tab-research details.lab-deep')).length >= 6, 'chapters merged into research');
  ok(JSON.stringify(await visible('nifeco-rde')) === '["research"]' && await p.waitForTimeout(600).then(() => p.$eval('#deep-fundamentals', d => d.open)).catch(() => false), 'old chapter link opens its section');
  for (const [h, t] of [['contact', 'contact'], ['impact', 'impact'], ['resources', 'resources'], ['experience', 'experience'], ['podcast', 'podcast']]) ok(JSON.stringify(await visible(h)) === JSON.stringify([t]), `#${h} -> ${t}`);
  ok(await p.$('#tab-podcast iframe[src*="open.spotify.com/embed/show/5zJWIeiaqXqe5r1tQQzyUE"]'), 'spotify iframe');
  ok(await p.$('#tab-podcast a[href*="open.spotify.com/show/5zJWIeiaqXqe5r1tQQzyUE"]'), 'spotify button');
  ok(!(await p.$('#tab-experience #honors')), 'no honors on industry');
  const m = await b.newPage({ viewport: { width: 390, height: 844 } });
  for (const h of ['home', 'research', 'podcast']) { await m.goto(BASE + '#' + h); await m.waitForTimeout(400); const [sw, iw] = await m.evaluate(() => [document.documentElement.scrollWidth, innerWidth]); ok(sw <= iw, `no h-scroll at 390 on ${h} (${sw}>${iw})`); }
  { await m.goto(BASE + '#resources'); await m.waitForTimeout(400); const [nsw, ncw] = await m.$eval('.links.work-only', e => [e.scrollWidth, e.clientWidth]); ok(nsw <= ncw, `phone menu fits (${nsw}>${ncw})`); }
  { const q = await b.newPage({ viewport: { width: 1280, height: 900 } }); await q.route(/spotify/, r => r.abort()); await q.goto(BASE + '#podcast'); await q.waitForTimeout(500);
    const btn = q.locator('#tab-podcast a[href*="open.spotify.com/show/"]'); ok(await btn.isVisible(), 'spotify button visible when embed blocked');
    const [by, fy] = await q.evaluate(() => [document.querySelector('#tab-podcast a[href*="open.spotify.com/show/"]').getBoundingClientRect().top, document.querySelector('#tab-podcast .pw-spotify').getBoundingClientRect().top]); ok(by < fy, 'spotify button above player'); await q.close(); }
  if (process.env.SHOTS) { await p.goto(BASE + '#home'); await p.waitForTimeout(500); await p.screenshot({ path: process.env.SHOTS + '/home.png', fullPage: true }); await p.goto(BASE + '#podcast'); await p.waitForTimeout(1500); await p.screenshot({ path: process.env.SHOTS + '/podcast.png', fullPage: true }); await m.goto(BASE + '#home'); await m.waitForTimeout(400); await m.screenshot({ path: process.env.SHOTS + '/home-phone.png', fullPage: true }); }
  ok(errs.length === 0, 'console errors: ' + errs.join(' | '));
  await b.close();
  if (fails.length) { console.log('FAIL\n- ' + fails.join('\n- ')); process.exit(1); } console.log('PASS (all checks)');
})();
