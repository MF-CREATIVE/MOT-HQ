---
title: "Vega"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Level: "Core"
Page type: "Own page"
Related terms: "Implied Volatility; Option Premium; Theta; Delta"
Short definition: "An option-price sensitivity estimating premium change for a stated change in implied volatility, with other pricing inputs held fixed."
Slug: "vega"
Source: "https://www.optionseducation.org/advancedconcepts/vega"
Status: "Published"
notion_id: "4110ab4c5723815784c0eed9dddafd6c"
---

# Vega

## Explanation

Vega links a change in the model's implied-volatility input to a local change in option premium. The common quote is per one percentage-point change in volatility, not a one-percent relative increase. Moving from twenty to twenty-one percent is one percentage point.

We need that convention before multiplying vega by a volatility change. Both the underlying price and volatility may move together in the market, so vega alone cannot explain a completed trade's full result. It can change as the option changes, too.

The example uses an assumed per-share sensitivity rather than claiming to solve a pricing model or forecast future volatility.

## Hypothetical example

Hypothetical stock option: vega $0.10 per share per volatility percentage point. Implied volatility rises from 25% to 27%, a two-percentage-point change. Holding other inputs fixed gives an estimated $0.10 x 2 = $0.20 premium increase per share, or $20 for an assumed 100-share contract.

## Related terms

Implied Volatility; Option Premium; Theta; Delta

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — Vega](https://www.optionseducation.org/advancedconcepts/vega).

Short matching passage: "Vega measures an option’s sensitivity to changes in implied volatility.".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Percentage-point units explicitly chosen; a local estimate, not a reprice. Source’s strong language about historical-volatility correlation is not adopted.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
