---
title: "Site"
notion_id: "4070ab4c572381619c89f04b74810753"
---

# Site

`class Site extends Software` — [mindoverticks.com](http://mindoverticks.com). Scope changes go through the Decision Log.

**Keep the current look.** The Founder likes how the site looks today. Any rebuild reproduces it: black background, header with logo and session clock, tagline hero, post-card grid, the numbers nobody posts strip, footer. Everything under the hood may change; the look does not. Capture reference screenshots, exact tokens and logo files before any teardown.

**Principles:** fast, readable, accessible, search-friendly, on-brand, cheap to run, every change reviewable and reversible.

## Attributes: operational state and evidence

The target stack and page inventory are requirements, not proof of deployment. Statements under Live now and Known issues are documented claims unless supported by a current saved verification record. This documentation edit performs no live-site, analytics or deployment checks and does not resolve any listed issue.

For each component or issue, keep one owning record with: stable component/issue ID; desired state; documented state; verified operational state; accountable owner; last checked date/time and checker; evidence URL and exact deployed version; reproducible verification criterion; unresolved dependency; next action and next review. Owner, check date and evidence stay unknown until actually established. Link the record here rather than duplicating its status history.

State vocabulary for the record body (not new database select options): **Planned** = intended, not proof of implementation; **Documented live / unverified** = existing documentation reports live operation, current execution not checked; **Verified live** = current deployed behavior passes the recorded criterion with evidence; **Unverified** = insufficient current evidence; **Resolved** = owning issue's criterion passed and independent review evidence is linked, not merely an edit or deploy success. Preserve prior issue evidence; do not silently erase a warning.

| Item | Documented state; current verification | Accountable owner / last checked / live evidence | Criterion before changing verified state |
| --- | --- | --- | --- |
| Worker content delivery | Documented live / unverified by this edit | Unknown / unknown / not inspected | Inspect deployed version and representative canonical article, card, RSS and cover behavior; retain results |
| Astro / Pagefind / glossary / About | Target or documented not live; current state unverified | Unknown / unknown / not inspected | Verify each actual route/build feature separately; no inference from planned sitemap |
| GA4 and other analytics | GA4 planned, not confirmed in this document; actual tooling unverified | Unknown / unknown / not inspected | Confirm property/source, event mapping, consent behavior, coverage and reproducible metric extraction; definitions in Revenue |
| Sitemap warning | Existing documented issue; present condition unverified, not resolved | Unknown / unknown / not inspected | Reconcile sitemap against canonical live URLs, redirects, indexability and HTTP results; independent review |
| Homepage statistics warning | Existing documented scope/correction issue; present condition unverified | Unknown / unknown / not inspected | Match each rendered claim to approved scoped wording, exact primary evidence and required approval |
| Legal text / scripts / consent | Existing documented unverified state | Unknown / unknown / not inspected | Compare actual deployed practices and text; retain required qualified review, without claiming bot legal certification |
| Mobile image legibility | Existing documented issue; present condition unverified | Unknown / unknown / not inspected | Inspect representative article images at 390px, labels/contrast/scroll and accessible alternatives; retain review evidence |

These are documentation-level starting entries, not newly assigned Work Orders or verified findings. Live status/history belongs to the owning record under Core. Existing release and legal gates remain unchanged.

## Attributes: stack

| Layer | Target | Live now |
| --- | --- | --- |
| Framework | Astro, static output | Rebuild target. Astro ingestion of GLOBEX not implemented |
| Hosting | Cloudflare, with a preview deploy per pull request. Workers or Pages: open Decision Log row | Cloudflare Pages project mindoverticks, direct upload, not Git-connected. Edge Workers serve post-launch fixes, including the X handle (mot-footer-xlink) |
| Content | One Markdown file per post with a header block; images as plain files | KV namespace mot-content, read and rendered by Worker mot-footer-xlink. Spec and procedures: Content Store |
| Search | Pagefind: static, built at deploy, indexes posts and terms | Not live with /glossary/ |
| Analytics | Search Console; GA4 with Consent Mode and a banner for EU and UK; Cloudflare Web Analytics as cookieless backup. Open Decision Log row | GA4 Planned, not confirmed |
| Email | No newsletter or capture (Founder) |  |

Legal pages are in the footer. /glossary/ and /about/ are live. A full rebuild first migrates and verifies everything the Worker serves.

The GitHub repository is retired; nothing is committed to it.

## Attributes: sitemap

| Page | Path | Purpose |
| --- | --- | --- |
| Home | / | Feed, market widgets, entry points |
| Posts | /posts/ | All posts; filter by pillar, level, series |
| Post | /posts/slug/ | Article |
| Series index | /series/ | All series with progress |
| Series | /series/slug/ | Intro and ordered parts |
| Categories | /categories/, /categories/slug/ | One per post, from the Pillar on its card; generated |
| Tags | /tags/, /tags/slug/ | 3 to 5 per post, from data-tags on its card; generated; one-post terms noindex |
| Search | /search/, plus header box | Posts and terms |
| Market Terminology | /glossary/ | Every term A to Z; footer link only |
| Term | /glossary/slug/ | Full entries only |
| Resources | /resources/ | Books, tools, free official data (from 06) |
| Tools (Phase 3) | /tools/ | Position size, expectancy, risk of ruin, options payoff, futures tick value |
| Downloads (Phase 3) | /downloads/ | Free, ungated checklists, templates, cheat sheets |
| About | /about/ | Who we are, the mind-first approach |
| Editorial Policy | /editorial-policy/ | How posts are researched, AI-assisted, checked, corrected |
| Contact | /contact/ | [hello@mindoverticks.com](mailto:hello@mindoverticks.com) |
| Legal | /privacy-policy/ /terms/ /disclaimer/ /affiliate-disclosure/ /cookies/ /accessibility/ | Compliance |
| System | RSS, sitemap.xml, robots.txt, 404 | Plumbing |

**Header:** logo and wordmark, nav (Home, Posts, Series, Resources), search icon, session clock (ET plus Sydney, Tokyo, London, New York), Follow on X. **Footer:** Market Terminology, Editorial Policy, Accessibility, @MOT_HQ, Resources, Privacy, Terms, Disclaimer, Affiliate disclosure, Cookies, RSS, contact.

**Home, top to bottom:** header; hero with tagline and Follow @MOT_HQ; market strip with 3 index widgets; economic calendar with an Understand the releases list linking each Decoded guide; latest posts grid (6 to 9 cards); series rail with progress; the numbers nobody posts strip; glossary term of the day; footer.

**Post page:** elements from Blog Post, plus breadcrumb, category, level pill, published and updated dates, read time, cover, table of contents above about 1,500 words, series navigation, related posts, Share on X and Follow @MOT_HQ after the takeaway, Article and BreadcrumbList schema, unique og:image.

**Search:** results show type, title, snippet, level.

## Invariants

**Legal launch gate.** Legal controls. A complete build is not cleared for launch. Deployed Terms, Privacy Policy, Disclaimer, Affiliate Disclosure, cookies and consent behavior, Editorial Policy, accessibility statement, analytics and scripts, and data embeds must be checked against actual practice and approved by counsel where indicated. No placeholder legal text as final. Every new monetization feature, user-specific tool, data source or financial service needs documented legal review first. Keep current legal pages live until approved replacements ship, then update with the LLC's legal name.

**Automated gate.** The Legal 14 gate runs before publication. The build must support content IDs and versions, source and claim records, check results, risk tier, disclosures, permissions, publication status, rollback and correction logs. A disclaimer substitutes for none of this. No AI system certifies legal compliance.

**Homepage statistics.** A public marketing surface, never populated from memory or improvised. A statistic appears only when its record has Use = Stat strip; Verified at source or Reproduced as appropriate; a working primary source; exact instrument, population, period, denominator and limitations; approved short wording preserving those conditions; and logged human approval before deployment. Records marked Needs review, Context only, Secondary only or missing scope never appear.

**SEO.** Unique title (60 or fewer) and meta (140 to 160) per page; canonical URLs; XML sitemap; robots.txt. Schema: Organization and WebSite site-wide; Article; BreadcrumbList; DefinedTermSet, DefinedTerm. Internal links per Blog Post; glossary auto-link on first mention; series pages link every part. Images WebP or AVIF, width and height set, alt text, lazy below the fold. Clean slugs (/posts/position-sizing/). Every post links the Editorial Policy and shows publisher info. Metadata is truthful: actual headline, author, image, published and modified dates. Keep canonicals, sitemap, robots, noindex and redirects consistent. Validate with the Rich Results Test and Search Console; valid schema does not guarantee indexing or display. Never fabricate authors, credentials, reviews or dates. Sources: [spam policies](https://developers.google.com/search/docs/essentials/spam-policies), [Article data](https://developers.google.com/search/docs/appearance/structured-data/article).

**Performance and accessibility.** Mobile LCP under 2.5s, INP under 200ms, CLS under 0.1. WCAG 2.2 AA as a target: keyboard navigable, visible focus, skip link, reduced motion. These are release gates.

**Operations.** Stage a Worker version, review it independently, deploy with a recorded rollback, verify live. No secrets in code; host secrets only. Uptime monitor; weekly broken-link check; monthly Notion export.

**Migration.** Keep every account and connection: domain and DNS on Cloudflare; the Search Console property (carry the google-site-verification tag); X; business email; hello@ routing; the Amazon tag. Do not break indexed URLs: keep or 301 post URLs; keep /resources/, legal URLs and /index.xml; keep /categories/ and /tags/, live and populated.

## Attributes: market data widgets

TradingView free embeds: Symbol Overview or Mini Chart for three indexes (S&P 500, Nasdaq-100, Dow), Economic Calendar for events. Attribution stays as designed; never hide or restyle it away. Not every exchange's data is licensed for widgets: check availability; otherwise a proxy labeled honestly (S&P 500 via SPY, QQQ, DIA). Dark theme, Brand colors where allowed, no news tabs, US, medium and high importance, ET. Lazy-load. Re-check terms quarterly. An embed does not permit extracting, storing, repackaging or redistributing the feed.

**Commercial-use question is open:** TradingView's terms limit data to display-only and generally restrict commercial use absent an agreement, while permitting widgets with attribution. Do not add or alter a widget, or use its data in statistics, until the terms or written permission are confirmed (Decision Log).

**Calendar build.** Copy snippet and settings from TradingView's current page, never memory; keep settings in one config. Transparent background, width 100%, height about 550px. If no time zone setting exists, caption "Times shown in your local time" and add a Decision Log row. Astro component EconomicCalendar.astro in a dark rounded card with a blue uppercase ECONOMIC CALENDAR kicker; tokens from Brand; fixed height; re-initialize after view transitions. Load near viewport with IntersectionObserver; no first-paint block, CLS 0.1 or less. CSP allows only the domains the widget uses. On failure, a clean card with a message and link. Preview evidence: desktop and 375px mobile, no horizontal scroll, no console or CSP errors, no shift, attribution visible, on-brand. Out of scope: custom calendars, paid data APIs, other scripts.

## Invariants: Worker overrides

The live source is Cloudflare Worker mot-footer-xlink. Routes remain [mindoverticks.com/*](http://mindoverticks.com/*) and [www.mindoverticks.com/*](http://www.mindoverticks.com/*); no shadowing /posts/* route was added.

HTMLRewriter appends mot-readability CSS on /posts/ HTML responses: body #e7e9ea, weight 400, line-height 1.65, paragraph gaps 1.1em; markdown tables use horizontal rules and vertical margins; the custom Globex calendar is excluded. Post CSS uses higher specificity (main article.pad.<suffix> .prose) so this override does not win inside a post.

Retirement requirement: move the readability rules into a stylesheet after mot-longread.css when the Pages post template is fixed, then retire this readability injection. Retire the entire mot-footer-xlink Worker only after migrating and verifying its other live responsibilities, including article rendering, clocks and X-handle fixes.

## Known issues

- Homepage strip held for correction: the 2.25x loss-aversion tile overstates a 1992 model estimate; remove or relabel it, since later meta-analyses differ (1.955; 1.31). The 97% tile needs instrument and period: Brazilian mini-Ibovespa traders persisting 300+ days, 2013 to 2015 cohort, working paper. The 11.4% vs 17.9% tile needs its sample: 66,465 households, one discount broker, 1991 to 1996, US common stock. Code attaches a preview and source links; the Founder or editing approves wording.
- Sitemap: verified 2026-11-07, all 33 URLs return 200 and Search Console reads it (last read Nov 6). Not listed: the legal pages and /markets/ (low value).
- Retired post URLs that still have Google impressions return 404 (migration invariant breach). Founder decision 2026-11-07: do not restore them for now ; 301s removed in Worker v185; reference list in the cancelled Work Order [[SEO republish retired URLs that still have Google history|SEO: republish retired URLs that still have Google history]].
- /series/ returns 404. /glossary/ is live (Worker v190): hub with letter jumps and category/level filter, 20 term pages, footer Market Terminology link, 21 sitemap entries. /contact/ and /accessibility/ are live (Worker v188 and v189; CONTACT_* and ACCESS_* constants); the accessibility statement targets WCAG 2.2 AA and lists known limitations, including no full audit yet. /editorial-policy/ is live (Worker v187, EDPOL_MAIN and EDPOL_HEAD on the /terms/ template); every post ends with a mot-ed-line link to it, and the footer legal nav links About and Editorial Policy. Counsel review of the deployed Editorial Policy is still owed (Legal section 5). Work Orders filed 2026-11-07. /about/ is live (Worker v186): served by the Worker from ABOUT_MAIN and ABOUT_HEAD on the /terms/ template, linked in the footer legal nav.
- Home book card (Worker #297, BOOK-ROTATE r1, 2026-11-16): rotates through every posted "From the Bookshelf" image, a new one each minute. Pool = KV site-pool/manifest.json plus the bundled Nov 10 image; images at KV assets/img/bookshelf/; new nights are added by Runbook: X posts section 4 "Add to the site pool". Any Worker build must carry this change forward (the Markets r12.5 twin #294 does not). Under 768px the book image is capped at min(70%, 260px) wide (Worker #305 fd0bfd74, BOOK-MOBILE r1, Founder instruction 2026-11-17); any Worker build must carry this forward too (the Markets r12.5.3 twin #304 d1a4ba17 does not; rebuild it on #305 before any go-live).
- Deployed legal text, scripts, cookies and consent are unverified.
- Mobile legibility of 1200px images at 390px needs portrait variants.
- Surface polish (Worker #329 c69d037c, POLISH r1, Founder 2026-11-18): the default export is wrapped to append style#mot-polish-r1 to every HTML body, and the home turntable snapCenter re-measures the featured card without its stale inline width. Any Worker build must carry both forward; rebuild on #329 or later.
- Markets r14 to r20 (Worker #360 ed8336eb, Founder 2026-11-24): Cboe's delayed-quote feed has refused automated requests since 2026-11-19. The fear gauge and VIX box fall back to the newest official daily close from Cboe's history files, labelled with its date; the sector month-to-date is hidden while quotes are stale; the page refreshes its server-rendered blocks by itself. Do not get around the block with a browser-like request. While the same-day quote is missing, the VIX box also shows a TradingView tile of front-month VIX futures (free widgets do not carry the VIX index itself). r15 changed delivery only, nothing shown: the page ships the current sector-seasonality month and fetches the other eleven from /markets/?mkp=sx, and the open-tab refresh reads /markets/?mkp=r (body without styles or script). r17: the Next release tile links to each release's official page. r18: inner frames that repeat the panel frame are transparent (widgets, chart wells, rates table and curve, calendar list, rotation chart). r20: redrawn fear gauge (slim scale, heavier current zone, ticks, tapered needle). Any Worker build must carry r14, r15, r17, r18 and r20 forward (mot-staging #34 2933fa33 does, and its Markets block is byte-identical to production; the r16 motion and r19 lighting layers were declined by the Founder on 2026-11-24 and removed). Open: a permitted same-day source for the VIX and sector closes; 2027 BEA dates; the 15-minute refresh trigger exists only on mot-footer-xlink.

[[Content Store]]
