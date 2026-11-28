---
title: "Intrinsic Value"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Level: "Core"
Page type: "Own page"
Related terms: "Strike Price; Option Premium; Time Value; Call Option; Put Option"
Short definition: "The nonnegative amount an option is in the money, calculated from its strike and the relevant underlying price."
Slug: "intrinsic-value"
Source: "https://www.optionseducation.org/optionsoverview/options-pricing"
Status: "Published"
notion_id: "4110ab4c572381378506e43bfe373e28"
---

# Intrinsic Value

## Explanation

Intrinsic value isolates the favorable difference between the underlying price and strike, without counting the option's remaining time value. For a simple stock call it is max(stock price minus strike, zero); for a put it is max(strike minus stock price, zero). An out-of-the-money option has zero intrinsic value, not a negative amount.

It may still command a premium before expiration. We keep intrinsic value separate from total option price and from profit after the original premium. These formulas describe conventional stock-option payoff mechanics; they do not specify exercise eligibility, cash-settlement reference prices or a broker's executable bid.

## Hypothetical example

Hypothetical stock at $103 with a $100 strike: call intrinsic value is max(103 - 100, 0) = $3 per share; put intrinsic value is max(100 - 103, 0) = $0. A call premium of $4 would contain another $1 beyond intrinsic value.

## Related terms

Strike Price; Option Premium; Time Value; Call Option; Put Option

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — Options Pricing](https://www.optionseducation.org/optionsoverview/options-pricing).

Short matching passage: "Only in-the-money options have intrinsic value.".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Conventional stock-option formulas, per share. Exercise permission and actual sale prices are separate. European-style and nonstandard contracts require their own pricing/settlement conventions.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
