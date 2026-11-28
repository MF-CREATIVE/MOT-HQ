---
title: "The Greeks: Theta"
type: "Posts"
Affiliate links: true
Categories: "Options"
Format: "Series part"
Handoff note: "2026-11-07: Founder override of the depth standard for this post only. Shortened to the core lesson (research, history, rules, myths, scorecard, calendar spreads removed), converted to markdown format, simpler calculator. Rollback: history/posts/http://options-theta.md@2026-11-07T15:29:11-05:00.; indexed 8:00 PM ET 2026-11-13"
Last edited: "2026-11-13T20:01"
Level: "Core"
Live URL: "https://mindoverticks.com/posts/options-theta/"
Meta description: "Theta explained simply: what an option loses each day, why decay speeds up near expiration, who collects it, and what weekends and earnings do to it."
Monetization decision: "Affiliate link included"
Monetization rationale: "Same two Amazon Associates book links as Parts 1 to 3 in Further reading (tag mindovertic0e-20, rel sponsored nofollow noopener): Passarelli, Trading Options Greeks (1118133161) and Natenberg, Option Volatility and Pricing (0071818774). Both cover time decay. Website disclosure and Amazon Associates statement placed before the links."
Notes: "Founder order 2026-11-07: 'Develop a post for \"The Greeks: Theta\", it'll be Part 4. Use green selectively.' Release per Founder's answer earlier the same day: publish today, site only. Live 2026-11-07 ~12:00 PM ET. Published through the KV content store (mot-content): posts/http://options-theta.md (format html), index.json entry added, index.prev.json written, cover at assets/img/covers/options-theta-2026-v1.webp (?v=4f9acedc, 44,682 bytes, ct image/webp), cache purged for home, /posts/, /index.xml, /sitemap.xml and the post URL. No Worker change. Cover: Founder-approved red mythological design (Inter Black Θ carved, ΘΗΤΑ plinth), rendered in Cloudflare Browser Rendering from a hash-verified template with Inter loaded from the content store. 21-minute read, 21 H2s, 10 SVG figures generated from a hash-checked script (no number tables except the scorecard), time decay calculator, 3 stat tiles. Green used only for gains (hedged short straddle profit zone, calendar spread profit zone, positive calculator P&L), Reality tags, strong grades and What-to-keep checks; red for losses. Two independent agent reviews (fact-check; editing and compliance): both FAILED first pass; all must-fix items applied. Not done: Gamma's Up next box and the Part 1 to 3 parts lists don't link to Theta yet. No X share by Founder order."
Part: "4"
Pillar: "Markets & Instruments"
Primary category: "Options"
Primary keyword: "option theta"
Publish date: "2026-11-07T12:00"
Search intent: "Learn"
Series:
  - "[[The Options Greeks]]"
Site category: "Options"
Slug: "options-theta"
Spot-check: false
Status: "Published"
Takeaway: "Theta is what an option loses for each day that passes with nothing else changing: owners pay it, sellers collect it, and for at-the-money options the daily bill grows as expiration nears."
notion_id: "4110ab4c57238117b22fed53b1be458f"
---

# The Greeks: Theta

## Brief

Series part 4 of The Greeks. Founder asked for a Theta post with green used selectively, published today, site only, with visuals instead of number-heavy tables. Reader: options trader who has read Parts 1 to 3. Takeaway: theta is what an option loses per day with nothing else changing; owners pay it, sellers collect it, and the at-the-money bill grows near expiration. Angle: decay curve (first vs last 15 days), daily bill by days left, theta across stock prices, dollars vs percent by strike, IV effect, who pays and collects by position, theta as the price of gamma (hedged short straddle), weekends and the clock, earnings IV crush, calendar spreads, positive theta on deep ITM European puts, research on weekends, overnight returns and earnings straddles.

## Source pack

Black & Scholes 1973 (JPE); Jones & Shemesh 2018 (JF 73(2), abstract via IDEAS); Muravyev & Ni 2020 (JFE 136(1), abstract via EconPapers and SUFE newsletter); Gao, Xing & Zhang 2018 (JFQA 53(6), EconPapers); OCC filing SR-OCC-2013-04 (Federal Register May 6, 2013); OCC equity option specifications; FINRA Information Notice Feb 3 2021; Phlx memo 1107-08; Cboe strategy-based margin; Cboe Apr 13 2022 release. All opened 2026-11-07.

## Draft

Live at [https://mindoverticks.com/posts/options-theta/](https://mindoverticks.com/posts/options-theta/) (KV key posts/`options-theta.md`).

## Claim log

All numbers computed in Python (Black-Scholes, S 100, K 100, 30 days, IV 25%, r 4%, no dividend, 365-day year) and independently recomputed by the fact-check agent: call $3.02, put $2.69, theta -$0.053 (call) and -$0.042 (put); one-day check $3.0211 to $2.9677; decay path $3,021 / $2,968 / $2,103 (15 days left) / $1,419 (7 days); first 15 days -$0.92, last 15 -$2.10, final week 47%; daily bill $33/$39/$53/$75/$104/$156/$266 and 0.6%/0.9%/1.8%/3.7%/7.3%/17%/51%; last day $528; by strike $23/$43/$53/$43/$23 and 0.2%/0.7%/1.8%/3.7%/6.5%; IV $34/$53/$81/$119 at ~1.7-1.8%; positions (short straddle +$95, covered call +$43, iron condor +$38, short put +$32, calendar +$14, call spread -$10, protective put -$32, long put -$42, long call -$53, long straddle -$95); margin ~$23,021; hedged short straddle (65 shares) +$96 still, breakevens ~±$1.30, $3: -$391/-$418, $4: -$756/-$812, $5: -$1,210/-$1,310; weekend $393 week, $56/day calendar, $79/day trading, Fri-Mon $168 vs $79; earnings 7d@60% $3,351, theta $242, 6d@25% $1,311, drop $2,040 (8.4 days), straddle BE +$6.50/-$6.65; calendar cost $1,344, theta +$14, max +$1,677, BEs ~$96/$105, rally floor ~-$1,000; deep ITM put at $70: $29.67, +1.1¢/day.

## Edit notes

Fact-check: FAIL (hook date, calendar rally loss, 'every option', alt text rounding, weekend $169 vs $168, straddle BE, positions caption, 'most' standard contracts, calculator edge cases); all fixed. Editing and compliance: FAIL (hook wording, hypothetical framing, 'A teaching tool, not a quote', delta and hedging undefined, jargon glosses, IV crush unused, short/long theta wording, unclear reference, positive-theta scope, BE precision); all applied. No em dashes. Meta 160 characters; title 17. Tags: Options, Greeks, Risk Management, Implied Volatility, Black-Scholes.

## Visuals

Cover: red mythological Theta (Founder-directed series), carved Inter Black Θ, laurel wreath, ΘΗΤΑ plinth, Greek key. Ten in-post SVGs: decay path, daily bill, theta by stock price, dollars vs percent by strike, IV, positions, hedged short straddle P&L (green gain, red loss), weekend clock, earnings crush, calendar spread P&L (green gain, red loss). Alt text on all.

## Final QA

Staged preview checked via Browser Rendering at 375px: title, description, og:image, noindex on preview, cover 1200 wide, 10 figures, 21 H2s, TOC anchors resolve, no horizontal overflow, calculator renders ($3,021 / -$53 / $2,628 / -$393 / 13% / -$59). Live: post 200 without noindex, 10 figures; home, /posts/, /index.xml (first item) and sitemap list it; cover 200; Parts 1 to 3 return 200. Temp KV keys deleted.
