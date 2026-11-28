---
title: "Liquidity: What a Tight Spread Doesn't Tell You"
type: "Posts"
Affiliate links: true
Categories: "Liquidity & Execution, Market Stress Episodes"
Format: "Deep dive"
Handoff note: "Full-guide rewrite deployed 2026-11-06 06:25 ET as Worker v141 (34793e27), Founder approved; rollback v140 6f87e3cd-bc17-4641-bc9e-a9c3a7f2482b. Live URL verified after deploy. X share not yet done. No human review; no independent fact-check recorded for the rewrite.; indexed 3:44 PM ET 2026-11-10"
Last edited: "2026-11-12T07:23"
Level: "Core"
Live URL: "https://mindoverticks.com/posts/liquidity-spread-depth-volume/"
Meta description: "What liquidity means: spread, depth, price impact and resiliency, how to read an order book, and what happened when depth vanished in 2010, 2014 and 2020."
Monetization decision: "Affiliate link included"
Monetization rationale: "Published with one relevant Amazon affiliate book link (Harris, Trading and Exchanges) in Further reading, disclosure adjacent. Ledger confirmed on live post 2026-11-04."
Notes: "Author: ChatGPT. Original article for November4,2026 liquidity request. Reused existing blank Bid/Ask/Spread Idea; original title retained in internal handoff; Series/Part preserved. 400-share example and $28 difference recomputed; original mobile-first SVG attached; all8 cited sources and internal links opened. Published 2026-11-04 at https://mindoverticks.com/posts/liquidity-spread-depth-volume/. Monetization: Affiliate link included (1 Harris link). X share: Draft/Blocked, no status URL. Revised 2026-11-06 (author MOT/Claude, Founder-directed): expanded into a 28-minute full guide in the Globex format; 27 sources opened Nov 5; same slug, cover and publish date; Level Basics to Core; deployed as Worker v141."
Part: "1"
Pillar: "Market Structure"
Primary category: "Liquidity & Execution"
Primary keyword: "market liquidity spread depth volume"
Priority: "Next"
Publish date: "2026-11-04"
"Revenue methods (1-3)": "1 method: Amazon affiliate link - Larry Harris, Trading and Exchanges, https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20 (rel sponsored nofollow noopener); disclosure + Amazon Associates statement adjacent; 0 links on 0a-20. Ledger confirmed 2026-11-04."
Series:
  - "[[Execution Craft]]"
Site category: "Market Structure"
Slug: "liquidity-spread-depth-volume"
Spot-check: false
Status: "Published"
Takeaway: "The spread prices the first shares. Depth prices the rest, and the quote never shows it."
notion_id: "4070ab4c572381b5855edfc0637c628d"
---

# Liquidity: What a Tight Spread Doesn't Tell You

Imagine a stock quoted at $39.98 bid and $40.00 ask. The two-cent gap looks reassuring.

Then someone cancels most of the shares offered at $40.00. The quote still reads $39.98–$40.00, but buying 400 shares now costs more.

In the hypothetical example below, the difference is $28. Neither the quoted spread nor the volume already traded has changed. The available orders have.

## Liquidity depends on the trade you need to make

**Market liquidity** describes how readily an asset can be traded, in size, without paying much to do it or moving the price substantially. The European Central Bank emphasizes that no single indicator captures all of its dimensions. A narrow spread can conceal very little quantity at the best quotes. ([ECB, section 2](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/special/html/ecb.fsrart202305_01~830184261b.en.html))

That makes “Is this stock liquid?” an incomplete question. The more useful version includes a quantity, a side and a deadline: how readily could a particular purchase or sale be executed now?

A small order and a large order can face very different conditions in the same stock.

Three observations help:

| Observation | What it helps you understand |
| --- | --- |
| Spread | The gap between the best displayed buying and selling prices |
| Depth | The quantities available at particular prices |
| Persistence and replenishment | Whether available orders remain or are replaced as conditions change |

