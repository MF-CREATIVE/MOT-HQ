---
title: "Brand"
notion_id: "4070ab4c5723810e893df85593dcc58f"
---

# Brand

`class Brand extends Company` — singleton: name, voice, tokens, components. Protected.

**Keep the current look.** The Founder likes how [mindoverticks.com](http://mindoverticks.com) looks today. Any rebuild reproduces it exactly; nothing visual is redesigned without Founder approval.

Color tokens and fonts below were read from the live site's computed CSS on 2026-10-27. **Still open:** logo files and annotated screenshots before any rebuild.

## Name

- **Wordmark:** MindOverTicks, with "Mind" and "Ticks" in white and "Over" in brand blue.
- **In running text and titles:** Mind Over Ticks.
- **Handle:** @MOT_HQ. **Domain:** [mindoverticks.com](http://mindoverticks.com)
- No other name or variant, ever.

## Taglines & bio

- **Primary tagline:** You know the setup. *Let's master the mind that trades it.* (First sentence white, the rest light blue.)
- **X bio:** For traders who'd rather think than chase. Friendly lessons, built with AI, curated with care. Automated account run by MindOverTicks.

## Logo

![1000057459.png](1000057459.png)

- Blue brain in profile with ascending candlestick bars inside and a rising arrow.
- Always on black or near-black. Never recolor, stretch, outline, add effects, or place it on a light background.
- Icon + wordmark lockup for the site header and **every cover (required)**. Icon alone for the X avatar and favicon.

## Color tokens (verified 2026-10-27)

| Token | Hex | Use |
| --- | --- | --- |
| bg | #000000 | Page background |
| surface | #0b0d10 | Cards, panels |
| border | #1e222d | Card borders, dividers |
| pill-border | #2f3336 | Pill outlines |
| text-primary | #e7e9ea | Headlines, body. In graphics: text and labels, and anything negligible or unremarkable (baselines, reference lines, the plain comparison) |
| text-secondary | #8b939c | Deks, meta, captions |
| accent | #5cc8ff | Tagline accent, category labels |
| link-text | #a9c8e6 (hover #d6e6f5 with a 1px underline) | In-text links in article bodies: paragraphs, lists, table cells, captions, quotes (Founder, 2026-11-19; post.css LINK-COLOR r1) |
| brand-blue | #1d9bf0 | Logo, "Over", navigation and component links, CTAs, bull candles. In graphics: normal, neutral, okay; the default for anything that is neither good nor bad |
| bear-red | #f4212e | Bear candles, losses, risk callouts. In graphics: bad, loss, risk, cost, danger, mistakes |
| cover-green | #3EEB24 | Optional on content covers; selective in post bodies when meaningfully positive (Founder update, 2026-11-18). Marks only what is good, safe, profitable, protected or correct. Covers without a valid positive element use no green. Never on price direction, never decorative, never for a neutral element, never as body-text color for whole sentences |

**Color meaning:** green = good, safe, profitable, protected or correct (optional on covers; used selectively in post bodies, see Visual, Green in post bodies). If no such element exists, a cover has zero green. Red = bad, loss, risk. Blue = normal, neutral, okay, and the default. White = text, and anything negligible or unremarkable. Candles and up/down bars keep blue up, red down (the current look). Pick each element's color by what it means to the reader; never invent green for decorative variety. No other accent colors without approval.

## Typography

- **Headlines:** Inter, weight 800 (logo wordmark 900), tight tracking.
- **Body:** Inter, about 17.9px, line height 1.65, 68ch reading measure.
- **Numbers and the session clock:** JetBrains Mono. Tables and diagrams use tabular figures.

## Components

### Post card

Dark rounded card with a thin border → cover thumbnail → uppercase category label in accent blue with a level pill (Basics / Core / Advanced) on the right → bold white title → gray one-line dek → "date · N min read" on the left and a blue "Read →" on the right.

### Cover image

Full spec: [[Visual]].

- Approved examples and the exact lockup spec: [[Cover Design Examples]]

### Diagrams & charts

- Dark background, blue, red and white, each by its color meaning, plus cover-green only on the one element that is good, safe or profitable (Visual, Green in post bodies); tabular numbers, labeled axes
- Hypothetical data in in-post diagrams and charts is labeled "Hypothetical" on the image itself. Covers carry no Hypothetical label (Founder, 2026-11-09); the post and the cover alt text say hypothetical instead
- Alt text states what the chart shows and its key numbers

### Level pills

- **Basics:** new to the concept
- **Core:** working knowledge, the intermediate default
- **Advanced:** deep dive

### Stat strip ("The numbers nobody posts")

Big white number, one-line meaning, linked source name.

### Tables in posts

Standard TABLE-STD (Founder, 2026-11-19; post.css): fixed column layout with a label first column (24% desktop, 34% phone) and equal shares for the rest; even cell padding with wider outer edges (12 by 14px, 18px edges; phones 10 by 8px, 12px edges); short phrases per cell, at most 4 columns, never stacked label/value cards. Spec in Content Store.

### Takeaway box

Bordered box at the end of every post, 3–5 bullets.

### Session clock

Header clock showing ET plus Sydney, Tokyo, London and New York session status. Keep it.

## Voice & tone

- **We.** First-person plural: a trader talking to traders. Friendly, calm, never preachy.
- **Plain English.** Short sentences. One idea per paragraph. Golden paragraph rhythm (Founder, 2026-11-19): inside every section and subsection, paragraphs start small and grow, ending in one long paragraph that holds about 0.618 of that stretch of prose; the paragraph before it holds about 0.618 of what remains, and so on, recursively, down to a short opening paragraph. Each run of prose between headings, figures, lists or tables follows the pattern on its own. Breaks fall on sentence boundaries and prefer real shifts in idea. Reference implementation: golden_`paragraphs.py` (MOT-CLAUDE project docs, and KV mot-hq editorial/tools/golden_`paragraphs.py`). Define every term the first time it appears.
- **Concrete.** Mechanics and worked examples, with numbers only where they hit hardest (a probability, a bottom-line result), never tables of them (Blog Post, Numbers). Show, then tell.
- **Honest.** Say what's uncertain. Say where an idea fails.
- **Snappy section titles.** H2 and H3 titles are concise: 1 to 3 words, sentence case, naming the subject plainly, e.g. "Risk first", "Price formation", "Evidence" (Founder, 2026-11-19).
- **Respect time.** No warm-up paragraphs. The first two lines earn the read.

### Never write

"In today's fast-paced markets" · "delve" · "unlock" · "game-changer" · "navigate the complexities" · "it's important to note" · "in conclusion" · "elevate" · "landscape" · "realm" · "harness" · "embark" · "Let's dive in" · "the secret" · "guaranteed" · "to the moon" · "can't lose" · "passive income" · "easy money" · "foolproof" · "tapestry" · "pivotal" · "ever-evolving" · "buckle up" · "dive deeper" · "stay ahead of the curve" · "at the end of the day" · "supercharge" · stacked rhetorical questions · emoji in article bodies · hype exclamation marks

How to apply the list: match case-insensitively and ignore apostrophe style. These are style and hype tells, so a precise technical term in its defined meaning is allowed (for example "guaranteed stop" or "risk-free rate"). When a phrase hits, rewrite the sentence in plain words.

### Do / Don't

| Do | Don't |
| --- | --- |
| A stop order becomes a market order once it triggers, so in a fast move it can fill past the stop. | Stop orders are a powerful tool to protect your capital. |
| Hypothetical: $20,000 account, 1% risk = $200 per trade. | Risk management is crucial for success. |
| Barber and Odean found the most active traders earned 11.4% a year vs 17.9% for the market. | Studies show most traders lose money. |

## Accessibility

Body text contrast at least 4.5:1. Never carry meaning by color alone (label up and down). Alt text on every image.

## Visual hierarchy: secondary elements

Content is the star. Disclaimers, source lists, data attributions, any contextually required AI/synthetic-media disclosure and legal footers are present but quiet:

- Small type (about 13–14px), text-secondary color, normal weight. No boxes, borders, icons or background fills.
- Place sources at the end and legal links in the footer. Add AI/synthetic-media disclosure only when law or platform policy requires it or omission could mislead; do not add a generic AI line to every item or claim human review unless it occurred.
- Inline source references are subtle links or small reference numbers, never bold call-outs.
- **Two exceptions, by law and contract:** affiliate disclosures must stay clear and conspicuous right next to the affiliate link (FTC rules: quieter is fine, easy to miss is not), and TradingView widget attribution stays exactly as TradingView designed it.

## Creative references (inspiration, not templates)

Founder-selected sites to study when building new components (dashboard, tools, widgets, series and glossary pages). The current site look stays; borrow principles only. Never copy layouts, code, graphics or brand assets.

| Site | What the Founder likes | Use it for (suggested) |
| --- | --- | --- |
| [TradingView](https://www.tradingview.com/) | A great example of displaying trading content | Data density, charts, market widgets, tables |
| [Infinity FX](https://www.infinity-fx.com/) | Great bold appearance | Big, confident type and high-contrast hero sections |
| [The Graph](https://thegraph.com/) | Great modern display features | Modern card grids, subtle motion, section transitions |
| [Remote3](https://www.remote3.co/remote-web3-jobs) | Looks nice and sharp | Crisp spacing, clean lists and filters (posts, glossary, resources) |
| [MyFundedFutures](https://myfundedfutures.com/) | Has a good vibe | Trader-focused energy in a dark UI |

Capture annotated screenshots of each before referencing them, and log any pattern we adopt in the Decision Log.
