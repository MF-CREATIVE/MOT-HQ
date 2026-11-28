---
title: "Partial Fill"
type: "05 Glossary"
Category: "Execution"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Basics"
Page type: "Own page"
Related terms: "Market Order; Limit Order; Market Depth; Slippage"
Short definition: "Execution of only part of an order's requested quantity, leaving a remainder whose disposition depends on the order instructions."
Slug: "partial-fill"
Source: "https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14"
Status: "Published"
notion_id: "4110ab4c5723819e9d69ff0a55ac3a18"
---

# Partial Fill

## Explanation

An order requests a quantity; a fill records a completed transaction. A partial fill means some, but not all, of the requested quantity has executed at that moment. The remaining amount may still be active, may cancel under a timing instruction, or may fill later.

We therefore read the filled quantity together with the remainder's status rather than treating the initial order size as the current position. Several fills can occur at different prices, which calls for a quantity-weighted average rather than a simple average of price labels. The SEC investor bulletin (OIEA staff) describes stock orders through brokerage firms.

Other instruments and venues require their own allocation and order-handling documentation.

## Hypothetical example

Hypothetical stock buy: order for 100 shares, fills of 30 at $50 and 40 at $50.02, with 30 shares still unfilled. Filled value is $1,500 + $2,000.80 = $3,500.80; average fill is $3,500.80 / 70 = about $50.01143 before fees. No later fill is assumed.

## Related terms

Market Order; Limit Order; Market Depth; Slippage

## Existing full-guide context

Context in an existing, opened full guide: [Partial Fills: Why Your Order Can Execute in Pieces](https://mindoverticks.com/posts/partial-fills-explained/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[Partial Fills Why Your Order Can Execute in Pieces|Partial Fills: Why Your Order Can Execute in Pieces]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [SEC Investor.gov — Understanding Order Types, updated August 18, 2026](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14).

Short matching passage: "parts of a large market order may execute at different prices".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: U.S. stock-order mechanics only; remaining quantity and broker-specific timing instructions must be confirmed. Example assumes stated fills and excludes fees.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
