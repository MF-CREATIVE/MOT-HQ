---
title: "Hedging: How Traders Cap a Loss, and What It Costs"
type: "Posts"
Affiliate links: true
Categories: "Futures, Hedging & Exposure, Market Stress Episodes, Options"
Format: "Explainer"
Handoff note: "PUBLISHED 8:14 AM ET 2026-11-06 (Founder ordered the deploy live after the 8:00 AM task's deploy call was denied by a permission control); version 773784c6-6d66-4379-8a1d-a3e01e08ef0f (v142), deployment 8a144581-25b8-4db9-9d11-6f5fda626c4f; rollback 34793e27-7532-4647-a165-5fd9d464889a (v141); X share POSTED 8:18 AM ET via Buffer: https://x.com/MOT_HQ/status/2118694582405705971 (X Posts row BLOG-SHARE hedging). The 8:10 share task must not post again.; indexed 3:45 PM ET 2026-11-10"
Last edited: "2026-11-12T07:23"
Level: "Core"
Live URL: "https://mindoverticks.com/posts/hedging/"
Meta description: "What hedging is, how puts, collars and index futures cap a loss, what each costs, why hedges failed in 1987 and 1993, and how to decide if you need one."
Monetization decision: "Affiliate link included"
Monetization rationale: "Core explainer on option and futures hedges; the natural next step for the reader is a strategy reference. One Amazon book link (McMillan, Options as a Strategic Investment, Library Sources approved) in the Go deeper aside with the affiliate disclosure and Associates statement adjacent. No tool tip, no other product links."
Pillar: "Risk & Execution"
Primary category: "Hedging & Exposure"
Primary keyword: "hedging explained"
Publish date: "2026-11-06"
Quality score: "87"
"Revenue methods (1-3)": "1: Amazon Associates book link, McMillan, Options as a Strategic Investment, ASIN 0735204659, tag mindovertic0e-20, Go deeper aside, rel=sponsored nofollow noopener."
Search intent: "Learn"
Site category: "Risk Management"
Slug: "hedging"
Spot-check: true
Status: "Published"
Takeaway: "A hedge trades cash up front, or some of your upside, for a limit on your downside."
notion_id: "4100ab4c572381129e56cc76c3293f02"
---

# Hedging: How Traders Cap a Loss, and What It Costs

## Brief

Founder topic, 2026-11-06, live session: all about hedging; approachable, inclusive and in-depth. Produced to the full-guide standard (Depth and coverage, Founder 2026-11-06).

- Working title: Hedging: How Traders Cap a Loss, and What It Costs (50 chars). Slug: hedging.
- Pillar / Level / Format / Role: Risk & Execution / Core / Explainer / Core subject (risk and trade management).
- Reader: a trader who holds positions through events and has heard "hedge" used for everything from puts to stop orders; no options or futures experience assumed.
- Topic gate: (1) recognizable experience: holding shares into an earnings report; (2) delivers the three numbers to compute before any put, the collar trade-off, delta as partial protection, futures sizing and basis risk, and the evidence that protection costs more than it pays back on average; (3) warrants a full article because the tools, costs, research and failures do not live on one page anywhere accessible.
- Takeaway: A hedge trades cash up front, or some of your upside, for a limit on your downside.
- Search intent + keyword: Learn; "hedging explained".
- Angle: cost first. Every tool is worked in dollars with a calculator, then the research on the price, then the two famous failures as mechanism lessons.
- Visuals: code-drawn cover (payoff floor with premium band and lockup); in-post interactive payoff chart with static SVG fallback; tables use the Liquidity conventions (horizontal scroll, swipe hint, no stacked cards).
- Internal links: trading-journal, one-percent-rule (Up next), liquidity-spread-depth-volume.
- Monetization: 1 method, Amazon book link (McMillan, Options as a Strategic Investment, Library Sources approved to link, tag mindovertic0e-20) in the Go deeper aside with disclosure and Associates statement adjacent. No tool tip. Zero other links to products.
- Spot-check: yes (first post of a new daily pipeline run in a live session; Core post with affiliate link).
- score(): curiosity 17, relevance 19, originality 16, reader value 14, shareability 12, evidence 9 = 87.

## Source pack

All opened November 6, 2026 (WebFetch after WebSearch).

