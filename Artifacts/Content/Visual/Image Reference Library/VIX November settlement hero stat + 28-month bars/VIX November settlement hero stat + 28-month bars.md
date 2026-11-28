---
title: "VIX November settlement: hero stat + 28-month bars"
type: "Image Reference Library"
Avoid: "Muted all-blue palettes with a white hero (too flat). Condensed all-caps display fonts (read loud, not pro). Headline running into the chart column. Watermark text behind bars. More than five labels in the chart. Copying this exact layout for every stat card: keep the theme, change the form."
Canvas: "1200×675 (16:9), exported at 2× (2400×1350), solid #000000"
Date: "2026-11-18"
Elements: "Bar chart, Hero number, Logo lockup, Reference line, Stat rows"
Fonts: "Geist, Geist Mono, Inter, Inter Display"
Format: "X image"
Founder feedback: "v1 brand recolor too muted: \"the previous version was bolder\". Asked for better fonts, then \"sharper, more professional\" (Barlow Condensed rejected for Inter Display + Geist Mono). Asked to polish proportions and hierarchy, then add the logo scaled to the wordmark. Final version approved and stored as the first reference, 2026-11-18."
Image: "VIX%20November%20settlement%20hero%20stat%20+%2028-month%20bars/vix-settlement-nov-2026.png"
Palette: "Accent blue, Bear red, Black, Brand blue, White"
Ref ID: "IMGREF-1"
Remix ideas: "Any single-number story: CPI print vs last 12, put/call ratio spike, a record volume day, a session range vs its average. Swap the chart form to fit the point (unit squares, two bars, a ring, a sequence) while keeping the hero-left / evidence-right grid, the mono labels and the lockup. Flip the accent by meaning: green for a good or safe outcome, blue for neutral, red only for risk."
Status: "Approved"
Style: "Data terminal"
Topic: "Volatility"
What works: "One loud accent carries the story: the red hero number, the red current bar and the red dashed reference line are the same color, so the eye goes number → bar → line. Two columns on one 72px grid: the story column (label, hero, headline, stats) on the left and the evidence (chart) on the right, with shared top label line and the chart baseline level with the stats. Three tiers: hero > headline and chart > quiet gray metadata. Precision type (Inter Display tight, Geist Mono data) reads professional, not shouty."
notion_id: "41c0ab4c572381bfaa6eece9297621c6"
---

# VIX November settlement: hero stat + 28-month bars

![VIX November 2026 final settlement, 24.25: hero stat with 28 monthly settlement bars, Aug 2024 to Nov 2026](vix-settlement-nov-2026.png)

VIX November 2026 final settlement, 24.25: hero stat with 28 monthly settlement bars, Aug 2024 to Nov 2026

## Theme spec (reuse the system, not the layout)

- **Canvas:** 1200×675 for X (16:9), rendered at 2× in code. Solid #000000, no gridlines behind content, no gradients.
- **Grid:** 72px margins on all sides. Story column x 72–544, evidence column x 676–1128. Small mono labels share one line (y 136). Chart top aligns with the top of the hero digits; chart baseline aligns with the bottom of the stat rows. Footer row: lockup left, source right, on one center line.
- **Hierarchy:** 1) hero number, the only large accent shape; 2) headline (white, key phrase in brand blue) and the chart; 3) stat rows (white mono numbers, gray labels); 4) labels, axis and source in gray, dimmest last.
- **Type:** hero Inter Display Bold 190px, tracking −0.055em, tabular figures. Headline Inter Display SemiBold 34px, tracking −0.022em, sentence case. Data, labels, axis, date and source in Geist Mono 400–600, 11–17px, uppercase labels tracked +0.10em. Stat labels Geist Medium 15px. Wordmark Inter ExtraBold (lockup spec).
- **Color by meaning:** bear red #f4212e = the risk story (hero, current bar, reference line). Brand blue #1d9bf0 = neutral data (history bars at 50% opacity, the April 2025 peak at 100%) and the headline phrase. Accent blue #5cc8ff = kicker. Text #e7e9ea, secondary #8b939c / #7d858e, quiet #5b636c, hairlines #1a1d22 / #16191f. No cover green: nothing in this story is good or safe.
- **Chart marks:** 28 bars, 10px wide, 2px rounded tops, square at the baseline; faint gridlines at 10/20/30; one dashed 1px reference line; only three value labels (31.91, 24.25 and the dates).
- **Lockup:** the real logo file ([mindoverticks.com/img/logo-512.png](http://mindoverticks.com/img/logo-512.png)), never redrawn. Icon height = 2× wordmark size (40px icon, 20px wordmark), gap 13px, wordmark centered on the icon, on the left margin.

## Data note

Known published values: Apr 2025 31.91, Oct 2026 16.82, Nov 2026 24.25, Tuesday close 25.46. The other 25 bar heights were measured from the source graphic's pixels (about ±0.3) and are unlabeled; the build asserts 28 bars, +7.43 points, and that no month between Apr 2025 and Nov 2026 reaches 24.25. Confirm against Cboe settlement history before reusing the series.

## Fonts note

Inter Display, Geist and Geist Mono were Founder-directed for this piece on 2026-11-18. Rule F3 (Content) still names Inter and JetBrains Mono as the brand fonts; follow F3 unless the Founder extends this pairing.

## Iteration path

1. Brand recolor of a yellow source graphic: rejected as too muted.
2. Bolder: one loud red accent, brighter and chunkier bars.
3. Barlow Condensed + JetBrains Mono: replaced as not sharp enough.
4. Proportions on one grid, three-tier hierarchy.
5. Inter Display + Geist Mono, lighter weights, tighter tracking.
6. Logo lockup added. Approved.
