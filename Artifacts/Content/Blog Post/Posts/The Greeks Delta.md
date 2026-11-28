---
title: "The Greeks: Delta"
type: "Posts"
Affiliate links: true
Categories: "Hedging & Exposure, Options"
Format: "Series part"
Handoff note: "2026-11-07: Founder override of the depth standard for this post only. Shortened to the core lesson (research, history, rules, myths, scorecard removed), converted to markdown format, simpler 5-input calculator. Rollback: history/posts/http://options-delta.md@2026-11-07T15:29:11-05:00."
Last edited: "2026-11-12T07:23"
Level: "Core"
Live URL: "https://mindoverticks.com/posts/options-delta/"
Meta description: "Delta explained simply: how much an option moves when its stock moves, why delta keeps changing, and how to use it to size and hedge a position."
Monetization decision: "Affiliate link included"
Monetization rationale: "Same two Amazon Associates book links as Part 1 in Further reading (tag mindovertic0e-20, rel sponsored nofollow noopener): Passarelli, Trading Options Greeks (1118133161) and Natenberg, Option Volatility and Pricing (0071818774). Both extend delta hedging directly. Website disclosure and Amazon Associates statement adjacent."
Notes: "Founder order 2026-11-06: 'Publish tonight, but only the site not on X', a deeper, approachable expansion of Part 1, shorter than Part 1. Live 2026-11-06 11:52 PM ET. Worker mot-footer-xlink version 5c38d8f8-764d-4e76-adee-7aa76dbf66f5, deployment d9e4a654-41eb-4e39-9b01-e3583db00cf5; rollback 5d9b10ba-1c17-4281-abbf-6145c9f6c22b. Cover /img/covers/options-delta-2026-v1.webp?v=c2bf3b76 (1200x630 webp, 49,042 bytes), Founder-approved green mythological design (real Inter Black Δ glyph, carved), rendered in Cloudflare Browser Rendering from a hash-verified template; local twin render matched the approved cover (mean pixel diff 1.2/255). 18-minute read, 19 H2s, position delta calculator, one in-post SVG figure. Two independent agent reviews (fact-check, editing and compliance): both PASS after fixes. No X share by Founder order."
Part: "2"
Pillar: "Markets & Instruments"
Primary category: "Options"
Primary keyword: "option delta"
Publish date: "2026-11-06T23:52"
Search intent: "Learn"
Series:
  - "[[The Options Greeks]]"
Site category: "Options"
Slug: "options-delta"
Spot-check: false
Status: "Published"
Takeaway: "Delta is the exchange rate between an option and its stock, and it keeps changing while you hold, so recheck it instead of remembering it."
notion_id: "4110ab4c572381b09b10d16758dc1b08"
---

# The Greeks: Delta

## Brief

Series part 2 of The Greeks. Founder asked for a deeper, more approachable expansion of Part 1's delta section, shorter than Part 1 (24 min). Reader: intermediate options trader who has read Part 1. Takeaway: delta is an exchange rate that drifts; recheck it. Angle beyond Part 1: delta as slope, drift with price, time and IV, put delta and the 1.00 rule, hedge ratio with a worked hedge, position and dollar delta, delta vs N(d2), history of delta hedging.

## Source pack

Black & Scholes 1973 (JPE); Stoll 1969 (JF); Bakshi & Kapadia 2003 (RFS); Ni, Pearson, Poteshman & White 2021 (RFS); UC Irvine Libraries Thorp exhibit; Thorp interview (Benzinga); Shiller 1988 NBER chapter quoting Brady Commission p. 36; OCC equity option specifications; Cboe SPX specifications. All opened 2026-11-06.

## Draft

Live at [https://mindoverticks.com/posts/options-delta/](https://mindoverticks.com/posts/options-delta/) (POST_DL in Worker mot-footer-xlink).

## Claim log

All numbers computed in Python (Black-Scholes, S 100, K 100, 30 days, IV 25%, r 4%, no dividend) and independently recomputed by the fact-check agent: call 3.02, delta 0.533, put -0.467, slope check 2.76/3.29, +0.56/-0.50 reprice, drift tables, hedge P&L +55/-53/+62 and breakevens 1.40/1.35, rebalances 108/115, position deltas, dollar delta, N(d2) column, $103.02 breakeven. Fact-check found the 1967 timeline citation mismatch, the parity wording and the IV wording; all fixed and re-verified.

## Edit notes

Editing and compliance review: initial BLOCK (TOC missing two H2s; B5 short-selling and short-straddle risk notes; wording). All 16 fixes applied; re-review PASS. Scores: Accuracy 5, Clarity 5, Voice 4, Structure 5, Compliance 5. No em dashes, no banned phrases, no green in body styling.

## Visuals

Cover: green mythological Delta (Founder-directed), real Inter Black glyph carved with a distance-field chisel, laurel wreath, plinth inscribed ΔΕΛΤΑ, Greek key. In-post SVG: call value curve with tangent at $100 (slope 0.53), hypothetical label. Alt text on both.

## Final QA

Verified live via Cloudflare Browser Rendering at 375px: 200, title, canonical, og:image, twitter:card summary_large_image, cover 200 image/webp, no horizontal overflow, TOC anchors all resolve, calculator renders (+532.6, Sell 533). Home, /posts/ (first card), /index.xml, /sitemap.xml, category and tag pages list it; older posts, disclaimer and affiliate disclosure 200; no-slash URL redirects. Not done: Part 1's Up next box still says Part 2 is coming (Part 1 unchanged).
