---
title: "Put Option"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Basics"
Page type: "Own page"
Related terms: "Call Option; Strike Price; Option Premium; Intrinsic Value; Hedging"
Short definition: "An option giving its holder the right to sell the underlying at a specified strike price under the contract's exercise rules."
Slug: "put-option"
Source: "https://www.optionseducation.org/optionsoverview/what-is-an-option"
Status: "Published"
notion_id: "4110ab4c572381a99373cb1819bb57fe"
---

# Put Option

## Explanation

A put gives its buyer a sale right rather than an obligation to sell immediately. The buyer pays a premium, while a writer who sells to open accepts the corresponding purchase obligation if assigned. For a stock put, intrinsic value arises when the stock is below the strike.

We subtract the premium and costs before calling a positive payoff a profit. A put can be used in a hedge, but that purpose does not make it free or remove its expiration. The example below concerns the holder's expiration payoff per share.

Contract exercise rules, settlement and deliverable size must be checked separately.

## Hypothetical example

Hypothetical stock option at expiration: strike $100, stock $92 and premium paid $3 per share. Payoff is max(100 - 92, 0) = $8 per share; profit is $8 - $3 = $5 per share before fees.

## Related terms

Call Option; Strike Price; Option Premium; Intrinsic Value; Hedging

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — What is an Option?](https://www.optionseducation.org/optionsoverview/what-is-an-option).

Short matching passage: "you have the right to sell the underlying instrument".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Stock-put payoff only; no universal exercise style, multiplier or cash-settlement mechanism asserted. Writing a put has different obligations from buying it.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
