---
title: "Rho"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Level: "Core"
Page type: "Own page"
Related terms: "Option Premium; Vega; Delta; Implied Volatility"
Short definition: "An option-price sensitivity estimating premium change for a stated interest-rate change, with other pricing inputs held fixed."
Slug: "rho"
Source: "https://www.optionseducation.org/advancedconcepts/rho"
Status: "Published"
notion_id: "4110ab4c572381428129e39e71fe01c8"
---

# Rho

## Explanation

Rho measures the interest-rate contribution to a model's option value. It is commonly quoted per one percentage-point change in the chosen rate input. That is different from a one-percent relative change in the rate, and different again from a single basis point.

For conventional stock-option models, purchased calls and puts can have opposite rho signs. We should identify the option, rate convention and quotation units before converting the sensitivity into money. A central-bank announcement does not move only one model input: stock prices and implied volatility can change as well.

The calculation below deliberately isolates the assumed rate change rather than predicting an event response.

## Hypothetical example

Hypothetical stock call: rho +$0.04 per share per rate percentage point. A model rate rising from 4.0% to 4.5% changes by 0.5 percentage point, so the local price contribution is $0.04 x 0.5 = $0.02 per share, with other inputs fixed.

## Related terms

Option Premium; Vega; Delta; Implied Volatility

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — Rho](https://www.optionseducation.org/advancedconcepts/rho).

Short matching passage: "Rho is the measure of an option's sensitivity to interest rate changes.".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: The chosen rate and per-percentage-point convention are stipulated. No forecast of rate decisions, fixed broker financing cost or exact repricing is claimed.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
