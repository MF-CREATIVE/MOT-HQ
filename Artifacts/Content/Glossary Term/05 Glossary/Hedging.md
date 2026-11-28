---
title: "Hedging"
type: "05 Glossary"
Category: "Risk"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Core"
Page type: "Own page"
Related terms: "Put Option; Basis; Delta; Position Sizing"
Short definition: "Taking an offsetting exposure to reduce a specified risk in an existing position or future transaction."
Slug: "hedging"
Source: "https://www.chicagofed.org/~/media/publications/understanding-derivatives/understanding-derivatives-chapter-4-hedging-pdf.pdf?la=en"
Status: "Published"
notion_id: "4110ab4c572381a6afdede1dd10eb713"
---

# Hedging

## Explanation

A hedge starts with an exposure we want to reduce and an offset chosen for that purpose. It does not mean the two positions must offset perfectly or that the hedge makes a profit on its own. A protective stock put illustrates one approach: the holder pays a premium for the right to sell the shares at the put’s strike price, subject to the contract’s exercise rules. Below-strike protection lasts only until the put expires; it is distinct from the sale right at the strike.

Other hedges use different instruments and can create different cash-flow or tracking risks. We need the hedge's horizon, size and cost before evaluating the combined position. The expiration example below deliberately excludes fees, taxes and dividends; it is not a recommendation or an intraday valuation model.

## Hypothetical example

Hypothetical expiration: 100 shares bought at $100 plus a put covering those 100 shares, strike $95 and premium $2 per share. If the stock finishes at $80, stock loss is $2,000; put payoff is $1,500; premium is $200. Combined loss is $700, excluding fees, taxes and dividends.

## Related terms

Put Option; Basis; Delta; Position Sizing

## Existing full-guide context

Context in an existing, opened full guide: [Hedging: How Traders Cap a Loss, and What It Costs](https://mindoverticks.com/posts/hedging/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[Hedging How Traders Cap a Loss, and What It Costs|Hedging: How Traders Cap a Loss, and What It Costs]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [Fidelity (content by The Options Institute at CBOE) — Protective put (long stock + long put)](https://www.fidelity.com/learning-center/investment-products/options/options-strategy-guide/protective-put).

Short matching passage: "the purchased put provides protection below the strike price".

Claim support: the Chicago Fed chapter supports the general risk-offsetting definition; the Fidelity/CBOE content supports the protective-put mechanism and example. The stated example is hypothetical, not source market data.

General-definition source, separately opened: [Richard Heckinger and Ivana Ruffini, Federal Reserve Bank of Chicago, Understanding Derivatives: Markets and Infrastructure, chapter 4, Hedging (2015), pp. 40–41](https://www.chicagofed.org/~/media/publications/understanding-derivatives/understanding-derivatives-chapter-4-hedging-pdf.pdf?la=en). Short matching passage (p. 40): "takes on a negatively correlated position (the hedge) to a currently held asset or liability." Page 41 illustrates hedging an expected future receivable. Used for the risk-offsetting definition, not current regulations or performance statistics. The PDF and extracted text are preserved in the v2 local evidence packet. Accessed November 7, 2026 (Eastern Time).

The Fidelity page, with content by The Options Institute at CBOE, supports the protective-put example rather than serving as the sole general hedging definition. Its exercise statement is: "If a put is exercised, then stock is sold at the strike price of the put." Protection below the strike is distinct from the right to sell at that strike.

Scope and limitations: Protective-put arithmetic at expiration only, explicitly stipulated share coverage. no perfect hedge, tax treatment or interim valuation asserted.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
