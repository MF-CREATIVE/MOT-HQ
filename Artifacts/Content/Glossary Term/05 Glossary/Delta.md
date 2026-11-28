---
title: "Delta"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Level: "Core"
Page type: "Own page"
Related terms: "Gamma; Call Option; Put Option; Hedging; Option Premium"
Short definition: "An option-price sensitivity estimating the change in premium for a small change in the underlying price, with other inputs held fixed."
Slug: "delta"
Source: "https://www.optionseducation.org/advancedconcepts/delta"
Status: "Published"
notion_id: "4110ab4c5723812e9457ed75db9301d8"
---

# Delta

## Explanation

Delta measures local price sensitivity rather than a complete forecast of an option's next price. For stock options quoted per share, a delta of 0.50 means an underlying move of one dollar contributes about fifty cents to the premium, with other pricing inputs fixed. The sign matters: a purchased conventional call has positive delta and a purchased put has negative delta.

Selling the option reverses the position exposure. Delta itself can change as the underlying moves, which is where gamma enters. We must also specify quotation units before scaling a per-share sensitivity into a contract or portfolio amount.

Delta is not a direct probability of earning a profit.

## Hypothetical example

Hypothetical long stock call: delta 0.40, underlying rises $0.50, all other inputs held fixed. First-order estimated premium change is 0.40 x $0.50 = $0.20 per share. With an explicitly assumed 100-share contract, that is about $20 before costs; actual repricing can differ.

## Related terms

Gamma; Call Option; Put Option; Hedging; Option Premium

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — Delta](https://www.optionseducation.org/advancedconcepts/delta).

Short matching passage: "Delta is a theoretical estimate".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Greek input is stipulated, not generated from a pricing model. Small-move linear approximation only. No empirical probability, complete repricing or market sample is claimed.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
