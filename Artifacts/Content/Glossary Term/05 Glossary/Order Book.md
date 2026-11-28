---
title: "Order Book"
type: "05 Glossary"
Category: "Market Structure"
Handoff note: "2026-11-07 Architect: fact-checked (CME Liquidity Tool guide: book depth = buy and sell orders at each price level), edited, published at /glossary/order-book/ (Worker v190)."
Last edited: "2026-11-07T03:02"
Last touched by: "Architect"
Level: "Core"
Owner: "Glossary Editor"
Page type: "Own page"
Related terms: "Bid; Ask; Market Depth; Liquidity; Limit Order"
Short definition: "A display of resting buy and sell orders at price levels on a trading venue."
Slug: "order-book"
Source: "https://www.cmegroup.com/education/demos-and-tutorials/cme-liquidity-tool-user-guide.html"
Status: "Published"
notion_id: "4080ab4c5723813f9e73dbc1e500c841"
---

# Order Book

## Explanation

An order book organizes resting buy orders (bids) and sell orders (asks) by price. The best bid and best ask form the inside market; additional levels show displayed interest deeper in the book. It can help traders understand current quotes and nearby displayed size. However, it is only a snapshot: orders can be added, canceled, or executed rapidly, and displayed size does not reveal every participant’s intent or hidden liquidity. A large resting order is not proof that price must reverse or that the order will remain.

## Hypothetical example

The best ask shows 20 contracts at 100.25 and another 40 at 100.50. A larger buy may consume more than one level if new sellers do not appear.

## Practical use

Use order-book data as execution context, not a standalone prediction. Confirm the feed and venue match the traded instrument.

## Related terms

Bid; Ask; Market Depth; Liquidity; Limit Order
