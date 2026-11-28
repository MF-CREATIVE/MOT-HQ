---
title: "Order Flow and the Footprint Chart, Explained"
type: "Posts"
Affiliate links: true
Categories: "Futures, Liquidity & Execution"
Format: "Explainer"
Handoff note: "PUBLISHED 8:09 AM ET 2026-11-14; file posts/http://footprint-chart-order-flow.md; rollback index.prev.json | X share DEFERRED 2026-11-15 ~8:20 AM ET (8:10am blog-share run): live checks passed, but the pending style is Style 2 (cycle 2026-11-15-A #4) and the article's only book, Harris, Trading and Exchanges, is on the 14-day book cooldown (posted 2026-11-02) and its spread-as-immediacy idea already posted (G9). Not shared on X; escalated to MOT. Pinterest pin not handled by this run.; index requested 8:28 AM ET 2026-11-20"
Last edited: "2026-11-20T08:34"
Level: "Core"
Live URL: "https://mindoverticks.com/posts/footprint-chart-order-flow/"
Meta description: "How a footprint chart sorts each bar's volume by the side that crossed the spread, what delta and imbalances measure, and where that label is only a guess."
Monetization decision: "Affiliate link included"
Monetization rationale: "Reader need: understand where footprint labels come from and the order mechanics underneath. (1) Amazon book, Larry Harris, Trading and Exchanges (Library Sources: Approved to link, listing eligible): covers who trades and how limit, market and stop orders meet; placed in a Go deeper aside after the limits section; website disclosure and Amazon Associates statement immediately before the link; rel sponsored nofollow noopener; tag mindovertic0e-20; destination dp/0195144708 confirmed 2026-11-14 by the editing reviewer (OUP 2002, ISBN-10 0195144708), not openable by the writer (robots). (2) Practical tool tip, TradingView footprint: switch to tick-based calculation to use exchange-reported aggressor side; plan and data limits stated; no-cost alternative given; not sponsored, no affiliate link. Alternatives considered: Hasbrouck, Empirical Market Microstructure (too technical for Core); Dalton, Mind Over Markets (different subject). Harris last used in the Liquidity post (not consecutive)."
Notes: "Founder queue #5 (2026-11-08). Bid/ask volume, delta, imbalances; activity vs aggressor-side pressure. Link the Liquidity guide."
Pillar: "Market Structure"
Primary category: "Liquidity & Execution"
Primary keyword: "footprint chart"
Priority: "Launch"
Publish date: "2026-11-14"
Quality score: "86"
"Revenue methods (1-3)": "2: Amazon Associates book link (Harris, Trading and Exchanges, dp/0195144708, tag mindovertic0e-20, Go deeper aside after the limits section); TradingView practical tool tip (not sponsored, no affiliate link, in the limits section)"
Search intent: "Learn"
Site category: "Market Structure"
Slug: "footprint-chart-order-flow"
Spot-check: true
Status: "Published"
Takeaway: "A footprint chart counts which side crossed the spread at each price; CME reports that label, while US stock trade records leave it estimated."
notion_id: "4120ab4c57238197b36fd86ba81f7247"
---

# Order Flow and the Footprint Chart, Explained

## Brief

