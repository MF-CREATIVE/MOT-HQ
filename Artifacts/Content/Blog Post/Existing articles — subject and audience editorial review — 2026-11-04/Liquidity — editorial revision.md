---
title: "Liquidity — editorial revision"
notion_id: "40e0ab4c5723814f8e1bf4a4333515bf"
---

# Liquidity — editorial revision

**Revision author:** ChatGPT

**Status:** Proposed replacement manuscript; not live. Independent fact-check and managing-editor release review are not recorded.

**Reader and purpose:** Basics · execution conditions.

**Assessment:** Emphasize quantity-dependent depth and changing orders; finish with the controlled example rather than another checklist.

[Current live article](https://mindoverticks.com/posts/liquidity-spread-depth-volume/)

---

Market Structure · Basics

# Liquidity: What a Tight Spread Doesn't Tell You

A narrow spread can hide shallow liquidity. Follow a checked order-book example to see how depth, cancellations and volume affect execution.

November 4, 2026 · 8 min read

![Conceptual illustration: a magnifying glass reveals sparse red sell orders behind a bid-and-ask quote, contrasting with blue buy orders.](https://mindoverticks.com/img/posts/liquidity/liquidity-cover-v3.webp?v=8cd62333)

Conceptual illustration: a magnifying glass reveals sparse red sell orders behind a bid-and-ask quote, contrasting with blue buy orders.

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

![Original illustration: hypothetical ask-side depth before and after the cancellation. Both snapshots have a two-cent spread and 10,000 shares of prior volume. Under the fixed-book assumptions below, the same 400-share purchase costs $16,000 in A and $16,028 in B. The underlying quantities remain available in the table above.](https://mindoverticks.com/img/posts/liquidity/liquidity-depth-mobile-first.svg?v=bcf99982)

Original illustration: hypothetical ask-side depth before and after the cancellation. Both snapshots have a two-cent spread and 10,000 shares of prior volume. Under the fixed-book assumptions below, the same 400-share purchase costs $16,000 in A and $16,028 in B. The underlying quantities remain available in the table above.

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
| 400 total | — | $16,028 |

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

## Interpret a snapshot without turning it into a forecast

Snapshot B establishes a narrower fact than “this stock is illiquid”: under the stated assumptions it offers less size at $40.00, so the 400-share purchase reaches higher prices. It does not establish how the next snapshot will look or which way the stock will move. The 50-share purchase shows why liquidity is relative to the quantity being considered.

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

One cancellation left the spread at two cents and prior volume at 10,000 shares, yet raised the hypothetical 400-share purchase cost by $28. The displayed prices were unchanged; the quantities supporting them were not. That is the extra information depth contributes to a quote.

## Further reading

Disclosure: Some links are affiliate links. If you buy through them, MindOverTicks may earn a commission at no additional cost to you. As an Amazon Associate, MindOverTicks earns from qualifying purchases.

For a deeper treatment of liquidity, dealers and trading costs, Larry Harris’s [Trading and Exchanges](https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20) develops the mechanics behind spreads and order-book depth. Published in the early 2000s, it is a foundational reference, not a guide to today’s venue rules.

## Sources and further learning

All sources below were opened and checked on November 4, 2026.

- [European Central Bank — Gauging the interplay between market liquidity and funding liquidity, section 2](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/special/html/ecb.fsrart202305_01~830184261b.en.html). Dimensions of liquidity and the limits of a single indicator; May 2023.
- [Nasdaq — Bid-asked spread](https://www.nasdaq.com/glossary/b/bid-asked-spread). Definition of the quoted price gap.
- [Nasdaq — Volume](https://www.nasdaq.com/glossary/v/volume). Stock volume as shares traded.
- [SEC — Order Book Reporting Methods and Their Impact on Some Market Activity Measures](https://www.sec.gov/data-research/statistics-data-visualizations/order-book-reporting-methods-their-impact-some-market-activity-measures). Distinguishes order-book events; Data Highlight 2014-03. Its historical venue list is not used as a description of today's venues.
- [SEC Investor.gov — Executing an Order](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order). Quote quantities, routing and changing execution conditions.
- [SEC Investor.gov — Types of Orders](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders). Market-order price uncertainty and limit-price boundaries.
- [CME Group — Liquidity and Immediacy](https://www.cmegroup.com/education/courses/trading-and-analysis/liquidity-and-immediacy). The risk and capital involved in supplying immediate execution; futures context.
- [Fidelity — Trading FAQs: Placing Orders, Order execution](https://www.fidelity.com/trading/faqs-placing-orders). Non-displayed orders and changing available size.

*Educational information only, not personalized investment advice. All prices, quantities, volume totals and execution-cost comparisons in the example are hypothetical and exclude fees.* See the full [Disclaimer](https://mindoverticks.com/disclaimer/).

Up next: [Sold, but Not Settled: How T+1 Changes Your Available Cash](https://mindoverticks.com/posts/t1-settlement-available-cash/) · [Share on X](https://x.com/intent/post?text=Liquidity%3A%20What%20a%20Tight%20Spread%20Doesn%27t%20Tell%20You&url=https%3A%2F%2Fmindoverticks.com%2Fposts%2Fliquidity-spread-depth-volume%2F) · Follow [@MOT_HQ](https://x.com/MOT_HQ)