The **bid** is an offer to buy; the **ask**, also called the offer, is an offer to sell. A buyer seeking an immediate execution generally interacts with offers; an immediate seller interacts with bids. The **quoted spread** is best ask minus best bid. ([Nasdaq spread definition](https://www.nasdaq.com/glossary/b/bid-asked-spread); [SEC order types](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders))

A two-cent spread tells you the distance between two prices. It does not tell you how many shares you can trade at either one.

## Change the depth while leaving the quote alone

Everything in this example is hypothetical. It concerns an ordinary stock, with quantities measured in individual shares and prices in U.S. dollars per share.

Assume a simplified order book: a list of available buying and selling orders. The best bid stays at $39.98. These are the sell offers:

| Ask price | Snapshot A: shares offered | Snapshot B: shares offered |
| --- | --- | --- |
| $40.00 | 500 | 100 |
| $40.04 | 100 | 100 |
| $40.12 | 250 | 250 |

Snapshot B follows the cancellation of **400 shares offered at $40.00**. No other order changes, and no trade occurs between the snapshots.

The best ask remains $40.00 because 100 shares are still offered there. The spread remains:

**$40.00 − $39.98 = $0.02.**

Suppose the stock had already traded 10,000 shares that day. That figure also remains unchanged: removing an unexecuted offer is not a completed trade.

The SEC's explanation of order-book data identifies additions, cancellations, modifications and executions as separate events needed to track posted liquidity. A price display is only part of that record. ([SEC order-book reporting](https://www.sec.gov/data-research/statistics-data-visualizations/order-book-reporting-methods-their-impact-some-market-activity-measures))

![Original illustration: hypothetical ask-side depth before and after the cancellation. Both snapshots have a two-cent spread and 10,000 shares of prior volume. Under the fixed-book assumptions below, the same 400-share purchase costs $16,000 in A and $16,028 in B. The underlying quantities remain available in the table above.](liquidity-depth-mobile-first.svg)

Original illustration: hypothetical ask-side depth before and after the cancellation. Both snapshots have a two-cent spread and 10,000 shares of prior volume. Under the fixed-book assumptions below, the same 400-share purchase costs $16,000 in A and $16,028 in B. The underlying quantities remain available in the table above.

## Run the same purchase through both snapshots

Compare two alternative 400-share purchases, one in each snapshot. These are **counterfactual alternatives**, not two consecutive orders that consume the same shares.

For each purchase, assume all listed offers are accessible, execution takes the lowest available offers first, and nothing changes while it executes. There are no hidden orders, competing orders, fees or price improvement. Those assumptions let the example isolate displayed depth.

**Snapshot A:** all 400 shares fit inside the 500-share offer at $40.00.

**400 × $40.00 = $16,000.**

**Snapshot B:** only 100 shares remain at $40.00, so the same purchase reaches the next two offer prices.

| Shares purchased | Price per share | Execution value |
| --- | --- | --- |
| 100 | $40.00 | $4,000 |
| 100 | $40.04 | $4,004 |
| 200 | $40.12 | $8,024 |
| **400 total** | — | **$16,028** |

The average is **$16,028 ÷ 400 = $40.07 per share**.

That is **$28 more** than Snapshot A: $16,028 − $16,000. Both purchases fill completely. The difference comes from the quantities available at each price, even though the initial quoted spread is identical.

Order size matters too. A 50-share purchase fits at $40.00 in either snapshot. The cancellation changes the displayed execution cost of the 400-share order, but not the 50-share order under these assumptions.

For the mechanics of several executions becoming one order result, see [Partial Fills: Why Your Order Can Execute in Pieces](https://mindoverticks.com/posts/partial-fills-explained/). Here, the lesson is how changing liquidity alters execution cost.

### Keep the benchmark clear

The quote's midpoint is **($39.98 + $40.00) ÷ 2 = $39.99**.

Compared with buying 400 shares at that midpoint, Snapshot A costs $4 more and Snapshot B costs $32 more:

- A: $16,000 − (400 × $39.99) = **$4**.
- B: $16,028 − (400 × $39.99) = **$32**.

These are comparisons with a reference price, not separate fees charged to the account. The $28 difference between snapshots is already inside those totals. Adding a spread charge again would double-count part of the price difference.

## Volume records what traded; depth shows what is offered

Nasdaq defines stock volume in terms of shares changing hands. A volume bar summarizes completed trading over its chosen period. It does not inventory orders that remain available. ([Nasdaq volume definition](https://www.nasdaq.com/glossary/v/volume))

In our example, the cancellation leaves three observations:

| Measure, before the hypothetical purchase | A | B |
| --- | --- | --- |
| Shares already traded that day | 10,000 | 10,000 |
| Quoted spread | $0.02 | $0.02 |
| Shares offered at the best ask | 500 | 100 |

Past activity and present availability answer different questions. A busy session can leave a large volume total after orders have been withdrawn. Conversely, an addition to the book can increase displayed depth without increasing traded volume.

Volume remains useful context. It just cannot establish how much is available for your next order, or how long those offers will last.

## Available orders can change before the next trade

A displayed order may be executed, canceled or modified. New orders may replenish a price level. The practical issue is the changing set of counterparties available when an order arrives.

Why might the terms change? Providing an immediate counterparty involves taking price risk and using capital. CME's explanation of liquidity and immediacy describes how those considerations influence a market maker's bid and offer. It is one reason an old quote should not be treated as a standing promise. ([CME](https://www.cmegroup.com/education/courses/trading-and-analysis/liquidity-and-immediacy))

The SEC also warns that execution takes time and quotes apply to specific quantities. A price seen before submission may differ from the price available when the order reaches a market. ([SEC execution guide](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order))

The ability of liquidity to remain available or recover after disruption matters alongside its appearance at one instant. Our two snapshots cannot measure that resilience; they show only one withdrawal.

Nor does a disappearing offer establish manipulation. The displayed change alone does not reveal why an order was removed.

## Read the conditions, not just the activity

A useful execution review records the spread, the available size near the quote, the order's own size and the eventual fill prices. Keep the observation time and data source with those entries.

That makes a later question answerable: was the purchase expensive relative to the observed quote because it was large for that book, because conditions changed, or for a reason the available record cannot establish?

A limit order can impose a price boundary; it cannot require someone else to supply the quantity you want. A market order prioritizes immediate execution without fixing the execution price. Neither order type creates liquidity. ([SEC order types](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders))

Account funding is a separate issue. [Our T+1 settlement lesson](https://mindoverticks.com/posts/t1-settlement-available-cash/) explains when sale proceeds settle; this lesson concerns the counterparties and prices available for execution.

## Where this picture becomes incomplete

A visible book is not necessarily the entire market. Fidelity's execution guidance explains that non-displayed orders can exist, including inside the spread, and that other orders can use available shares before yours arrives. Actual execution can therefore be better or worse than this frozen-book calculation. ([Fidelity, Order execution](https://www.fidelity.com/trading/faqs-placing-orders))

Data coverage matters as well. One venue's depth and a consolidated quote are different views. A comparison should specify which venues and order types its feed includes.

This example does not model auctions, trading halts, venue allocation rules or an order large enough to change other participants' behavior. Its $28 difference is hypothetical; it is not an estimate for any actual stock, broker or future trade.

A candlestick wick also cannot reveal an exact inventory of hidden orders or stops. Price history and the current order book provide different evidence.

## The quantity behind the price

- Read the quoted spread together with available size.
- Compare that size with the order being evaluated.
- Treat volume as completed activity, rather than a reserve of shares.
- Expect the book to change, and retain the limits of what the display can show.

A market can look busy while offering little at the price you need. The useful habit is to read the quantity behind the quote.

## Further reading

Disclosure: Some links are affiliate links. If you buy through them, MindOverTicks may earn a commission at no additional cost to you. As an Amazon Associate, MindOverTicks earns from qualifying purchases.

For a deeper treatment of liquidity, dealers and trading costs, Larry Harris’s [Trading and Exchanges](https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20) develops the mechanics behind spreads and order-book depth. Published in the early 2000s, it is a foundational reference, not a guide to today’s venue rules.

## Sources and further learning

All sources below were opened and checked on November 4, 2026.

1. [European Central Bank — Gauging the interplay between market liquidity and funding liquidity, section 2](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/special/html/ecb.fsrart202305_01~830184261b.en.html). Dimensions of liquidity and the limits of a single indicator; May 2023.
2. [Nasdaq — Bid-asked spread](https://www.nasdaq.com/glossary/b/bid-asked-spread). Definition of the quoted price gap.
3. [Nasdaq — Volume](https://www.nasdaq.com/glossary/v/volume). Stock volume as shares traded.
4. [SEC — Order Book Reporting Methods and Their Impact on Some Market Activity Measures](https://www.sec.gov/data-research/statistics-data-visualizations/order-book-reporting-methods-their-impact-some-market-activity-measures). Distinguishes order-book events; Data Highlight 2014-03. Its historical venue list is not used as a description of today's venues.
5. [SEC Investor.gov — Executing an Order](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order). Quote quantities, routing and changing execution conditions.
6. [SEC Investor.gov — Types of Orders](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders). Market-order price uncertainty and limit-price boundaries.
7. [CME Group — Liquidity and Immediacy](https://www.cmegroup.com/education/courses/trading-and-analysis/liquidity-and-immediacy). The risk and capital involved in supplying immediate execution; futures context.
8. [Fidelity — Trading FAQs: Placing Orders, Order execution](https://www.fidelity.com/trading/faqs-placing-orders). Non-displayed orders and changing available size.

Educational information only, not personalized investment advice. All prices, quantities, volume totals and execution-cost comparisons in the example are hypothetical and exclude fees.

---

## Draft package and editorial handoff — internal

**Author: ChatGPT.** Complete original draft for Mitch's requested liquidity topic on November 4, 2026. **Published** November 4, 2026 at [https://mindoverticks.com/posts/liquidity-spread-depth-volume/](https://mindoverticks.com/posts/liquidity-spread-depth-volume/) (Status: Published). Monetization: Affiliate link included (1 Harris link, tag mindovertic0e-20, disclosure adjacent). X share: Draft/Blocked, no status URL.

### Metadata

- Title: Liquidity: What a Tight Spread Doesn't Tell You
- Slug: liquidity-spread-depth-volume
- Meta description: A narrow spread can hide shallow liquidity. Follow a checked order-book example to see how depth, cancellations and volume affect execution.
- One-sentence takeaway: Liquidity depends on the quantity, price and timing of available orders; a narrow spread and heavy past volume cannot establish execution cost.
- Intended reader: newer/intermediate stock trader who understands a quote but treats spread or activity as a complete liquidity measure.
- Category: educational explainer; pillar Market Structure. Evergreen, impersonal education.
- Live URL (published 2026-11-04): [https://mindoverticks.com/posts/liquidity-spread-depth-volume/](https://mindoverticks.com/posts/liquidity-spread-depth-volume/)
- No download/calculator: the controlled comparison, native tables and depth visual teach this finite example without requiring personal account data or adding a tool.

### Topic reconciliation and originality

This reuses the previously blank **Bid, Ask and Spread: The Cost You Pay Before the Trade Starts** Idea. Its original Series relation and Part1 are retained. The old takeaway “Every round trip pays the spread” was replaced because it was too broad. No duplicate Posts record was created.

All25 current Posts records, including Ideas and Drafting items, and the seven published homepage articles were checked. No November4 liquidity article existed in that inventory. The live Partial Fills and T+1 pages were opened through homepage links after direct retrieval initially failed.

Partial Fills teaches completed versus unfilled quantity, average fills, order instructions and cancellation of the reader's own order. This draft instead compares **fully filled purchases across two controlled liquidity states**, with a provider cancellation leaving spread and past volume unchanged. It adds quantity-relative liquidity, midpoint benchmark accounting, replenishment and visible-data limits. T+1 explains post-trade funding; this article explicitly distinguishes that from pre-execution availability. The order-types Idea, VWAP Idea and other records remain untouched.

### Source pack and claim-to-source evidence

Every source used in the article was opened on November4,2026. Evidence excerpts below are deliberately short; they locate the exact supporting passage, not a claim that an entire paper was reproduced.

| Claim | Primary source and locator | Short supporting passage / interpretation boundary |
| --- | --- | --- |
| Liquidity has multiple dimensions; tight spreads can coexist with little best-quote size | ECB, Gauging the interplay between market liquidity and funding liquidity, May2023, section2: [https://www.ecb.europa.eu/press/financial-stability-publications/fsr/special/html/ecb.fsrart202305_01~830184261b.es.html](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/special/html/ecb.fsrart202305_01~830184261b.en.html) | “there is little volume available at the best quotes”. We use its conceptual framework, not a prediction or its historical euro-area conditions as today's market facts. |
| Spread is the bid/ask gap | Nasdaq, Bid-asked spread: [https://www.nasdaq.com/glossary/b/bid-asked-spread](https://www.nasdaq.com/glossary/b/bid-asked-spread) | “The difference between the bid and the asked prices.” The two-cent arithmetic is our hypothetical. |
| Stock volume measures completed share transfers | Nasdaq, Volume: [https://www.nasdaq.com/glossary/v/volume](https://www.nasdaq.com/glossary/v/volume) | “shares of a security that change hands”. The page defines daily volume; no observed volume statistic is used. CME's What is Volume? [https://www.cmegroup.com/education/courses/introduction-to-futures/what-is-volume](https://www.cmegroup.com/education/courses/introduction-to-futures/what-is-volume) was also opened to cross-check daily/intraday interval language, with its futures units kept distinct. |
| Posted liquidity changes through multiple order-book events | SEC, Data Highlight2014-03, Order Book Reporting Methods, “Two Order Book Methods”: [https://www.sec.gov/data-research/statistics-data-visualizations/order-book-reporting-methods-their-impact-some-market-activity-measures](https://www.sec.gov/data-research/statistics-data-visualizations/order-book-reporting-methods-their-impact-some-market-activity-measures) | “every order, cancel, modification, and execution”. Its2014 venue-specific feed classifications are not repeated as current facts. Canceling an unexecuted offer does not add completed-trade volume; the controlled example illustrates this distinction. |
| Quotes apply to quantities and can change while orders travel | SEC [Investor.gov](http://Investor.gov), Executing an Order, “Trade Execution Isn't Instantaneous”: [https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order) | “price quotes are only for a specific number of shares”. No rule change or execution-speed guarantee is asserted. |
| Limit sets a price condition, market order does not fix fill price | SEC [Investor.gov](http://Investor.gov), Types of Orders: [https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders) | “at a specific price or better”. No claim that a limit order ensures a fill; no universal uninterrupted execution guarantee. |
| Supplying immediacy entails capital use and price risk | CME, Liquidity and Immediacy, Liquidity section: [https://www.cmegroup.com/education/courses/trading-and-analysis/liquidity-and-immediacy](https://www.cmegroup.com/education/courses/trading-and-analysis/liquidity-and-immediacy) | “use of capital required for market-making”. Its futures discussion supports the economic mechanism, not stock-specific venue rules or all cancellation motives. |
| Visible book is incomplete; hidden orders and competing orders affect outcomes | Fidelity, Placing Orders FAQ, Order execution: [https://www.fidelity.com/trading/faqs-placing-orders](https://www.fidelity.com/trading/faqs-placing-orders) | “non-displayed orders at, inside, or outside”. Broker-owned primary operational guidance, not an endorsement or test of the broker. |

Links in the body and source list are clickable Markdown anchors. Both internal destinations below opened successfully:

- [https://mindoverticks.com/posts/partial-fills-explained/](https://mindoverticks.com/posts/partial-fills-explained/)
- [https://mindoverticks.com/posts/t1-settlement-available-cash/](https://mindoverticks.com/posts/t1-settlement-available-cash/)

### Checked calculation record

Assumptions: fictional stock; USD/share; individual shares, not round-lot display units; best bid39.98 stays fixed; offer prices40.00/40.04/40.12; A sizes500/100/250; B sizes100/100/250 after400shares at40.00 canceled; prior daily volume10,000 unchanged between snapshots. These are alternative purchases, not sequential trades. Within each purchase the book is fixed, accessible and uncontested; no hidden liquidity, price improvement or fees.

- Spread:40.00−39.98=0.02.
- A:400×40.00=16,000; average40.000.
- B:100×40.00=4,000;100×40.04=4,004;200×40.12=8,024. Quantity400; total16,028; average40.070.
- Difference:16,028−16,000=28.
- Midpoint:(39.98+40.00)/2=39.99;400×39.99=15,996.
- Midpoint comparison:A16,000−15,996=4;B16,028−15,996=32. Neither is a separate brokerage fee; incremental difference remains28.
- A50-share purchase fits at40.00 in both snapshots.
- Recomputed with Python Decimal and explicit assertions. This is writer self-checking, not independent fact-checker approval.
- Original SVG bars use the same quantity scale:500shares=420px;100=84px;250=210px. Price rows are discrete labeled categories, not a continuous linear price axis.

### Cover brief — subject-specific, production pending

Central lesson: an attractive quoted price can have very little size behind it. Short cover headline: **Liquidity / Behind the quote** (final headline may be tightened to fit the fixed type spec).

Use a polished flat editorial illustration of an **unframed market-depth profile**, with a narrow gap between bid/ask prices and a visibly thinning offer side. A restrained outline can indicate removed orders behind the remaining best offer. The subject must be immediately recognizable as trading liquidity; no water, dripping candles, animals, hands, notebooks, invented machines or unrelated props. Do not repeat Partial Fills' order-ticket progress bar or the T+1 calendar. Depth is the strongest subject here because the lesson concerns available quantity; do not default to another candlestick chart.

Render every price, quantity and literal depth relationship from code using this example; do not ask an image model to invent data. Any illustrative foreground treatment must stay crisp, flat and coherent, with no glossy3D, neon bloom or gradient-heavy shading. Approved examples guide rendering quality, not mandatory objects. The rejected dripping/glass liquidity concepts and unapproved Support & Resistance v4 revision are not approved style references.

Canvas1200×630, solidblack #000000; MOTblue #1d9bf0, red #f4212e only for risk/removal when appropriate, white #e7e9ea, gray #8b939c. Usable width1072px: roughly410pxtext /662pxgraphic (38.2%/61.8%). Graphic fills its region;62%creative/38%literal remains qualitative guidance, not an invented pixel measurement.

Original supplied logo icon44px high, aspect preserved,14pxgap; Inter800wordmark22px, bottom-left64pxleft/56pxbottom, Mind/Tickswhite and Overblue. Domain small top-right. Typography, data labels and logo placed deterministically. Cover must be labeled hypothetical and must not imply real order flow or predictive value. No finished cover or design approval is claimed.

### Body visual brief and asset

The article embeds a mobile-first original SVG, **liquidity-depth-mobile-first.svg**,760×1160. It answers: *How can a two-cent spread survive while the same purchase becomes more expensive?* Stacked A/B panels retain the same quote and quantity axis, display the three offer rows and identify each purchase cost and average.

- Colors: blue bars for displayed quantities; text and labels carry meaning without color. Black background.
- Labels: Hypothetical stock, quantities in shares, fixed book, fees and hidden orders excluded, not observed market data.
- Alt/caption: “Hypothetical stock order book. Before cancellation, ask quantities at40.00,40.04 and40.12 are500,100,250shares. After400shares at40.00 are canceled, quantities are100,100,250. Best bid39.98, best ask40.00 and past volume10,000 stay unchanged. A400-share buy costs16,000before and16,028after, excluding fees.”
- Original wide comparison SVG was also created during drafting; the attached stacked version is the article asset, chosen for phone readability. Native data tables remain selectable and provide the complete numbers.
- SVG parsed and rendered with Inkscape; portrait preview visually inspected. Core labels24–29px at760pxwidth are approximately12–15px at390pxwide. This is a design-size check, not a claim of live-site mobile QA.
- Before publication: verify Notion/file export to the site's preferred raster or SVG asset path, preserve full labels and caption, add HTML alt text, and inspect the actual mobile page. Do not publish a temporary file-upload URI.

### Monetization assessment

**Monetization decision: Affiliate link included.** One Amazon affiliate link, Larry Harris, Trading and Exchanges ([https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20](https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20), rel sponsored nofollow noopener), in Further reading with the disclosure and Amazon Associates statement adjacent; 0 links on 0a-20. Ledger confirmed on the live post 2026-11-04. No advertising program, product testing, book reading or other affiliate approval is invented.

### Honest check summary

Writer checks completed: requested topic; current guidance read; existing Idea reused; published and planned-topic inventory checked; all cited sources opened; math recomputed; synthetic data and assumptions labeled; chart drawn from those quantities; image rendered and visually inspected; internal links opened; prose checked for banned phrases, filler, repeated structure, claims of certainty and quiz content.

Status update 2026-11-04: Published (author ChatGPT). Gauge live QA PASS (provisional); cover v3 live and verified by Gauge and Pixel; monetization: Affiliate link included (1 Harris link). X share: Draft/Blocked, no status URL.

## Subject-and-audience editorial revision

Revision author: ChatGPT. Full revised manuscript: [[Liquidity — editorial revision]]. Assessment and source checks: [[Existing articles — subject and audience editorial review — 2026-11-04]].

Status: staged revision, not deployed. Existing Published status describes the current live version. Independent fact-check and managing-editor sign-off are not recorded for this revision. GrokBot was not involved.

## Full-guide rewrite — staged 2026-11-06, not deployed

Founder-directed (2026-11-05): replace this post with an in-depth guide modeled on the Globex guide's format, depth and style; do not go live yet. Author: MOT (Claude), from the Globex post's structure and 27 opened sources.

- Staged as Worker version 141 (34793e27-7532-4647-a165-5fd9d464889a), uploaded 2026-11-06 02:27 UTC. Live remains v140 (6f87e3cd-bc17-4641-bc9e-a9c3a7f2482b). Rollback after deploy: v140.
- Preview ([workers.dev](http://workers.dev) previews enabled for review): [https://34793e27-mot-footer-xlink.mforsburg621.workers.dev/posts/liquidity-spread-depth-volume/](https://34793e27-mot-footer-xlink.mforsburg621.workers.dev/posts/liquidity-spread-depth-volume/)
- Same title, slug, cover and publish date. Kicker becomes Market Structure · Core; 28 min read; dateline "revised November 6, 2026".
- New meta description: What liquidity means: spread, depth, price impact and resiliency, how to read an order book, and what happened when depth vanished in 2010, 2014 and 2020.
- New takeaway: The spread prices the first shares. Depth prices the rest, and the quote never shows it.
- Keeps the $28 hypothetical and May 6, 2010; adds order-book mechanics, a Walk the book calculator (no-JS fallback), the liquidity measures and Rules 600/605, Glosten-Milgrom and inventory risk, the square-root impact law, ES depth by session, Oct 15, 2014 and March 2020, LULD and Aug 24, 2015, commonality and liquidity spirals, an evidence scorecard, Limits.
- Monetization unchanged: one Harris affiliate link with adjacent disclosure.
- Details and QA record: HQ Change Log, entry 2026-11-06.

At deploy: set Level to Core, replace Meta description and Takeaway with the lines above, confirm dateModified/sitemap lastmod match the deploy date, add the revision line to Notes, and turn [workers.dev](http://workers.dev) previews back off. Status stays Published; the Published status describes whichever version is live.
