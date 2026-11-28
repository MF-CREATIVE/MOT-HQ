---
title: "Market Depth"
type: "05 Glossary"
Category: "Market Structure"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Core"
Page type: "Own page"
Related terms: "Order Book; Liquidity; Bid–Ask Spread; Volume; Price Impact"
Short definition: "The quantity of buying and selling interest available at specified prices, often measured from displayed orders in an order book."
Slug: "market-depth"
Source: "https://www.nasdaq.com/products/data/equities/nasdaq-totalview/depth-data"
Status: "Published"
notion_id: "4110ab4c572381e199c4c160c1997968"
---

# Market Depth

## Explanation

Depth adds quantities to the prices on a quote screen. We might measure it only at the best bid and ask or sum several price levels, so a depth number needs a stated coverage rule. Nasdaq describes depth data as prices and quantities of displayed orders; that coverage does not make one venue's book the entire market.

Depth is also different from volume, which counts completed trades. A narrow spread can sit in front of little size. The snapshot below records displayed quantities at one moment, without assuming they will remain available when an order arrives.

In practice, a displayed quantity is an observation, not a reservation of a future fill.

## Hypothetical example

Hypothetical one-venue stock book: offers show 100 shares at $20.00 and 200 at $20.05. Displayed ask depth across those two levels is 300 shares; depth at the best ask is only 100. These are different measures, not competing answers.

## Related terms

Order Book; Liquidity; Bid–Ask Spread; Volume; Price Impact

## Existing full-guide context

Context in an existing, opened full guide: [Liquidity: What a Tight Spread Doesn’t Tell You](https://mindoverticks.com/posts/liquidity-spread-depth-volume/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[Liquidity What a Tight Spread Doesn't Tell You|Liquidity: What a Tight Spread Doesn't Tell You]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [Nasdaq — Level-Up Your Retail Trading with Depth Data](https://www.nasdaq.com/products/data/equities/nasdaq-totalview/depth-data).

Short matching passage: "the number of shares at each price level".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Displayed Nasdaq equity-book definition, with stated venue/level coverage; not all venues, hidden liquidity or a guarantee of available execution. No predictive claims from vendor marketing adopted.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
