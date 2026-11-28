---
title: "Cover Design Examples"
notion_id: "4080ab4c57238119897df3da02255945"
---

# Cover Design Examples

## Pop of green — optional when meaningful (Founder update, 2026-11-18)

**Current rule:** cover-green #3EEB24 is optional. Use green only when it truthfully denotes something good, safe, profitable, protected or correct; otherwise use no green. Do not create an artificial green check, highlight neutral levels or data, or force a green accent solely for consistency. If used, one meaningful element or small group uses exactly #3EEB24, with no other green. Red = bad, loss, risk; blue = neutral and the default; white = text and negligible elements. The 2026-11-06 requirement for every cover to include green is superseded by the 2026-11-18 founder decision. The Globex and Liquidity covers, and all live green-placement examples below, document historical art decisions; they are not mandatory precedents. Full rule: [[Visual]] (Palette, F3, F13).

---

## Approved reference — Fibonacci, golden rectangle chart (Founder: "Nailed it", 2026-11-09)

Staged as /img/covers/fibonacci-retracements-2026-v14.webp (v13 with the Hypothetical label removed, Founder 2026-11-09; publishing 2026-11-10). Covers are now built from templates/cover.html in mot-content, and carry no Hypothetical label. It took 13 versions; the lessons below are why.

- **Subject:** a golden rectangle cut into Fibonacci squares (13, 8, 5, 3, 2), drawn exactly as tall as a hypothetical $100 to $200 swing, so its own dividing line lands on the 61.8% retracement. A white golden spiral runs through the squares. Price rallies to the 13-square's corner, pulls back to the 61.8% line where the spiral meets it, and leaves on a displacement candle.
- **Style:** squares as flat dark-blue cards with offset shadows (after T+1); candles blue up and red down with a black outline; level labels at the left edge; no Hypothetical label.
- **Green pop:** the 61.8% line, its label and the ring on the touch.
- **Text block (measured from Hedging v3):** kicker blue 15px/800 with a 25px blue rule; one-word title 68px/800; subtitle 29px/700, line 1 white and line 2 blue. Rejected along the way: a gray kicker, two-line 62px titles and gray subtitles, all off-brand.
- **Lesson:** compare against the live covers before the first draft. Rejected concepts: nautilus, sunflower, rabbits, a trading-floor crowd, a dot pattern, a glowing galaxy (gradients), a flat galaxy, and a plain chart with no Fibonacci illustration.

## Approved reference — Liquidity, order book (Founder: "Perfect", 2026-11-06)

