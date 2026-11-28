---
title: "The Greeks: Gamma"
type: "Posts"
Affiliate links: true
Categories: "Hedging & Exposure, Options"
Format: "Series part"
Handoff note: "2026-11-07: Founder override of the depth standard for this post only. Shortened to the core lesson (research, history, rules, myths, scorecard, dollar gamma removed), converted to markdown format, simpler calculator. Rollback: history/posts/http://options-gamma.md@2026-11-07T15:29:11-05:00.; indexed 8:00 PM ET 2026-11-13"
Last edited: "2026-11-13T20:01"
Level: "Core"
Live URL: "https://mindoverticks.com/posts/options-gamma/"
Meta description: "Gamma explained simply: how fast delta changes, where gamma peaks, what it costs in theta, gamma scalping, short-gamma risk and expiration day."
Monetization decision: "Affiliate link included"
Monetization rationale: "Same two Amazon Associates book links as Parts 1 and 2 in Further reading (tag mindovertic0e-20, rel sponsored nofollow noopener): Passarelli, Trading Options Greeks (1118133161) and Natenberg, Option Volatility and Pricing (0071818774). Both cover gamma, hedging and implied vs realized volatility. Website disclosure and Amazon Associates statement adjacent."
Notes: "Founder order 2026-11-07: 'Write a blog post for gamma. Use green selectively.' and 'Publish now, no X share.' Live 2026-11-07 ~2:30 AM ET. Worker mot-footer-xlink version 9ae93979-8cce-4c22-9fae-21206436dd0b, deployment f6d6c0ee-4547-4d21-84d8-d26d2c24f6dc; rollback 6161ec4b-3173-48f0-a60f-563e117f00eb (rebased onto a concurrent home-page release; planned base a2c6fbd0 had moved). Cover /img/covers/options-gamma-2026-v1.webp?v=076be25e (1200x630 webp, 44,696 bytes), Founder-approved blue mythological design (Inter Black Γ carved, ΓΑΜΜΑ plinth), rendered in Cloudflare Browser Rendering from a hash-verified template; local twin render matched the approved build. 27-minute read, 20 H2s, 2 SVG figures, gamma vs theta calculator, 3 sourced stat tiles. Green used only for gains, Reality tags, strong grades, What-to-keep checks, the profit zone of the P&L chart and positive calculator P&L. Two independent agent reviews (fact-check; editing and compliance): both FAILED first pass; all must-fix items applied (breakevens aligned to Part 2's 533-share hedge, 7-day breakeven $1.34, week totals, parity wording, 2022 dates, GME myth reframed as unsettled, 0DTE evidence framed as young, pin-risk wording, jargon glosses, chart colors). No second review round was run at the Founder's request to publish quickly. Not done: research Finding 1 figures (16.5 bp) not added; Part 1 and Part 2 Up next boxes not yet linked to Part 3. No X share by Founder order."
Part: "3"
Pillar: "Markets & Instruments"
Primary category: "Options"
Primary keyword: "option gamma"
Publish date: "2026-11-07T02:30"
Search intent: "Learn"
Series:
  - "[[The Options Greeks]]"
Site category: "Options"
Slug: "options-gamma"
Spot-check: false
Status: "Published"
Takeaway: "Gamma is how fast your exposure changes as the stock moves: owning it pays when the stock moves a lot and costs time decay when it doesn't, and selling it reverses both."
notion_id: "4110ab4c572381aab775cfedd81795e5"
---

# The Greeks: Gamma

## Brief

Series part 3 of The Greeks. Founder asked for a gamma post with green used selectively, published now, site only. Reader: options trader who has read Parts 1 and 2. Takeaway: gamma is how fast exposure changes; owning it pays on big moves and costs theta, selling it reverses both. Angle beyond Part 1: gamma as curvature, delta+gamma approximation, where gamma piles up (strike, time, IV), long vs short gamma by position, gamma-theta breakeven tied to IV, a week of gamma scalping (busy vs quiet), short-straddle loss acceleration, dollar gamma, 0DTE and pin risk, dealer-gamma research.

## Source pack

Black & Scholes 1973 (JPE); Ni, Pearson & Poteshman 2005 (JFE); Ni, Pearson, Poteshman & White 2021 (RFS) and 2006 working paper; Baltussen, Da, Lammers & Martens 2021 (JFE); Dim, Eraker & Vilkov 2024 (Oxford seminar abstract); Cboe (Xu 2023 0DTE analysis; FY2025 volume release; Feb 3 and Apr 13 2022 releases); SEC staff report Oct 14 2021 p. 30; CLS Blue Sky critique Feb 22 2022; FINRA Information Notice Feb 3 2021; Phlx memo 1107-08; OCC equity option specs; Cboe SPX specs. All opened 2026-11-07.

## Draft

Live at [https://mindoverticks.com/posts/options-gamma/](https://mindoverticks.com/posts/options-gamma/) (POST_GM in Worker mot-footer-xlink).

## Claim log

All numbers computed in Python (Black-Scholes, S 100, K 100, 30 days, IV 25%, r 4%, no dividend) and independently recomputed by the fact-check agent: gamma 0.0555, delta 0.505/0.560 slope check, share-equivalents 477/533/587 and 226/506/781, approximation table, gamma by strike/days and IV, position gammas, hedged breakevens -$1.35/+$1.40 with 533 shares, breakeven table ($1.38/$1.34/$1.33/$1.32), busy week +$446 (calls -$276, hedge +$722), quiet week -$250, short straddle table ($571 premium, -$441/-$515 at $10), dollar gamma $5,548 / $55,395 / $304,823.

## Edit notes

Fact-check: FAIL with 5 must-fix items, all fixed. Editing and compliance: FAIL with 12 must-fix items; all applied except the requested 16.5 bp figure for Finding 1 (not independently opened). No em dashes. Meta 150 characters. Tags: Options, Greeks, Hedging, Risk Management, Implied Volatility.

## Visuals

Cover: blue mythological Gamma (Founder-directed series), carved Inter Black Γ, laurel wreath, ΓΑΜΜΑ plinth, Greek key. In-post SVGs: gamma by stock price at 30/7/1 days (neutral colors); hedged one-day P&L by move (green profit zone, red loss zone). Alt text on all.

## Final QA

Verified live via Cloudflare Browser Rendering at 375px: title, canonical, og:image, twitter card summary_large_image, description, H1, cover loads (1200 wide), 2 figures, TOC anchors all resolve, no horizontal overflow, calculator renders (+55.5, -$53, -$1.35 / +$1.40, +$55, Sell 108). Home and /posts/ show it as the first card; /index.xml first item; sitemap lists it; Delta, Part 1, Liquidity, Hedging, Disclaimer, Affiliate disclosure, categories and tags pages return 200; cover returns 200 image/webp; no-slash URL redirects. KV temp keys deleted.