- Brady Report (Presidential Task Force on Market Mechanisms, 1988), [sechistorical.org](http://sechistorical.org) PDF: Dow 508 pts / 22.6% (p. 1); portfolio insurance description (Ch. 2); $60 to $90 billion under PI (p. 29); Oct 19 insurer sales $4 bn equivalent / 34,500 contracts / over 40% of futures volume excl. locals; just under $2 bn stock by three insurers; "small fraction of the sales dictated by the formulas" (p. 36); role in the break (p. 41).
- McGraw-Hill case supplement, Metallgesellschaft: over 150 million barrels by Sept 1993, up to 10 years; stack-and-roll; negative net convenience yield (contango) and roll premium; huge margin calls; losses over $1 billion; $1.9 bn rescue by 120 banks; oil up about 40% within eight months.
- SEC Office of Investor Education and Advocacy, Updated Investor Bulletin: Leveraged and Inverse ETFs, Aug 29, 2023 ([investor.gov](http://investor.gov)): two-day example index −1% vs 2x −4%; four-month index +2%, 2x −6%, 2x inverse −25%; 3x inverse −90% vs index +8%.
- CME FAQ Micro E-mini Equity Index Futures: $5 multiplier; 0.25 pt = $1.25; Sun to Fri 6:00 p.m. to 5:00 p.m. ET; available May 6, 2019; margins indicative.
- CME Midwest Grain Trade history: CBOT formed around 1848; standardized futures 1865; set prices between harvests.
- CME Options Delta primer: calls 0 to 1, puts 0 to −1, at the money near 50, out of the money below; delta as hedge ratio example.
- CFTC Disaggregated COT Explanatory Notes: category definitions; commercial hedging sentence.
- FINRA Regulatory Notice 21-15 (Apr 9, 2021): Rule 2360 approval, due diligence, ODD title, customer agreement.
- Federal Reserve Bank of Dallas WP 8001 (Hicks, 1980): hedge ratio = cov/var(futures); effectiveness = variance removed; follows Ederington (1979).
- Carr and Wu, Variance Risk Premia (NYU working paper, 2004 version): Jan 1996 to Feb 2003, 5 indexes and 35 stocks, negative mean premia for all indexes. RePEc record: RFS 22(3), 1311 to 1341, 2009.
- Israelov and Nielsen (2015) JPM 41(4): abstract via UEA CFA Digest record; AQR page for the paper title.
- Cboe PPUT Methodology (5% OTM monthly put, roll third Friday, base June 30 1986 = 100, launched Aug 3 2015, backtested before launch); Cboe Insights, July 15 2021: 35 vs 18 monthly declines of 6%+; 2008 and 2020 outperformance by more than 10 points.
- Fidelity Options Strategy Guide: protective put (max risk, break-even, time erosion, married put) and collar (share for share, forgoes gains above the strike, early assignment before ex-dividend).
- IRS About Publication 550 (tax year 2025).
- Not used: CFTC Glossary (live page not surfaced by search; archive copies not used by rule); OCC pages (not surfaced).

## Draft

Built from source pack in /scratchpad/hedge/`build.py`; all numbers from `calc.py` (Decimal). Final HTML is the POST_HG constant in the staged Worker version (see release record below). About 6,570 words, 29 min read, 16 H2 sections, TOC, Terms box, 4 stat tiles, 3 worked examples, interactive payoff calculator with static SVG fallback, evidence scorecard (12 rows), Limits, What to keep, grouped Sources.

## Claim log

Independent fact-check agent, round 1: 67 claims logged; 50 VERIFIED, 15 PARTIAL (precision or attribution), 1 UNVERIFIED (broker approval levels), 1 WRONG (break-even sentence). All arithmetic recomputed with exact rational math and matched. Round-1 verdict REVISE. All required fixes applied (break-even sentence corrected; Metallgesellschaft "monthly" and "hundreds of millions" removed and figures attributed to the case account; SEC attribution corrected; unsupported broker-level and "most futures volume" claims removed; CFTC definitions paraphrased with one 7-word quote; Brady quote cut to 12 words). Round 2 recorded in the release record.

## Edit notes

Independent editing and compliance agent, round 1: Tier 2; no BLOCK, no HOLD trigger; ship rule not met (Accuracy 4, Clarity 3) on 18 must-fix items (B4 wording, B5 futures loss mechanics beyond margin, undefined terms, paragraphs over 4 sentences, TOC completeness, verbatim-quote length). All 18 applied plus most should-fix and nits. Round 2 recorded in the release record.

## Visuals

Cover (current, 2026-11-06 evening): hedging-2026-v3.webp, candlestick chart with an earnings displacement candle through entry, put strike, premium band and floor; Founder-approved reference; see HQ Change Log. Original cover: code-drawn 1200x630, solid black, payoff floor with premium band, lockup at 64/56 verified by measurement (logo 64,530 44x44; Inter loaded) in Cloudflare Browser Rendering; file /img/covers/hedging-2026-v1.webp, 24,626 bytes, sha256 a7c28ce7d3593e031318d6337ab8f2d9272f76ff0e5d7291f75bdc0796879ae3. Twin render viewed locally at full size. In-post: inline SVG payoff chart drawn by code from the example data (static default plus JS-updated), aria-labelled; no image asset. Mobile twin render at 390px: no horizontal overflow; calculator and tables checked.

## Final QA

See release record (child page) once staged.

[[Hedging — release record 2026-11-06]]