- **Working title:** Order Flow and the Footprint Chart, Explained (45 characters). Slug footprint-chart-order-flow.
- **Pillar / Series + part / Level / Editorial role:** Market Structure (internal); no series; Core; role: Core subject (evaluating a method). Site category: Market Structure (definition on /categories/: "how orders meet and execute: order book, depth, spread, liquidity, fills, the tape"). Technical Analysis ("chart tools ... volume studies") was the runner-up; the post's center is the tape's aggressor label, so Market Structure.
- **Reader:** Core trader who has seen footprint or order flow charts and knows candles; prerequisites: bid/ask and order book basics (linked to glossary and the Liquidity guide, briefly restated).
- **Purpose and promised value:** what a footprint chart counts (aggressor-side volume per price), what delta and imbalances measure, and how reliable the buy/sell label is.
- **Why this reader wants it (topic gate):** (1) recognizable puzzle: delta and candle disagree; (2) delivers the activity vs aggressor-side distinction and the label-source distinction (exchange-reported vs inferred); (3) warrants a full article because the label's source, the mechanism (Cont et al.) and platform settings change interpretation. Founder queue #5; Founder note: "Bid/ask volume, delta, imbalances; activity vs aggressor-side pressure. Link the Liquidity guide."
- **Takeaway:** A footprint chart counts which side crossed the spread at each price, not buyers versus sellers, and that label is a record on CME futures but an estimate on most stock data.
- **Search intent + primary keyword:** Learn; footprint chart.
- **Angle:** top results describe footprint cells and "absorption" stories; we add where the aggressor label comes from (CME tag 5797 vs Lee-Ready inference and its measured accuracy), TradingView's default non-tick classification, and order book research showing trades alone miss cancellations and new orders.
- **Page type and central question:** Explainer. Central question: what does a footprint chart actually count, and how far can you trust it?
- **Macro-to-micro progression:** order book and aggressor (context) → where the label comes from (record vs estimate, with accuracy evidence) → one hypothetical footprint bar → delta and why it can disagree with the candle (mechanism, Cont et al.) → imbalances (diagonal, threshold as setting) → limits.
- **Techniques (ES 1.2):** one continuing hypothetical bar used for footprint, delta and imbalances; mechanism explained at 101.00; confusions clarified at point of use (buyers vs aggressors; activity vs aggressor pressure; record vs estimate). One body graphic (100-square unit block) because "1 in 5 mislabeled" is easier to see than read; the footprint itself is a pipe table because the object is a grid of numbers. No forced checklist or recap.
- **Founder exception for a different style:** none.
- **Limits and stopping point:** no claim that imbalances or delta predict; no peer-reviewed test of footprint patterns found; no hidden-order inference; ends when the label-source and limits are clear.
- **Market conditions read:** not angled (evergreen).
- **Internal links:** Liquidity guide, Market/limit/stop orders; glossary: order book, limit order, market order, bid-ask spread, futures contract, tick size, volume.
- **Monetization assessment:** 2 methods. (1) Amazon book: Larry Harris, Trading and Exchanges (Library Sources, Approved to link checked, No Amazon listing unchecked), in the resource aside after the limits section; fits the reader's need for order-type and microstructure grounding. (2) Practical tool tip: TradingView footprint setting check (switch to tick-based calculation to use exchange-reported aggressor side), with plan requirement, limits and a no-cost alternative; not sponsored, no affiliate link. Tip cadence: 1 tip. Alternatives considered: Hasbrouck, Empirical Market Microstructure (more technical), Dalton, Mind Over Markets (Market Profile, different subject).
- **Spot-check:** yes, the post includes a software tip (spot-check flag: posts recommending software).
- **Statistics note (C8):** the classification-accuracy figures (76.4%, 77.66%, 81.05%) are research findings about a method, cited to the primary paper's abstract; they are not market-behavior statistics and are not entered in Market Statistics. Reviewer to confirm this reading or escalate.

## Sources & claims

