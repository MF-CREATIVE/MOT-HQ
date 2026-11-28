---
title: "Content Store"
notion_id: "4110ab4c572381728697eb7c70130d20"
---

# Content Store

`Attributes of Site` — where posts and images live and how they are published, revised and rolled back. Publishing a post never changes the Worker.

## Layout

Cloudflare KV namespace **mot-content** (id 316851d8299e460cac1ddf8030fa5288), bound to Worker mot-footer-xlink as `CONTENT`. Account 2e20daef9e755e01542c710478b88f73.

| Key | Holds |
| --- | --- |
| `posts/&lt;slug&gt;.md` | One published post: header block, then body. The source of truth for that post |
| `staged/&lt;slug&gt;.md` | A post waiting for the 8 AM deploy; same format plus `preview_token` |
| `staged/&lt;YYYY-MM-DD&gt;.json` | The develop run's handoff record for that day |
| `assets/img/...`, `assets/fonts/...` | Plain image and font files, served at the same path without the `assets` prefix (`assets/img/covers/x.webp` is `/img/covers/x.webp`). Metadata `{"ct":"image/webp"}` sets the content type |
| `index.json` | Generated from every `posts/*.md` header. Drives home and /posts/ cards, RSS, sitemap, categories and tags. Never hand-edit; rebuild it |
| `index.prev.json` | The index before the last publish, for rollback |
| `history/posts/&lt;slug&gt;.md@&lt;ISO time&gt;` | The previous copy of a post, saved before every overwrite |
| `templates/post.css` | Shared stylesheet for Markdown posts (class `mdp`) |

The Worker caches the index and post files for up to about 60 seconds and images at the edge for a day. A change shows within about 2 minutes. An image that changes must get a new file name or a new `?v=` value.

## Post file

```yaml
---
title: "The Greeks: Gamma"
slug: "options-gamma"
tags: ["Options","Greeks","Hedging"]
description: "140 to 160 characters: meta description, og and RSS text."
dek: "One sentence under the title and on the card."
pillar: "Options"
level: "Core"
published: "2026-11-07T08:00:00-05:00"
modified: "2026-11-07T08:00:00-05:00"
read_minutes: 26
cover: "/img/covers/options-gamma-2026-v1.webp?v=076be25e"
cover_alt: "Cover: what the image shows and its key numbers."
series: "The Greeks, part 3 of 7"
format: "markdown"
---
Body starts here.
```

One field per line, every value written as JSON (quoted strings, numbers, a list for tags), which is also valid YAML. Required: title, slug, tags (3 to 5), description, dek, pillar (the Site category: exactly one of the 25 on /categories/, not the Notion Pillar; Founder 2026-11-12), level, published, read_minutes, cover, cover_alt. Optional: modified (defaults to published), series (shown in the dateline), disclaimer (replaces the default), and overrides used only by older posts: seo_title (default: title + " | Mind Over Ticks"), og_title (default: title), rss_description (default: description), card_date. `format` is `markdown` for every new post; the 12 posts migrated on 2026-11-07 are `html` and keep their exact original body. The card, RSS item, sitemap entry, head tags, og:image (site URL + cover), canonical URL, dateline, cover image and Article and BreadcrumbList JSON-LD are all generated from the header; never write them in the body.

## Body (Markdown)

Standard Markdown: `##` and `###` headings, paragraphs, `**bold**`, `*italic*`, ``code``, links, images, `-` and `1.` lists (indent 2 spaces to nest), `&gt;` quotes, fenced code, and pipe tables. Additions:

