---
title: "Time Value"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Core"
Page type: "Own page"
Related terms: "Intrinsic Value; Option Premium; Theta; Implied Volatility"
Short definition: "The portion of an option's premium above its intrinsic value, also called extrinsic value."
Slug: "time-value"
Source: "https://www.optionseducation.org/optionsoverview/options-pricing"
Status: "Published"
notion_id: "4110ab4c572381928005e2f8b3d29bfa"
---

# Time Value

## Explanation

In the conventional stock-option example here, time value is the premium left after subtracting intrinsic value. Despite the name, it reflects more than the calendar: volatility, rates and dividends also enter option pricing. We should not treat it as a fixed daily fee or confuse it with theta, which measures sensitivity to time passing under stated assumptions.

A stock option with no intrinsic value can still have time value before expiration. At expiration, the payoff follows the contract’s terms; any premium paid remains a separate cost in the profit calculation. Use a consistent underlying price and option quote when separating the components.

## Hypothetical example

Hypothetical stock call before expiration: stock $104, strike $100 and premium $6 per share. Intrinsic value is $4 and time value is $6 - $4 = $2. This is a component calculation, not a prediction of tomorrow’s price.

## Related terms

Intrinsic Value; Option Premium; Theta; Implied Volatility

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — Options Pricing](https://www.optionseducation.org/optionsoverview/options-pricing).

Short matching passage: "Time value is any premium in excess of intrinsic value".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Conventional premium decomposition for the stated stock-option example. No claim that every model or deep-in-the-money European option has identical bounds; no fixed decay rate asserted.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
