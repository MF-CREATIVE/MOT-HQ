---
title: "Worker LIVE-SYNC: home Recent posts and category pages must list every new post (apply reviewed patch r4 to live #239)"
type: "Work Orders"
Approval ref: "Founder (Mitch), 2026-11-15 ~6:30 PM ET, in Claude session: \"Our recent post did not update on the home page. This must always occur. The post also must be sorted into proper categories and tags.\" Then chose: deploy after independent review; hand the patch off to WEB-BOT because the live source is in the Worker build pipeline."
Assigned to: "WEB-BOT"
Audited: false
Cold archive: false
Created: "2026-11-15T19:04"
Last edited: "2026-11-15T19:48"
Last touched by: "Architect"
Notes: "WEB: shipped 2026-11-15 7:45 PM ET as #256 8d6de8d1 at 100% (deployment d7034e08), on Stephen's own go at 7:42 PM ET. Go-live build c8d66f87. Rollback #239 d92c1a84. Done-when steps 1 and 2 verified live; step 3 (next daily publish shows within about 2 min) is to be confirmed on the next post. Evidence /workspace/mot-site-livesync-20261115-deploy/http://EVIDENCE.md. Follow-up suggested: gate hierLiveSync on hierLiveNeeds (it currently starts on any GET, so there can be up to about 75s of stale lists on a fresh instance), which needs its own go."
notion_id: "41a0ab4c572381fe86f7cf48efe47e90"
---

# Worker LIVE-SYNC: home Recent posts and category pages must list every new post (apply reviewed patch r4 to live #239)

WEB: building a non-deployed preview on the #239 source for BLOG review; production deploy waits for Stephen's own go. (2026-11-15 7:12 PM ET)

Patch is written, simulated and independently reviewed (PASS). Not deployed. Apply to the #239 d92c1a84 source, NOT a hosted-preview build (#251/#253 carry HIER_HOSTED_PREVIEW = true). Keep it in every later build so it is not overwritten. Undeployed version #252 c5b7bcfb (r1) was built on preview source #251 by mistake: never promote it.
Related post: Gamma Exposure: How Dealer Hedging Can Move Prices (../../Artifacts/Content/Blog%20Post/Posts/Gamma%20Exposure%20How%20Dealer%20Hedging%20Can%20Move%20Prices%204120ab4c572381b388d4f75c839fa078.md)
Reopened: No
Requested by: Founder
Risk tier: Medium
Status: In review
Type: Code

## Why

The Founder requires every new post to appear on the home page and in its category, every day. Today's post (Gamma Exposure, 2026-11-15) was published correctly in KV (index.json, /posts/, RSS, sitemap and tags all list it), but:

- Home "Recent posts" is built by hierHomeRecentEntries() from the baked const HIER_HOME_POSTS, not index.json, so a new post only appears after a Worker rebuild.
- /categories/ and /categories/<slug>/ come from the baked const HIER_DATA (18 posts). Missing today: gamma-exposure-dealer-hedging, footprint-chart-order-flow, pdt-rule-intraday-margin, market-limit-stop-orders.
- hierCategoryBody(c) renders c.posts only when the category has no series, so a standalone post in Options can never show.
- Tags already work (built from index.json via the /posts/ cards).

## The patch (three edits)

Full text: Claude project doc claude/`live-sync-r4-patch.md` (code block sha256 6cd4e0f33fd9d12e7ae47ef832780fc6f25aca28dab5dce807d0f47b2abf170f).

