---
title: "Expectancy: The Number That Says Whether a Strategy Can Work"
type: "Posts"
Affiliate links: true
Categories: "Journaling & Review, Position Sizing"
Format: "Series part"
Handoff note: "X image post posted 2026-11-09 9:26 PM ET (Buffer 6af28009b59b34913a4e0f34, https://x.com/2116649081858650112/status/2119979863629001129; X Posts row [[Huygens's 1657 tract on games of chance never uses the word probability. It works with a player's expectation instead]]; image /img/social/expectancy-x-2026-11-09-v2.webp). X share posted 2026-11-09 8:29 AM ET (Buffer 6af1ca000e7d384a34daff4b, https://x.com/2116649081858650112/status/2119784445825651110; X Posts row [[A 70% win rate can still lose money]]). Prior: REVISED 7:30 PM ET 2026-11-08 on Founder order; file posts/http://expectancy.md; rollback history/posts/http://expectancy.md@2026-11-09T00:30:00.078Z plus index.prev.json"
Last edited: "2026-11-12T07:23"
Level: "Core"
Live URL: "https://mindoverticks.com/posts/expectancy/"
Meta description: "Expectancy explained: how win rate, payoff and costs set what one trade is worth, the breakeven line, sample size, and what studies of real traders found."
Monetization decision: "Affiliate link included"
Monetization rationale: "Reader need: after learning expectancy and R, the natural next step is a trader's framework built on them. One Amazon Associates book link in the Go deeper aside after What to keep: Van K. Tharp, Trade Your Way to Financial Freedom, 2nd ed. (ISBN 007147871X; Library Sources row [[Trade Your Way to Financial Freedom]], Approved to link YES, No Amazon listing NO). Fit verified via McGraw Hill catalog contents (Ch. 8 R multiples, Ch. 9 Expectancy, Ch. 15 Position Sizing). Tag mindovertic0e-20, rel sponsored nofollow noopener; website disclosure and Amazon Associates statement adjacent before the link. No read/tested claim, no price. No tool tip."
Notes: "Revision 2026-11-08: tables, stat tiles and probability lists removed; 3 dataviz charts (bars per trade, needs-vs-has, range bars); Canva summary card DAHaYA05kr4 (v3 asset); selective green; blue-dominant accents. Release H2 on the release record page."
Part: "1"
Pillar: "Theory & Quant"
Primary keyword: "trading expectancy"
Priority: "Launch"
Publish date: "2026-11-08T08:00"
Quality score: "84"
"Revenue methods (1-3)": "1: Amazon Associates book link, Tharp, Trade Your Way to Financial Freedom (2nd ed.), ASIN 007147871X, tag mindovertic0e-20, Go deeper aside, rel=sponsored nofollow noopener."
Search intent: "Learn"
Series:
  - "[[Quant Basics for Discretionary Traders]]"
Site category: "Trading Performance"
Slug: "expectancy"
Spot-check: true
Status: "Published"
Takeaway: "Expectancy is the average profit or loss per trade; a strategy can only work over time if that number stays above zero after costs."
notion_id: "4070ab4c57238197919bd7739b321d18"
---

# Expectancy: The Number That Says Whether a Strategy Can Work

## Brief

Daily blog run 2026-11-08 (develop and stage). Working title: Expectancy: The Number That Says Whether a Strategy Can Work. Pillar Theory & Quant; Series Quant Basics for Discretionary Traders, part 1 of 8; Level Core; role: core subject (evaluating methods). Reader: discretionary trader who tracks win rate; prerequisites none. Topic gate: (1) recognizable experience: high win rate yet losing money; (2) delivers the formula, breakeven line, cost effect, sample-size judgment and a calculator; (3) warrants a full guide because each piece changes how a trader reads their own record. Takeaway: Expectancy is the average profit or loss per trade; a strategy can only work over time if that number stays above zero after costs. Search intent Learn; primary keyword "trading expectancy". Angle top results lack: sample-size uncertainty and research on net vs gross results. score(): curiosity 16, relevance 18, originality 14, reader value 14, shareability 12, evidence 10 = 84 (strong). Role balance: last 15 posts are mostly core/instrument mechanics plus 2 reference explainers; this is not a reference explainer. Length: ~3,830 words / 16 min, slightly under the Core band; coverage complete (definition, mechanism, worked example, calculator, research with figures, history, checklist, scorecard, Limits, What to keep, grouped sources); no rules in force apply to this topic, so there is no rules-with-check-date section. Spot-check YES: first post of a new series. Monetization: 1 method (Amazon book, Tharp), no tool tip.

