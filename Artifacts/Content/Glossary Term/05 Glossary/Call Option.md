---
title: "Call Option"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Basics"
Page type: "Own page"
Related terms: "Put Option; Strike Price; Option Premium; Intrinsic Value; Delta"
Short definition: "An option giving its holder the right to buy the underlying at a specified strike price under the contract's exercise rules."
Slug: "call-option"
Source: "https://www.optionseducation.org/optionsoverview/what-is-an-option"
Status: "Published"
notion_id: "4110ab4c57238166a732ed8edbceb699"
---

# Call Option

## Explanation

A call separates a purchase right from ownership of the underlying asset. The buyer pays a premium for that right; a writer who sells to open takes the corresponding obligation if assigned. We therefore need to distinguish the holder's payoff from the writer's exposure.

A stock finishing above the strike can give the call intrinsic value, but that is not the same as a profit after the premium and costs. Exercise timing and settlement depend on the contract. This entry uses a simple stock-option payoff at expiration, not a cash-settled index option or an option on futures.

## Hypothetical example

Hypothetical stock option at expiration: strike $100, stock $108 and premium paid $3 per share. Payoff is max(108 - 100, 0) = $8 per share; profit is $8 - $3 = $5 per share before fees. No contract multiplier is assumed.

## Related terms

Put Option; Strike Price; Option Premium; Intrinsic Value; Delta

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — What is an Option?](https://www.optionseducation.org/optionsoverview/what-is-an-option).

Short matching passage: "you have the right to buy the underlying instrument".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Equity-option illustration only. Source describes American-style exercise language; the definition deliberately defers to the actual exercise rules. No promise that a stock rise produces a call profit.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