- `{#id}` after a heading sets its anchor (`## Terms we'll use {#terms}`); without it the id is made from the text.
- `{.class}` at the end of a paragraph sets its class: `{.take}` (retired 2026-11-09: post.css renders it as a normal paragraph; do not use it in new posts), `{.note}`, `{.quiet}`, `{.mot-disc}` disclaimer.
- `` on its own line places the collapsible "In this guide" table of contents built from every H2, collapsed by default (Founder 2026-11-19). With four or more H2s and no marker, it goes before the first H2 automatically.
- Pipe tables become `.tbl` tables; a right-aligned column (`--:`) is numeric; tables wider than 3 columns get a sticky first column and a phone-only swipe hint. Escape a pipe inside a cell as `\|`. Paragraphs follow the golden paragraph rhythm (Brand, Voice; Founder 2026-11-19): run editorial/tools/golden_`paragraphs.py` from KV mot-hq on the finished body before staging; it changes only paragraph breaks. Table standard TABLE-STD r1 (Founder 2026-11-19): post.css gives every table a fixed layout with a 24% label column (34% on phones, 14px text, label words never split) and, from TABLE-STD r2, even cell padding (12px by 14px, 18px at the table's outer edges; 10px by 8px with 12px edges on phones), set with !important because the site long-read rule zeroes left padding and equal shares for the rest, so write tables to fit it: the first column is the row label, cells are short phrases, at most 4 columns in prose tables, one idea per cell; never stacked label/value cards.
- Inline HTML passes through (`&lt;span class="num"&gt;533&lt;/span&gt;`). A line starting with an HTML tag starts a raw block that runs to the next blank line, so Markdown links in it are not converted; to color a paragraph's lead-in, start the line with Markdown (`**&lt;span class="g-blue"&gt;Lead.&lt;/span&gt;**`), never with a tag. For components with blank lines or scripts (stat tiles, terms box, calculators, scorecards with grade badges, resource aside, Up next, Share on X and Follow row), wrap them in `:::html` and `:::` lines; everything between passes through untouched.
- Component classes available in post.css: `tiles`/`tile`, `take`, `gloss` (dl), `tbl`, `grade s`, `fig`, `formula`, `next`/`parts`, `endrow` with `btn` and `btn btn-ghost`, `mot-resource`, `mot-disc`, `num`. Copy the patterns from a live post.
- If the body has no `mot-disc` paragraph, the standard disclaimer is added at the end.
- Comparison table, CMP v1 (Founder 2026-11-19): for a short reference table that compares named things (markets, instruments, order types), use the `div.cmp` component in a `:::html` block instead of a pipe table: an inline `svg.cmp-defs` sprite of 24px line icons, a real `&lt;table&gt;` with a `caption.cmp-cap` title, row headers as `th scope="row"` holding `span.cmp-m` (icon tile `span.cmp-ic` + name `span.cmp-n` with a `small` tag), plain-text cells, and driver cells as `span.cmp-ds` holding `span.cmp-d[data-i=3|2|1]` items, each a name, a three-bar impact meter `span.cmp-s` (three empty `i`) and screen-reader text `span.cmp-vh`, sorted high to low (`cmp-k` highlights one shared driver). `p.cmp-note` carries the bar key and says the ratings are our rating of typical impact. Ratings are editorial judgment and go through fact-check like any claim. Every `td` carries `data-l`. post.css (CMP v2 block, compact, no outer glow; copy at mot-content-staging history/templates/cmp-v2.css) renders a flat dark card with row hover, scroll-linked row reveal (off under reduced motion), and on phones turns rows into stacked cards with no sideways scroll. Icons are blue line art only; no green. Reference: the Markets table in The Complete Trading Learning Path.
- Opening quote, EPIGRAPH-STD v1 (Founder standard 2026-11-19, every post): the first element of the body is one book quote in a `:::html` block, exactly `&lt;blockquote class="epi"&gt;&lt;p&gt;&lt;span class="q"&gt;“&lt;/span&gt;QUOTE&lt;span class="q qc"&gt;”&lt;/span&gt;&lt;/p&gt;&lt;p class="epi-src"&gt;&lt;span class="a"&gt;AUTHOR&lt;/span&gt; &lt;span class="sep"&gt;/&lt;/span&gt; &lt;cite&gt;BOOK TITLE&lt;/cite&gt;&lt;/p&gt;&lt;/blockquote&gt;`. post.css (EPIGRAPH-STD v1 block) renders it: italic line up to 28px with a white-to-silver-blue gradient, both quotation marks brand blue in a curly serif, marks flush with the body's left edge, then a short fading blue rule, the author in bright small capitals, a dim slash and the title in gray at 10px, with a soft fade-up that is off under reduced motion. Never add inline styles or change the markup. Selection and citation rules: Runbook: Rebuild article production, step 3.

## Procedures

**Stage (6 AM run).** Upload the cover and any in-post images to `assets/img/...` with their content type. Write `staged/&lt;slug&gt;.md` with a random `preview_token`. Review it at `https://mindoverticks.com/posts/&lt;slug&gt;/?preview=&lt;token&gt;` (noindex; without the token it is a 404) at 390px and 1280px. Write `staged/&lt;date&gt;.json`.

**Publish (8 AM run).** Read the staged file; drop `preview_token`; set published and modified to the publish time in ET with offset. Confirm the cover exists (`GET .../metadata/assets/img/...` returns 200). Save any existing `posts/&lt;slug&gt;.md` to `history/`, copy `index.json` to `index.prev.json`, write `posts/&lt;slug&gt;.md`, then write `index.json` with that post's header added or replaced. Purge home, /posts/, /index.xml, /sitemap.xml and the post URL. Verify live after about 2 minutes. Delete the staged keys.

**Revise a live post.** Save the current file to `history/`, edit `posts/&lt;slug&gt;.md` (body or header), set `modified`, rebuild or patch `index.json`, purge, verify. A new cover is a new asset file plus a new `cover` value; never overwrite an image in place.

**Wording-only fixes** (Founder ruling 2026-11-07): wording-only fixes do not bump modified dates and need no correction note. Wording-only means no change to any fact, number, claim, source or date. A substantive factual change or a date change is not wording-only; it follows the steps above and the existing correction rules.

**Roll back.** Copy `index.prev.json` back to `index.json`; restore the post from its newest `history/` copy, or delete `posts/&lt;slug&gt;.md` if it was new; purge; verify. A Worker rollback is only for Worker code changes, and the version before this layout (c28ca4cb-314c-487c-ae79-2481ced68f0c) still holds the 12 original posts.

**Rebuild the index.** List keys with prefix `posts/` ending in `.md`, parse each header with the rules above, write `{"v":1,"updated":"&lt;ISO&gt;","posts":[headers]}` to `index.json` after copying the old one to `index.prev.json`. Order does not matter; the Worker sorts newest first by published.

## Invariants

- The Worker code changes only for site features, never to publish, revise or remove a post.
- One post, one file. Never duplicate a post's text into Notion, the index or the Worker.
- Writes go through the Cloudflare API with the existing token; nothing else writes to mot-content. One exception (Founder, 2026-11-17; drafts library added 2:00 PM ET: the dashboard writes drafts/<slug>.md, drafts/index.json, history/drafts/ backups, and a private preview copy at staged/draft-<slug>.md that is never staged, deployed, linted or swept by any job; image writes added 12:55 PM ET: on the Founder's Approve tap in the dashboard's Images tab, new keys only, never overwriting, at assets/img/social/gen-<id>.webp for daily book-quote images and assets/pins/<slug>.png or <slug>--pNNN.png for Pinterest pins): the private Drafts dashboard Worker mot-drafts-dashboard writes `staged/&lt;slug&gt;.md` of a pending post when the Founder applies a chat edit or saves it in the dashboard's Blog editor (v2, 2026-11-17 2:45 PM ET; library drafts saved there write drafts/<slug>.md the same way), after saving `history/staged/&lt;slug&gt;.md@&lt;ISO time&gt;`. It never touches posts/, index.json, assets or other keys.