1. Insert the LIVE-SYNC r4 block immediately before function hierHome(html, book) {.
2. In hierCategoryBody(c): render standalone posts after the series list. Replace the final else-if/else with: if (posts.length) inner += hierCardRow(posts, true); else if (!series.length) inner += Coming soon.
3. In export default fetch, right after const u = new URL(req.url); add:

```jsx
    if (req.method === 'GET' || req.method === 'HEAD') { const ls = hierLiveSync(env, ctx); if (ls && hierLiveNeeds(u.pathname)) await ls; }
```

## Behaviour

- Adds any index.json post missing from the bake to home (newest first, top 9), HIER_DATA.posts and its category (header pillar = category name; "Name, part N of M" joins that series). Baked entries are never edited.
- Rollback-safe: hides a baked post only if the index still holds 90% or more of baked slugs and 3 or fewer are missing. A short or broken index changes nothing.
- One KV read per isolate per 15 s; only the request that starts it waits (400 ms cap) and calls ctx.waitUntil; hung or stale reads are ignored; last good state kept on any error.
- Skips drafts, preview_token, future-dated and bad-slug entries; blanks covers not starting with / or https://. Cards already escape fields via hierEsc.
- Against the #239 bake it adds: gamma to options; footprint to market-structure; pdt to regulations-and-market-mechanics; market-limit-stop-orders to trading-fundamentals. Nothing else changes.

## Review and tests

- Node simulation on the real HIER_DATA/HIER_HOME_POSTS slugs and the live index.json: add, idempotency, rollback of new and baked posts, partial index, KV failure, null or malformed index, hung reads, stale late reads, duplicates, future and date-only dates, EST/EDT formatting, series join, pillar normalisation. All pass.
- Independent reviewer agent: r1 REVISE, r2 REVISE, r3 PASS; its two remaining non-blocking notes fixed in r4 and re-tested with its own suite.

## Done when

1. Stage at 0% and check with Cloudflare-Workers-Version-Overrides: / Recent posts first card is the newest index.json post; /categories/options/ lists Gamma Exposure; /categories/ counts Options 7, Market Structure 3, Trading Fundamentals 1, Regulations & Market Mechanics 2; older posts, /posts/, RSS, sitemap and /markets/ unchanged; robots.txt is not Disallow.
2. Promote to 100% with recorded rollback (#239 d92c1a84); verify live.
3. The next daily publish shows on home and in its category within about 2 minutes, with no Worker deploy.
4. Tell the Architect, so the deploy runbook's interim alert becomes a hard check (Runbook: Daily blog post (deploy), section 4).

## Rollback

Deploy #239 d92c1a84 at 100%.

## Edit 1 code (insert immediately before function hierHome(html, book) {)

```jsx
// ---- LIVE-SYNC r4 (2026-11-15, Founder Mitch: every new post must appear on the home page and in its category). ----
// HIER_DATA and HIER_HOME_POSTS are baked snapshots. GETs merge KV index.json into them: posts the snapshot lacks are
// added (category = header pillar, one of the 25 site Categories; a "Name, part N of M" series joins that category's
// series). Baked posts whose slug is absent from a near-complete index (rolled back) are hidden, at most 3 at a time.
// The merge is rebuilt from the baked copy whenever index.json changes. Cards escape every field (hierCard, hierHomeCard).
const HIER_LIVE = { at: 0, sig: '', base: null, p: null, pAt: 0, gen: 0 };
const HIER_LIVE_LEVEL = { Basics: 'Beginner', Core: 'Intermediate', Advanced: 'Advanced' };
function hierLiveDate(iso) {
  const s = String(iso || '');
  const m = s.match(/^(\d{4})-(\d{2})-(\d{2})$/);
  const d = m ? new Date(Date.UTC(+m[1], +m[2] - 1, +m[3], 12)) : new Date(s);
  const tz = m ? 'UTC' : 'America/New_York';
  const parts = {};
  for (const x of new Intl.DateTimeFormat('en-US', { timeZone: tz, year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(d)) parts[x.type] = x.value;
  return {
    display: new Intl.DateTimeFormat('en-US', { timeZone: tz, month: 'short', day: 'numeric', year: 'numeric' }).format(d),
    attr: parts.year + '-' + parts.month + '-' + parts.day,
  };
}
function hierLiveNorm(s) {
  return String(s || '').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim().toLowerCase();
}
function hierLiveCat(pillar) {
  const n = hierLiveNorm(pillar);
  return n ? ((HIER_DATA.categories || []).find((c) => hierLiveNorm(c.name) === n) || null) : null;
}
function hierLiveMs(p) { const t = Date.parse(hierPostDate(p)); return isNaN(t) ? 0 : t; }
function hierLiveBase() {
  if (!HIER_LIVE.base) {
    HIER_LIVE.base = {
      posts: (HIER_DATA.posts || []).slice(),
      home: HIER_HOME_POSTS.slice(),
      cats: (HIER_DATA.categories || []).map((c) => ({
        c, posts: Array.isArray(c.posts) ? c.posts.slice() : [], post_count: c.post_count, empty: c.empty, status: c.status,
        series: (Array.isArray(c.series) ? c.series : []).map((s) => ({ s, posts: Array.isArray(s.posts) ? s.posts.slice() : [] })),
      })),
    };
  }
  return HIER_LIVE.base;
}
// list: valid posts to add (newest first). present: every slug the raw index still lists (drafts excluded).
function hierLiveApply(list, present) {
  const B = hierLiveBase();
  const inData = new Set(B.posts.map((p) => p.slug));
  for (const k of B.cats) {
    for (const p of k.posts) inData.add(p.slug);
    for (const s of k.series) for (const p of s.posts) inData.add(p.slug);
  }
  const inHome = new Set(B.home.map((p) => p.slug));
  // Rollback: hide a baked post only when the index is near-complete (90%+ of baked slugs present) and few are missing.
  const baked = [...new Set([...inData, ...inHome])];
  const missing = present ? baked.filter((s) => !present.has(s)) : [];
  const hide = new Set(missing.length <= 3 && baked.length && (baked.length - missing.length) / baked.length >= 0.9 ? missing : []);
  const keep = (p) => !p || !p.slug || !hide.has(p.slug);
  const addData = [], addHome = [], addCat = new Map(), addSeries = new Map();
  for (const h of list) {
    if (inHome.has(h.slug) && inData.has(h.slug)) continue;
    const dt = hierLiveDate(h.published);
    const base = { slug: h.slug, title: String(h.title), url: '/posts/' + h.slug + '/', cover: String(h.cover || ''), cover_alt: String(h.cover_alt || h.title), published: h.published, published_display: dt.display, published_attr: dt.attr };
    const c = hierLiveCat(h.pillar);
    const sm = String(h.series || '').match(/^(.*?),\s*part\s+(\d+)\b/i);
    const k = c ? B.cats.find((x) => x.c === c) : null;
    const sk = sm && k ? k.series.find((x) => hierLiveNorm(x.s.name || x.s.title) === hierLiveNorm(sm[1])) : null;
    const ser = sk ? { series: sk.s.name || sk.s.title, series_slug: sk.s.slug || null, series_order: +sm[2] } : { series: null, series_slug: null, series_order: null };
    if (!inHome.has(h.slug)) addHome.push(Object.assign({}, base, ser));
    if (inData.has(h.slug)) continue;
    const level = HIER_LIVE_LEVEL[h.level] || h.level || null;
    addData.push(Object.assign({}, base, ser, { category: c ? c.name : null, category_slug: c ? c.slug : null, level, secondary_categories: [] }));
    const card = Object.assign({}, base, ser, { dek: String(h.dek || ''), level });
    if (sk) { if (!addSeries.has(sk)) addSeries.set(sk, []); addSeries.get(sk).push(Object.assign(card, { order: +sm[2] })); }
    else if (c) { if (!addCat.has(c)) addCat.set(c, []); addCat.get(c).push(card); }
  }
  const byDate = (a, b) => hierLiveMs(b) - hierLiveMs(a);
  const posts = B.posts.filter(keep).concat(addData);
  const home = B.home.filter(keep).concat(addHome);
  HIER_DATA.posts.length = 0; for (const p of posts) HIER_DATA.posts.push(p);
  HIER_HOME_POSTS.length = 0; for (const p of home) HIER_HOME_POSTS.push(p);
  for (const k of B.cats) {
    const ps = addCat.get(k.c) || [];
    const kept = k.posts.filter(keep);
    let n = 0, hid = k.posts.length - kept.length;
    for (const s of k.series) {
      const add = addSeries.get(s) || [];
      const sp = s.posts.filter(keep);
      n += add.length - (s.posts.length - sp.length);
      hid += s.posts.length - sp.length;
      const all = sp.concat(add);
      s.s.posts = !add.length ? sp : (all.every((p) => +p.order > 0) ? all.sort((a, b) => a.order - b.order) : all);
    }
    k.c.posts = ps.length ? kept.concat(ps).sort(byDate) : kept;
    n += ps.length - (k.posts.length - kept.length);
    k.c.post_count = Math.max(0, (k.post_count || 0) + n);
    const has = k.c.posts.length || k.series.some((s) => s.s.posts.length);
    k.c.empty = has ? false : (hid ? true : k.empty);
    k.c.status = has ? 'live' : (hid ? 'coming soon' : k.status);
  }
  return { addData: addData.map((p) => p.slug + '>' + (p.category_slug || '-') + (p.series_slug ? '/' + p.series_slug : '')), addHome: addHome.map((p) => p.slug), hidden: [...hide] };
}
function hierLiveList(j) {
  const now = Date.now(), seen = new Set(), out = [], present = new Set();
  for (const p of j.posts) if (p && typeof p.slug === 'string' && p.slug && p.status !== 'draft') present.add(p.slug);
  const rows = j.posts.filter((p) => p && typeof p.slug === 'string' && !isNaN(Date.parse(p.published)))
    .sort((a, b) => Date.parse(b.published) - Date.parse(a.published));
  for (const p of rows) {
    if (!/^[a-z0-9-]+$/.test(p.slug) || !p.title || p.preview_token || p.status === 'draft') continue;
    if (Date.parse(p.published) > now + 60000 || seen.has(p.slug)) continue;
    seen.add(p.slug);
    out.push(p.cover && !/^(\/|https:\/\/)/i.test(String(p.cover)) ? Object.assign({}, p, { cover: '' }) : p);
  }
  return { list: out, present };
}
async function hierLiveLoad(env) {
  const gen = ++HIER_LIVE.gen;
  try {
    const j = await env.CONTENT.get('index.json', { type: 'json', cacheTtl: 60 });
    if (gen !== HIER_LIVE.gen || !j || !Array.isArray(j.posts)) return;   // a newer load superseded this one
    const { list, present } = hierLiveList(j);
    const sig = String(j.updated || '') + '|' + [...present].sort().join(',') + '|' + list.map((p) => [p.slug, p.published, p.title, p.cover, p.pillar, p.level, p.series, p.dek].join('\u0001')).join('\u0002');
    if (sig === HIER_LIVE.sig) return;
    hierLiveApply(list, present);
    HIER_LIVE.sig = sig;
  } catch (e) { /* keep the last good state */ }
}
// Only the request that starts a load waits for it (bounded at 400 ms) and keeps it alive with waitUntil; other
// requests render with the current state, so no request awaits a promise created by another request.
function hierLiveSync(env, ctx) {
  if (!env || !env.CONTENT) return null;
  const now = Date.now();
  if (HIER_LIVE.p && now - HIER_LIVE.pAt > 5000) HIER_LIVE.p = null;   // a hung read never blocks later syncs
  if (HIER_LIVE.p || now - HIER_LIVE.at < 15000) return null;
  HIER_LIVE.at = now; HIER_LIVE.pAt = now;
  const p = hierLiveLoad(env).finally(() => { if (HIER_LIVE.p === p) HIER_LIVE.p = null; });
  HIER_LIVE.p = p;
  if (ctx && typeof ctx.waitUntil === 'function') ctx.waitUntil(p);
  return Promise.race([p, new Promise((r) => setTimeout(r, 400))]);
}
function hierLiveNeeds(pathname) {
  return pathname === '/' || pathname === '' || /^\/(categories|posts|search|sitemap\.xml)(\/|$)/.test(pathname);
}
```

## Edit 2 code (hierCategoryBody tail)

```jsx
  }
  // LIVE-SYNC: standalone posts show beside a category's series (a new post outside a series must still appear).
  if (posts.length) {
    inner += hierCardRow(posts, true);
  } else if (!series.length) {
    inner += `<p class="hier-soon">Coming soon</p>`;
  }
  return `<div class="hier-cat-body">${inner}</div>`;
```

This replaces the original lines starting at `} else if (posts.length) {` through the return.