## Source pack

All opened 2026-11-08: OpenStax Statistics 4.2 (expected value, quote "the long-term average or mean"); OpenStax Statistics ch.7 key terms (standard error σ/√n); Encyclopedia of Mathematics, Huygens (1654 letters, 1655 France, 1657 De ratiociniis, no word probability); McGraw Hill catalog, Tharp 2nd ed. (ToC ch. 8, 9, 15); Barber & Odean 2000 PDF (66,465 households, 1991-96, 11.4% vs 17.9%, turnover >75%, similar gross returns); EconPapers record Barber, Lee, Liu & Odean 2014 JFM 18:1-24 (61.3/37.9, −11.5/−28.9 bps, <1%); authors' May 2011 working paper (all TSE trading, pure electronic limit order market, day-trade definition in any order); NBER w20592 Harvey, Liu & Zhu (t > 3.0). [investor.gov](http://investor.gov) bid-ask page opened but had no definition text; not used.

## Draft

Post text is not duplicated here (Content Store invariant: one post, one file). Source of truth: mot-content staged/`expectancy.md`, sha256 a0fa896d4732d73d108499f67f2f3e1e61de99b5512c843a2816ad7a3483cb2c, 32,671 bytes.

## Claim log

Completed by the independent fact-check agent (31 claims): all supported after round 2. Round 1 gaps: Taiwan market description and day-trader definition not in cited abstract (fixed by citing the 2011 working paper for data/definitions); turnover "about 75%" changed to "more than 75%"; "often" removed; history wording narrowed. All math recomputed in code by writer and both reviewers: A −$20, B +$60/+0.4R, breakevens 66.7/50/40/33.3/25%, cost cases +$50 and −$2, SD 1.908R, SE table, t 2.10 at 100 and 2.96 at 200, behind-after-30 12.4%, after-100 1.2%, 0.65^10 = 1.35%, streak ≥8/≥10: 69%/37% (100 trades), 91%/62% (200), 23.4/61.3 = 38%.

## Edit notes

Editing/compliance agent round 1 REVISE: two paragraphs over 4 sentences, missing glosses (t-statistic, standard deviation), cover lacked hypothetical label, one E2 tell, short length to be justified. All applied. Round 2 PASS: Usefulness 5, Clarity 5, Originality 4, Voice 4, Visuals 4; zero Never-write hits; zero em dashes; Tier 2.

## Visuals

Cover /img/covers/expectancy-2026-v1.webp?v=215d1f42 (1200x630 webp, 31,102 bytes): balance scale tipping toward two blue +3R blocks vs four red −1R blocks, grey Hypothetical label, single cover-green element (pill "positive expectancy"). Rendered with Cloudflare Browser Rendering, Inter embedded from mot-content; probe: logo naturalWidth 96, left 64, bottom 574, Inter loaded. Visual check was a local twin render (Playwright, fontsource Inter, placeholder logo square) at full size and 390px. In-post: inline SVG breakeven chart (blue/red/white only, no green), labeled hypothetical, aria-label with key numbers.

## Final QA

Title 60 chars; meta 154 chars; dek one sentence; slug expectancy; TOC 16 entries all resolve; tags 4 (Expectancy new; Risk Management, Position Sizing, Trade Review reused); pillar exact; 1 revenue method with adjacent disclosure and Amazon statement; hypotheticals labeled; internal links /posts/one-percent-rule/, /posts/trading-journal/, /posts/liquidity-spread-depth-volume/, /posts/disposition-effect/, /disclaimer/, /affiliate-disclosure/ all 200 (checked 2026-11-08); /tools/ returned 404 and is not linked. Preview at 390 and 1280: title renders, cover and logo load, tables scroll inside their box, no horizontal overflow, calculator shows +$60.00 / +0.40R / 25.0% / +$6,000.00, noindex. Compliance gate NOT ACTIVE: manual checklist only, no clearance claimed. No human review.

[Expectancy — release record 2026-11-08 (staged)](Expectancy%20The%20Number%20That%20Says%20Whether%20a%20Strategy/Expectancy%20%E2%80%94%20release%20record%202026-11-08%20(staged)%204120ab4c57238136951be95bdb1e7783.md)