![Liquidity cover v6](https://mindoverticks.com/img/posts/liquidity/liquidity-cover-v6.webp)

Liquidity cover v6

Live as /img/posts/liquidity/liquidity-cover-v6.webp; replaced the magnifying-glass illustration. Same lesson as the Hedging reference: the real trading subject, drawn to scale from the post's worked example.

- **Subject:** Snapshot B of the post's hypothetical book as a price ladder: prices in JetBrains Mono, bids blue to the left, asks red to the right, bar length = shares.
- **The lesson:** the 400 canceled shares at $40.00 as a dashed red outline; a 400-share buy (white arrow) eating 100 at $40.00, 100 at $40.04 and 200 at $40.12 (striped), labeled same quote, +$28 ($16,028 vs $16,000).
- **Green pop:** the spread 2¢ label at the touch, the part that looks fine.
- **Kept:** headline and lockup from v5; removed the Conceptual illustration line; Hypothetical bottom-right.

## Approved reference — Hedging, displacement candle (Founder: "Perfect!", 2026-11-06)

![Hedging cover v3](https://mindoverticks.com/img/covers/hedging-2026-v3.webp)

Hedging cover v3

Live as /img/covers/hedging-2026-v3.webp. The technical-cover reference for a real trading subject drawn as a coherent chart. Reached after the Founder rejected a payoff diagram, a safety net and an umbrella: metaphors missed, the recognizable trading subject landed.

- **Subject:** the post's own scenario. A hypothetical uptrend, entry at 100, then one long red displacement candle on earnings (no gap) cutting through the levels.
- **Levels drawn to scale from the post's worked example:** put strike 95 (white dashed), premium 2.50 as a dark red band (brand red at 50% over black, #7A1117), floor 92.50 as a thick blue line behind the candles (price trades through it). Max loss 7.50 a share matches the post's $750.
- **Colors (Founder-directed for this cover):** entry line, label and ring cover-green; floor blue; candles blue up, red down with a thin black outline so the red candle reads against the red band.
- **Chart style:** natural candles with varied bodies and wicks, uneven swings and chop; no gridlines; short white labels at the right edge; small gray Hypothetical bottom-right.
- **Built in code:** every OHLC checked (each open is the prior close, wicks cover bodies), levels computed, rendered with Inter, lockup and headline pixels kept from the approved cover.

## Fixed logo sizing and approved chart direction

Use the current published covers as the logo-size reference, not the enlarged generated mockups. The active disposition-effect and trading-journal covers were visually checked. Retain the existing documented production specification at 1200×630: original icon asset rendered 44px high with its aspect ratio preserved; 14px gap to the wordmark; wordmark Inter 800 at 22px; lockup bottom-left at 64px left margin and 56px bottom margin. Mind and Ticks white, Over brand blue. Center the wordmark vertically against the icon.

Scale the whole lockup uniformly by output width / 1200 for other export sizes. Never scale it in response to the headline, chart, empty space or image model output. Render and place the original asset and wordmark deterministically after generating artwork; reject previews with an enlarged or redrawn lockup. Compare with the published reference at equal canvas size before export.

The Break of Structure mockup is approved for its natural digital chart direction ONLY: varied candle bodies and wicks, uneven swings, overlapping ranges, choppy consolidation, breakout and pullback; flat screen-like rendering without an outer border. No gridlines: solid black always (Founder, 2026-11-04). Its oversized logo/wordmark are explicitly rejected. Do not adopt the preceding support-and-resistance mockups as reference images. Bird, moth, journal, order panel, refined slippage and volume bars remain separate approved directions for suitable subjects; no single image is the universal template.

## Approved reference — Reading Volume, bars only

Founder verdict: “Perfect” after removing the RVOL badge and connector. Preserve the illustrated volume bars, flat blue/red color treatment, crisp contours, restrained dimensional edge detail, dashed reference line and sparse activity accents. This is the technical-cover reference for balancing a literal trading subject with visual character.

Rejected alternatives: generic gradient-shaded price/volume chart, busy trading-floor crowd, and proposed trading-terminal scene. The lesson is to choose the topic’s recognizable visual subject and illustrate it well, rather than add unrelated narrative scenery or excessive labels.

Follow [[Visual]] for the current full standard.

---

## Current approved art directions — Founder feedback, 2026-11-02

Use [[Visual]] for current cover composition and art direction. Its latest directives supersede conflicting historical example details below; retain those examples as history, not the only permitted subject or style.

| Approved direction | What worked | How to apply |
| --- | --- | --- |
| Bird waiting above a fish | Stillness and focused patience | An intuitive emotional metaphor for restraint; not a universal animal theme |
| Moth attracted to a flame | Temptation and attraction to danger | A psychological theme with a clear emotional link; avoid forcing animals onto technical subjects |
| Flat-vector journal, variation 1 | Clean illustrated contours, clear focal lesson, restrained detail | Preferred flat editorial rendering reference; preserve the style without making unrelated topics look like notebooks |
| Illustrated trading order panel | Directly trading-related, quantity and planned-risk controls | Use recognizable trading objects and believable interface relationships when the lesson is technical |

### Selection and rejection rules

- Choose the article's central lesson first. Make the subject-to-title connection understandable at a glance; change the concept if it needs a long explanation.
- The cover should evoke a relevant feeling, reveal a technical idea, or blend the two. Select per subject; no single motif owns the whole blog.
- Keep approximately 61.8% graphic and 38.2% headline space in the usable composition. The separate 62% creative / 38% literal direction is a qualitative art-direction guide, not a measurable quota or excuse for irrational objects.
- Avoid photorealistic/glossy product rendering as the default, elaborate invented machines, awkward hands, generic object collages and unrelated props. The safety strap and caliper were rejected for weak trading relevance. Repeated worksheets/notebooks for position sizing were rejected for copying the journal subject.
- When a chart is the right subject, make it an actual coherent chart rather than decorative individual candles. Do not assume the rejected dripping/glass-candle liquidity experiments are approved references.
- A single image approval identifies what worked in that example; it does not approve every detail or mandate repeating its objects everywhere. Explicit new feedback updates the canonical standard and daily writing instructions.

---

`instances of Visual` — reference mockups only. Current rules: Visual (F12 and the lockup spec).

Three Founder-approved mockups (2026-10-29) that show the cover look: layout, type, color and chart style. They are references for the Designer and Pixel, not post content. Every real post gets its own cover, built to the cover spec in [[Brand]]. Source canvas (Founder only): [MindOverTicks Cover Mockups](https://claude.ai/artifact/ByZe2tcyczXJNStafCRkzX).

## The lockup (required on every cover)

- **Position:** bottom-left, 64px from the left edge and 56px from the bottom at 1200×630.
- **Icon:** the supplied logo file from the Logo section of Brand, 44px tall, 14px gap to the wordmark. Never redraw, regenerate, recolor, stretch, outline or place it on a light background (F2).
- **Wordmark:** MindOverTicks in Inter 800, 22px. "Mind" and "Ticks" white, "Over" brand blue.
- **Always both, always together.** Never the icon alone, never the wordmark alone, never the spaced "Mind Over Ticks" on a cover.
- **Domain:** top-right per Visual. These mockups show it bottom-right.
- **Pixel check before In review:** lockup present, bottom-left, icon intact, wordmark colors correct. A cover without it fails.

## Shared layout (1200×630)

- Black background. 64px side padding, 56px top and bottom.
- **Kicker:** 15px, weight 700, uppercase, 0.16em tracking, brand blue.
- **Title:** Inter 800, −0.025em tracking, line height 1.04, white, with one phrase in the accent color. 64px when the chart sits beside it, 80px when the chart sits below. Two or three lines, a short version of the post title.
- **Chart:** colored by meaning: blue neutral and the default, red bad, loss and risk, white for labels and negligible lines, optional cover-green only on a genuinely good, safe, profitable, protected or correct element. When none exists, use no green. Candles keep blue up, red down. Labels in white and text-secondary. No gradients. Chart rendered from data in code, never by an image model.
- Lockup bottom-left.

## Cover 1: Options · Greeks

[mot-cover-1-options-greeks.html](mot-cover-1-options-greeks.html)

- **Title:** What Delta Is Really Telling You. Layout: title left, chart right.
- **Chart:** Black-Scholes call delta N(d1) and put delta N(d1) − 1. Strike 100, 30 days to expiry (T = 30/365), 25% implied volatility, 4% rate, no dividends, stock price 85 to 115. At the money the call delta is 0.53 and the put delta is −0.47 (computed, not rounded to 0.50).
- **Alt text:** Cover: What Delta Is Really Telling You. Chart of Black-Scholes call delta rising from about 0 to about 1 and put delta rising from about −1 to about 0 as the stock price rises. At the money, call delta is 0.53 and put delta is −0.47.

## Cover 2: Market Sessions

[mot-cover-2-market-sessions.html](mot-cover-2-market-sessions.html)

- **Title:** Three Sessions, Three Personalities. Layout: title on top, full-width chart below.
- **Chart:** 23 hourly bars, 6 PM to 5 PM Eastern (the US index futures day). The bar heights are an illustrative activity shape, not measured data. Bars take the color of the session bracket they fall in: Asia dim blue, London brand blue, New York red. Bars outside all three brackets are neutral gray. Brackets: Tokyo 8P–2A, London 3A–11:30A, New York 9:30A–4P, so the London and New York overlap is visible. Times assume US and UK clocks are aligned; they differ by an hour for a week or two each spring and fall.
- **Alt text:** Cover: Three Sessions, Three Personalities. Bar chart of typical relative hourly activity in US index futures, 6 PM to 5 PM Eastern, with a bump at the London open, a peak after the US open and a second rise into the US close. Bars below mark Asia (Tokyo) 8 PM to 2 AM, London 3 AM to 11:30 AM and New York 9:30 AM to 4 PM Eastern.

## Cover 3: Trading Psychology

[mot-cover-3-trading-psychology.html](mot-cover-3-trading-psychology.html)

- **Title:** Why You Sell Winners Too Early. Layout: title left, chart right.
- **Chart:** 14 hypothetical candles. Each opens at the prior close and every wick covers its body. Entry marker on candle 4, exit marker at the close of candle 7, and a bracket from the exit price to the final high showing what was left on the table.
- **Alt text:** Cover: Why You Sell Winners Too Early. Candlestick chart of a hypothetical uptrend with an entry marker, a sell marker partway up, and a bracket showing the move that continued after the exit.

## Before a real post uses one of these

- Covers carry no Hypothetical label (Founder, 2026-11-09; supersedes the earlier production-label note). The post and the cover alt text say the data is hypothetical or illustrative.
- Session hours and any exchange specifics are linked to the official source with the date checked (A5, B6) before they appear on a cover.
- Recompute every number in code and match it to the post (B11, F11).
- Alt text on every export.

## Colors as built vs Brand tokens

| Role | As built in the mockups | Brand token |
| --- | --- | --- |
| Background | #000000 | #000000 |
| Brand blue | #028BFB (the exact blue in the logo file) | #1d9bf0 |
| Accent | #6EC1FF | #5cc8ff |
| Bear red | #FF4D5E | #f4212e |
| Text secondary | #8B96A5 | #8b939c |
| Text primary | #FFFFFF | #e7e9ea |

**Open for the Founder:** adopt the as-built values, or re-skin these examples to the Brand tokens. The mockups also skip two cover-spec details: the short blue rule before the kicker, and the tiny domain at top-right (they put it bottom-right). Until the Founder decides, production covers follow the Brand tokens and cover spec (F3). The lockup rule above applies either way.

## Cover-green placements on live covers

Moved here from Visual. Some were placed before the color-meaning rule and do not all follow it.

- Globex: the New York session arc and its pin
- Liquidity (v6): the spread 2¢ label at the touch
- Hedging (v3): the entry line, its label and the entry ring; the floor stays blue
- T+1: a tilted green +$ with a drop shadow beside the SETTLED label, and the second half of the arc (first half red; SOLD and SETTLED white on blue tabs; clock white)
- Partial Fills (v4): the 70 filled caption under the jigsaw
- Disposition Effect (v5): the big fish swimming away (the winner let go); the hooked boot is red
- Support & Resistance: rings on the two zone tests
- Trading Journal: the review checkmarks
- Fibonacci (v13): the 61.8% line, its label and the ring on the touch
- 1% Rule: the 1% in the title; the ring is split into 100 segments by thin black dividers, no outlines, and the 1% segment and its 1% at risk label are red