| # | Claim or key fact as written | Source: title, publisher, link, accessed | Passage that supports it | Verified |
| --- | --- | --- | --- | --- |
| 1 | CME MDP 3.0 trade summary carries an Aggressor Side field (tag 5797) indicating the aggressing side | CME Group, MDP 3.0 - Trade Summary, Client Systems Wiki, [https://cmegroupclientsite.atlassian.net/wiki/spaces/EPICSANDBOX/pages/457418925/MDP+3.0+-+Trade+Summary](https://cmegroupclientsite.atlassian.net/wiki/spaces/EPICSANDBOX/pages/457418925/MDP+3.0+-+Trade+Summary), accessed 2026-11-14 | Tag 5797 AggressorSide: "Indicates which side is the aggressor or if there is no aggressor"; values "1- bid aggressor", "2 - ask aggressor" | Yes. Opened 2026-11-14; tag description and values match. The CME page does not list the no-aggressor cases (see row 2). |
| 2 | Trades with no aggressor: market open, after pre-open or pause, implied orders generated by Globex | OnixS, AggressorSide tag reference, [https://ref.onixs.biz/net-cme-mdp3-market-data-handler-guide/f-onixs-cmemdhandler-tags-aggressorside.html](https://ref.onixs.biz/net-cme-mdp3-market-data-handler-guide/f-onixs-cmemdhandler-tags-aggressorside.html), accessed 2026-11-14 | "Indicates which side is aggressor of the trade"; no value means no aggressor: at market open, after pre-open or pause, when triggering order is a Globex-generated implied bid or offer | Yes for the claim as logged (OnixS: no aggressor at Market Open, after a Pre-Open or after a Pause, and when the triggering order is a CME Globex-generated implied bid/offer). OnixS is a vendor reference, not CME. The post adds "from spread markets", which is not in the source (row 18). |
| 3 | Lee and Ready (1991) method; problems: quotes recorded ahead of trades, trades inside spread hard to classify | Lee & Ready, Inferring Trade Direction from Intraday Data, J. Finance 46(2) 733-746, [https://ideas.repec.org/a/bla/jfinan/v46y1991i2p733-46.html](https://ideas.repec.org/a/bla/jfinan/v46y1991i2p733-46.html), accessed 2026-11-14 | Abstract: "quotes may be recorded ahead of trades that triggered them, and trades inside the spread are not readily classifiable" | Yes. Abstract on IDEAS matches; J. Finance 46(2), 1991, 733-746. |
| 4 | Summary of Lee-Ready: at bid = sell, at ask = buy, in between signed by tick test | Easley, López de Prado, O'Hara, Flow Toxicity and Liquidity in a High Frequency World (Feb 2012 working paper), [https://www.stern.nyu.edu/sites/default/files/assets/documents/con_035928.pdf](https://www.stern.nyu.edu/sites/default/files/assets/documents/con_035928.pdf), accessed 2026-11-14 | "Traders taking the market maker's bid (ask) were presumed to be sellers (buyers), and trades falling in between were signed using a tick-based algorithm." | Yes. Section 2.3; the sentence itself does not name Lee-Ready, but the next sentence ("The Lee-Ready [1991] algorithm also suggested...") ties it. Paper dated February 2012, forthcoming RFS: matches the Sources entry. |
| 5 | Bulk volume classification uses the standardized price change over a short interval to split volume | Same as 4 | "we aggregate trades over short intervals and then use the standardized price change between the beginning and end of the interval to determine the percentage of buy and sell volume" | Yes. Abstract: aggregate trades over short time or volume intervals, standardized price change between start and end of the interval. |
| 6 | Quote rule 76.4%, tick rule 77.66%, Lee-Ready 81.05% correct on Nasdaq data with true direction; poor inside the quotes; bias for large trades, high-volume periods, ECN trades | Ellis, Michaely, O'Hara, The Accuracy of Trade Classification Rules: Evidence from Nasdaq, JFQA 35(4) 529-551, [https://econpapers.repec.org/RePEc](https://econpapers.repec.org/RePEc):cup:jfinqa:v:35:y:2000:i:04:p:529-551_00, accessed 2026-11-14 | Abstract: "correctly classify 76.4%, 77.66%, and 81.05% of the trades, respectively"; "very limited success in classifying trades executed inside the quotes"; proprietary Nasdaq dataset with true direction | Partly. All three percentages, the Nasdaq proprietary dataset and the inside-quotes finding match the abstract. Post wording "which biased results for large trades..." is looser than the source, which says it introduces a bias in the accuracy of classifying large trades, high-volume-period trades and ECN trades. Round 2 (staged_r1): now Yes; "biased their accuracy for large trades, trades in busy periods and electronic-network trades" matches the abstract. |
| 7 | 100 − 81.05 = 18.95, about 19 of 100, about 1 in 5 | Our arithmetic (code) | `calc.py` LR_wrong 18.95 | Yes. Recomputed: 100 - 81.05 = 18.95; 100/18.95 = 5.28, so about 1 in 5; 19 of 100 rounds correctly. |
| 8 | Lee-Ready about the same as tick test; both worse than expected; can bias signed volume | Finucane, A Direct Test of Methods for Inferring Trade Direction from Intra-Day Data, JFQA 35(4) 553-576, [https://ideas.repec.org/a/cup/jfinqa/v35y2000i04p553-576_00.html](https://ideas.repec.org/a/cup/jfinqa/v35y2000i04p553-576_00.html), accessed 2026-11-14 | "Lee and Ready's (1991) algorithm performs about the same as the tick test, but the performance of both methods is worse than expected"; "significantly biased estimates of effective spreads and signed volume" | Yes. IDEAS abstract matches (JFQA 35(4), 553-576). Abstract also says the tick test gives better estimates than Lee-Ready; omission is not misleading. |
| 9 | Tick rules and BVC both classify aggressor side well; BVC more closely linked to proxies for information-based trading | Easley, López de Prado, O'Hara, Discerning information from trade data, JFE 120(2) 269-285, [https://econpapers.repec.org/RePEc](https://econpapers.repec.org/RePEc):eee:jfinec:v:120:y:2016:i:2:p:269-285, accessed 2026-11-14 | Abstract (paraphrase from page): tick rule approaches and BVC both classify the aggressor side well; BVC more closely linked to proxies of information-based trading | Partly. Abstract says tick rule approaches and BVC are "relatively good" at identifying the aggressor side; post says "classify the aggressor side well". Soften to "relatively well". BVC link to information proxies matches. Round 2: now Yes; "relatively good at identifying the aggressor side" matches. |
| 10 | 50 US stocks, NYSE TAQ, one month April 2010; short-interval price changes mainly driven by order flow imbalance at best bid/ask; linear; slope inversely proportional to depth; volume relation noisier and less robust | Cont, Kukanov, Stoikov, The Price Impact of Order Book Events, J. Financial Econometrics 12(1) 47-88, [https://arxiv.org/abs/1011.6402](https://arxiv.org/abs/1011.6402) (and ar5iv HTML), accessed 2026-11-14 | Abstract: "order flow imbalance, defined as the imbalance between supply and demand at the best bid and ask prices"; "with a slope inversely proportional to the market depth"; volume relation "noisy and less robust"; Section 3.1: "one calendar month (April, 2010) of trades and quotes (TAQ) data for 50 stocks" | Yes. arXiv abstract and ar5iv Section 3.1 match (50 stocks, April 2010, TAQ; OFI encompasses trades, limit orders and cancelations; linear, slope inversely proportional to depth; volume relation noisy and less robust). "Its point carries" to futures is our extension, worded as such. |
| 11 | TradingView footprint: default seller volume left, buyer right; default classification by intrabar close vs open; tick-based mode (off by default) uses exchange aggressor side, then bid/ask distance, then tick direction; aggressor side available on CME among others; buy imbalance = buy volume at a level vs sell volume one level lower by a set percentage; default 300%; stacked = consecutive levels; repainting by design; tick-based up to 3 million ticks and timeframes up to 1D; needs tick-data plan | TradingView, Volume footprint charts: a complete guide, [https://www.tradingview.com/support/solutions/43000726164](https://www.tradingview.com/support/solutions/43000726164), accessed 2026-11-14 | Passages as summarized from the help page (e.g. "Aggressor side: The side of the trade (buy or sell) as reported by the exchange or the data provider."; "By default, this value is 300%"; "repainting by design") | Partly. Verified: sell left / buy right by default; default classification by intrabar close vs open; tick-based off by default; order exchange aggressor side, then bid/ask, then tick direction; CME listed (with BINANCE, COINBASE, BITSTAMP, HYPERLIQUID, CBOT, NYMEX, COMEX, EUREX); imbalance buy vs sell one level lower; 300% = larger side at least 3x smaller; stacked = consecutive levels same side; up to 3 million ticks; up to 1D; plans with tick data; gear above chart. Not matched: the post's repaint gloss (row 16) and the missing-side handling (row 17). Round 2: now Yes; rows 16 and 17 resolved; "The threshold is a user setting" matches the Imbalance input passage. |
| 12 | Volume footprint available on Premium and higher-tier plans; chosen from chart type menu | TradingView blog, New chart type: Volume footprint, May 14, 2024, [https://www.tradingview.com/blog/en/new-chart-type-volume-footprint-44399](https://www.tradingview.com/blog/en/new-chart-type-volume-footprint-44399), accessed 2026-11-14 | "Premium and higher-tier plans"; choose "Volume footprint" from the chart type dropdown | Yes. Blog dated May 14, 2024; "Premium and higher-tier plans"; chart type dropdown. Plan eligibility is 2024 information; the post's "check the current plan page" caveat is needed. Round 2: post now cites it as the "2024 launch post" that "limited it to Premium and higher": Yes. Current plan claim moved to row 28. |
| 13 | Hypothetical bar: rows, totals 590 buy / 460 sell / 1,050 total, delta +130, row deltas; diagonal ratios 516.7% (310/60) and 425% (170/40), others 155.6%, 141.2% and below | Our arithmetic (code, `calc.py`) | Computed; hypothetical, labeled in post | Yes. Recomputed in python: row deltas +290, +80, -5, -80, -155; buy 590, sell 460, total 1,050, delta +130; close - open = -0.25. Buy diagonals 310/60 = 5.17, 140/90 = 1.56, 85/120 = 0.71, 40/170 = 0.24; sell diagonals 170/40 = 4.25, 120/85 = 1.41, 90/140 = 0.64, 60/310 = 0.19. Only 310/60 and 170/40 clear 3x; next highest 1.56, so "no other diagonal pair comes close" holds; no stacked imbalance. |
| 14 | Harris, Trading and Exchanges, Oxford University Press 2002, covers traders and limit, market and stop orders | RePEc book record, [https://econpapers.repec.org/RePEc](https://econpapers.repec.org/RePEc):oxp:obooks:9780195144703, accessed 2026-11-14; Library Sources row approved | "This book is about trading, the people who trade securities and contracts"; lists "limit orders, market orders, and stop orders" | Yes. RePEc description lists limit, market and stop orders, auction methods and precedence rules; OUP 2002, ISBN 9780195144703. ISBN-10 recomputed as 0195144708 (matches Amazon dp). Amazon page itself not opened (robots_disallowed). |
| 15 | "At any moment the best bid sits one tick below the best ask" (diagonal reasoning, labeled ours) | None | None | No. Unsourced and not always true: the spread can be wider than one tick. Make it conditional ("When the spread is one tick wide..."). Added by fact-check. Round 2: fixed as worded; now conditional and labeled as our reasoning: Yes. |
| 16 | "imbalances seen in real time can differ from what the finished bar shows. Judge any pattern on completed bars" | TradingView footprint guide (row 11) | Real time may use one intrabar source (e.g. 1S); the same bar may later be recalculated on a less granular interval as more history loads; results can differ slightly between real-time execution and historical review | Partly. Repainting verified, but the source's difference is real-time vs historical recalculation, not live vs finished bar; "completed bars" advice does not follow. Added by fact-check. Round 2: rewritten to "in real time it may use finer intrabar data, and the same bar can later be recalculated on coarser data, so imbalances seen live can differ slightly from what the chart shows on review": Yes. |
| 17 | "Each platform decides whether to drop them, split them or label them some other way" | None for other platforms; TradingView guide (row 11) | TradingView: if the side is missing for a trade, the chart determines it with the next method (bid/ask, then tick) | No. Drop/split options unsourced; TradingView's documented behavior is fallback. Added by fact-check. Round 2: rewritten to TradingView's documented fallback (bid/ask position, then tick direction) with "other platforms may handle them differently": Yes. |
| 18 | "implied orders that Globex generates from spread markets" | OnixS (row 2) | "CME Globex-generated implied bid/offer" | Partly. "From spread markets" not in source (implied prices can be generated from outright and spread legs). Cut the phrase. Added by fact-check. Round 2: now "an implied bid or offer that Globex itself generates" (line 39) and "trades triggered by Globex-generated implied orders" (limits): Yes. |
| 19 | "Lee and Ready (1991) set out the method much of that research has used" | Easley et al. 2012 (row 4) | "Microstructure research has relied on tick-based algorithms to sign trades"; Lee-Ready used as a benchmark | No. No opened source states how widely Lee-Ready was used. Reword to what is sourced. Added by fact-check. Round 2: now "set out a method that later studies tested directly"; supported by Ellis et al. 2000 and Finucane 2000 ("directly tests"): Yes. |
| 20 | Tick test "asks whether the price moved up or down from earlier trades" | TradingView guide (row 11) | Tick direction compares each tick's price with the previous tick: higher = buy, lower = sell | Partly. No opened research source defines the tick test; TradingView's tick-direction definition supports the plain reading. Added by fact-check. |
| 21 | "the idea that heavy volume always confirms a move is a rule of thumb, not an established fact" | None | None | Partly. Labeled as heuristic, but C7 requires what is known about its failure rate or a cut; nothing sourced. Cut the clause. Added by fact-check. Round 2: clause cut: resolved. |
| 22 | Figure: 81 blue and 19 red squares of 100 | Our arithmetic and SVG geometry | 24px pattern cells, 20px squares from (42,8): blue 236x188 = 10x8 = 80, plus 1 at (42,200); red 9 at y=200 plus 10 at y=224 = 19; no partial squares | Yes. Added by fact-check. |
| 23 | Public trade and quote data don't identify the initiating side | Easley et al. 2012 (row 4) | Footnote 8: "Publically available data generally do not distinguish buys and sells" | Yes. Added by fact-check. |
| 24 | "A footprint on a futures contract can be built from labels the exchange reported" | TradingView guide (row 11); CME (row 1) | Aggressor side available on CME, CBOT, NYMEX, COMEX, EUREX (plus crypto venues) | Partly. Supported for CME Group and Eurex futures, not futures generally. Added by fact-check. Round 2: now "a footprint on a CME futures contract"; stock sentence now "trade and quote records like the ones researchers use for US stocks has to estimate the label" (Easley 2012 fn 8, Lee-Ready): Yes. |
| 25 | No peer-reviewed test of footprint imbalance patterns as a trading signal found | Search (writer and fact-check, 2026-11-14) | Fact-check search returned only vendor and blog material | Partly. Absence claim; consistent with this run's search, framed correctly as "we found". Added by fact-check. |
| 26 | Cover: footprint ladder bars | twin.png render | Bars measure 0.8 px per contract against the table (sell 16-136, buy 248-12); candle opens row 3, closes row 4 | Partly. Proportions match the table; the image carries hypothetical data without the word Hypothetical on it (F1). Added by fact-check. Round 2: not changed; conflicts with Founder 2026-11-09 cover order (no Hypothetical label on covers); logged Escalated for MOT. Not an accuracy issue: post and alt text say hypothetical. |
| 27 | Sources entry: OnixS "CME MDP Premium Market Data Handler reference" | OnixS guide index | Guide titled "Onix Solutions .NET CME Market Data Handler" | Partly. Product label differs; use ".NET CME Market Data Handler reference". Added by fact-check. Round 2: fixed: Yes. |
| 28 | TradingView's plan page "listed it on its paid plans when we checked on November 14, 2026" | TradingView, TradingView Subscriptions: Pricing and Features, [https://www.tradingview.com/pricing/](https://www.tradingview.com/pricing/), accessed 2026-11-14 | Plan cards Essential, Plus, Premium and Ultimate each list "Volume footprint" under Orderflow; Basic is free; Enterprise lists no features | Yes. Opened by fact-check 2026-11-14; title matches the Sources entry. The page also lists "Historical data by the tick" only on Ultimate, so the tip's "needs a plan with tick data" caveat for tick-based mode still matters. Added by fact-check, round 2. |
| 29 | Round 2 wording changes: "It only shows that the buying stopped at 101.00: no trade printed at 101.25"; "The threshold is a user setting"; no-cost alternative in the tip | Hypothetical table; TradingView guide (row 11) | Table high is 101.00 (no 101.25 row); Imbalance is a user input | Yes. Consistent with the table and source; the no-cost alternative makes no factual claim. Added by fact-check, round 2. |

Notes: the "diagonal compares two sides of the same quote" reasoning is labeled in the post as ours. Amazon destination (dp/0195144708, ISBN-10 of ISBN-13 9780195144703) could not be opened this run (robots_disallowed); same link is live in the Liquidity post. CME wiki short link x/cArJAg returned an empty page; the full EPICSANDBOX page was used. No peer-reviewed test of footprint imbalance signals was found in this run's searches.

## Review

**Lint v6 (final, staged file sha256 4a1927a3…fa151):** `{"file":"staged/footprint-chart-order-flow.md","pass":true,"fail":[],"warn":["T8: 5 paragraph(s) over 4 sentences: \"A trade happens when an incoming order is willing to meet a ...\""],"stats":{"cover":"1200x630","words":2827,"read_minutes_est":12,"h2":7,"em_dashes":0,"links":40,"internal_links":9,"green_uses":2}}`. Round 1 lint: PASS, 1 WARN (T8 x6). WARN judged by the editing reviewer: each flagged paragraph is one idea, except "Reported by the exchange", which was split.

**score() at final QA: 86** (curiosity 17/20, audience relevance 17/20, originality 18/20, reader value 13/15, shareability 11/15, accuracy and evidence 10/10). Founder queue #5, so the score was not used for ranking.

**Fact-check** (independent agent; it did not see the writer's reasoning):

- **Round 1: REVISE, Accuracy 4.** It flagged 12 findings: an unsourced one-tick-spread premise; repaint wording; no-aggressor handling ("drop or split" was unsourced); "from spread markets"; "much of that research has used"; a C7 clause; the missing Hypothetical cover label; "classify well" vs the source's "relatively good"; "biased results"; CME specificity; the CME no-aggressor case list; and the OnixS label.
- It recomputed every number in Python and all of them matched: row deltas; 590 / 460 / 1,050; delta +130; diagonals 5.167 and 4.25, with the next highest 1.556; 18.95; and the 81/19 square geometry.
- **Round 2: PASS, Accuracy 5.** It opened the pricing page, verified every changed sentence, and filled the Verified column in Sources & claims (rows 1 to 29).

**Editing and compliance** (independent agent):

- **Round 1: REVISE** (Usefulness 4, Clarity 4, Originality 5, Voice 4, Visuals 4). Its fixes:
    - F1: move the volume glossary link to first mention.
    - F2 and F4: two sentences were stronger than their sources.
    - F3: split a paragraph.
    - F5: the 101.00 inference.
    - F6: cut the C7 myth clause.
    - F6 to F8: reduce the "X, not Y" density and the unsourced dig in the hook.
    - F9: add a no-cost alternative to the tool tip.
    - F10: link the plan page.
    - R1 to R3: row takeaway, revenue-decision file, meta description.
- **Round 2: REVISE → PASS** on two word-for-word removals: the plan-page claim (the evidence conflicted, so it now states only the 2024 launch post plus a link to the current page) and "slightly" in the repaint sentence. Both were applied exactly. The reviewer stated no further round was needed.
- **Final scores:** Usefulness 5, Clarity 5, Originality 5, Voice 5, Visuals 4.
- **Tier 2:** instrument-specific feed (CME), claims about named firms (CME, TradingView), a software tip and an Amazon affiliate link; no Tier 3 trigger.
- **Test 10: PASS.** Rule scan clean after fixes.
- **C8:** both reviewers agree the 76.4 / 77.66 / 81.05% figures are method-accuracy findings, not market-behavior statistics. MOT to confirm.
- **Ship rule met:** Accuracy 5, every other dimension at least 4, lint PASS, test 10 PASS. Disposition: clean PASS, Tier 2. Revision rounds: 2.

**MOT Editorial Standard section 13 (editing reviewer):**

| Group | Answer | Evidence |
| --- | --- | --- |
| Comprehension | Yes | Passive, aggressor, tick test, delta, imbalance and stacked imbalance are bolded and defined at first use. Order basics take two paragraphs, with glossary links. One hypothetical bar demonstrates the footprint, delta and imbalances. |
| Continuity | Yes | Order book → label source → one bar → delta and mechanism → imbalances → limits, as briefed. The hook's second paragraph states what the chart counts. "The difference matters later" sets up the Cont section. No Founder style exception. |
| Engagement | Yes | The real candle-vs-delta puzzle is resolved. Record vs estimate and the 1-in-5 mislabel rate carry the interest. The "X, not Y" density was reduced in round 1. |
| Technical quality | Yes (after round 2) | All overstatements fixed. Math recomputed by the fact-checker. Limits cover repaint, platform method, no-aggressor trades and "no peer-reviewed test found". Citations are primary papers, the CME wiki and TradingView docs. |
| Presentation | Yes | No overflow at 390 or 1280px. The table scrolls in its box. The figure is legible at 375px and placed after the accuracy paragraph. |
| Overall | Yes | The promised understanding is delivered: one example, one graphic, no forced recap. The tip has a no-cost alternative. |

**Escalated:**

- (1) Content F1 says hypothetical data carries the word Hypothetical on the image. The Founder order of 2026-11-09 (runbook, cover template, Cover Design Examples) says no Hypothetical label on covers. The cover follows the Founder order; the post and the alt text say hypothetical. MOT to reconcile the F1 wording. Neither reviewer treated it as a blocker.
- (2) C8 scope for research findings about methods (see above).

No human review took place; both reviewers are AI agents.

## Release

- **Staged file:** `staged/footprint-chart-order-flow.md` in KV mot-content (sha256 4a1927a3a5dea420f8ed205e177a83e45f200b559e8c35e16ee1d8a810dfa151, format markdown). Published and modified are set to 2026-11-14T08:00:00-05:00.
- **Day record:** `staged/2026-11-14.json`.
- **Preview:** [https://mindoverticks.com/posts/footprint-chart-order-flow/?preview=9f521fa241b277d8bb359d8c](https://mindoverticks.com/posts/footprint-chart-order-flow/?preview=9f521fa241b277d8bb359d8c)
- **Cover:** `assets/img/covers/footprint-chart-order-flow-2026-v1.webp` (new file, 17,536 bytes, image/webp, 1200×630, sha256 12daf99b335ad4bcc87445053a634fd84b0517acab693f8a2bd9414c159bded7). Header value: `/img/covers/footprint-chart-order-flow-2026-v1.webp?v=12daf99b`.
    - Built from templates/cover.html with kicker MARKET STRUCTURE and title block "Footprint / Who crossed the spread, price by price."
    - Artwork: the post's hypothetical bar drawn to scale as a price ladder (red sell bars, blue buy bars, red down candle).
    - The one cover-green pop is a check above the ladder. It stands for the exchange-reported aggressor label, the reliable record in the lesson.
    - Rendered in Cloudflare Browser Rendering with Inter embedded from KV. Render metrics: logo naturalWidth 96, left 64, bottom 574, Inter true, green = [circle.ok], text right edge 394.
    - Visual check was a twin render: a local Playwright render of the same HTML with @fontsource-variable/inter and a placeholder logo square, viewed at full size.
- **In-post figure:** inline SVG (100 unit squares, 81 blue and 19 red), drawn by code from claim-log values with geometry asserts. Checked at 375px. No separate asset file. No Canva used.
- **Preview checks** (Browser Rendering, final file):
    - 390px: title renders; scrollWidth 390 = clientWidth (no horizontal overflow); table 560px scrolls inside its 356px box (overflow auto); all 8 contents anchors resolve; cover and images load.
    - 1280px (round 1): no overflow; anchors resolve; images load.
    - Internal links all returned 200: 7 glossary terms, 2 posts, /disclaimer/, /affiliate-disclosure/, /posts/, /glossary/.
    - External sources were all opened in this run by the writer and the fact-checker. The Amazon destination was opened by the editing reviewer.
- **Producer:** BLOG-BOT daily develop run (Claude). **Reviewers:** two independent AI agents (fact-check; editing and compliance).
- **Residual risk:**
    - TradingView plan availability can change; the post links the current plan page.
    - The Amazon page could not be opened by the writer (robots); one reviewer confirmed it.
    - Escalated items in Review.
- **Not done:**
    - No Market Statistics row (C8 reading escalated).
    - The Glossary terms relation was not set.
    - No older posts were updated with links to this one.
    - Nothing published. The 8:00 AM deploy task publishes.

### Deploy run 2026-11-14 (MOT 8:00am blog post: deploy)

- **Stop checks and gates:** Work Order 40f0ab4c In progress; staged/2026-11-14.json present; row Ready, no Founder hold; Review shows clean PASS from both reviewers, Tier 2; post lint v6 on staged file PASS (1 WARN T8, as reviewed); staged file sha256 4a1927a3…fa151 matches the reviewed file; slug not in index.json (20 entries before).
- **Publish (8:09 AM ET):** removed preview_token; published and modified kept at 2026-11-14T08:00:00-05:00. No existing posts/ file, so no history copy. index.json copied to index.prev.json (read back identical). PUT posts/`footprint-chart-order-flow.md` (read back identical, body unchanged). index.json: appended this header, updated 2026-11-14T13:09:52.958Z, 21 entries (read back identical). No other entry touched. Purged /, /posts/, /index.xml, /sitemap.xml and the post URL (success). No Worker, route, DNS or setting changed.
- **Verify live (8:12 to 8:20 AM ET, Browser Rendering and WebFetch):**
    - Post 200, no redirect; title, canonical and og:image correct; cover 200 (1200×630, alt present); Filed under Market Structure, matching the header pillar.
    - /posts/ (first card), /index.xml and /sitemap.xml (lastmod 2026-11-14T08:00:00-05:00) list it. Sitemap has 21 post URLs; KV has 21 posts/ files; none missing.
    - Older posts 200: pdt-rule-intraday-margin, market-limit-stop-orders, fibonacci-retracements, one-percent-rule.
    - Every internal link 200 (glossary, posts, categories, tags, policy pages). External sources resolved by WebFetch (CME wiki, OnixS, IDEAS x2, EconPapers x3, NYU Stern PDF, arXiv, TradingView x3). Amazon and [x.com](http://x.com) refused automated fetches (robots); not verified this run. The site footer's /cdn-cgi/l/email-protection link (Cloudflare email obfuscation of the contact mailto) returns 404 to a plain fetch; site-wide, not this post.
    - 375px: scrollWidth 375 = clientWidth, no overflowing element.
    - Post lint v6 on posts/`footprint-chart-order-flow.md`: PASS (no preview_token; 1 WARN T8; internal links 11).
    - **Not passing, pre-existing (not caused by this publish, no rollback):** the home page "Recent posts" does not list this post (it also omits the 11-11 and 11-12 posts, as the 11-12 run recorded); /categories/market-structure/ does not list it; /posts/ cards show no category kicker for any post. Escalated.
- **SEO audit (live):**
    1. Title 45 characters, unique; meta description 155 characters, unique: PASS.
    2. 200, no redirect, canonical equals live URL, no noindex, no X-Robots-Tag: PASS.
    3. og:title, og:description, og:image (cover, 200), twitter:card summary_large_image: PASS.
    4. JSON-LD Article (headline matches; image; datePublished and dateModified match the header; author and publisher match pdt-rule-intraday-margin) and BreadcrumbList; both parse: PASS.
    5. One H1; H2 and H3 in order; table of contents present (7 H2s): PASS.
    6. Internal links to 3 or more distinct live posts: FAIL at first (2: market-limit-stop-orders, liquidity-spread-depth-volume). **Fixed:** added a "Related reading" list before Sources with Partial Fills: Why Your Order Can Execute in Pieces and Globex: The 24 Hour Markets (titles from index.json); history copy history/posts/`footprint-chart-order-flow.md`@2026-11-14T13:16:29.125Z; read back; purged; re-checked live: 4 distinct posts, all 200. Editorial Policy link present. Now PASS. Wording-only, so modified unchanged.
    7. Cover has width, height and alt, WebP; no images after the cover (in-post figure is inline SVG): PASS.
    8. In /sitemap.xml with lastmod and in /index.xml: PASS.
    9. Slug short, lowercase, hyphenated: PASS.
    - Open items: none.
- **Staged keys:** staged/`footprint-chart-order-flow.md` and staged/2026-11-14.json deleted after recording (see Activity Log).
