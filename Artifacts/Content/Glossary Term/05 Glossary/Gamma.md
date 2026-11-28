---
title: "Gamma"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Core"
Page type: "Own page"
Related terms: "Delta; Theta; Implied Volatility; Call Option"
Short definition: "How much an option's delta is expected to change for a $1 move in the underlying price."
Slug: "gamma"
Source: "https://www.optionseducation.org/advancedconcepts/gamma"
Status: "Published"
notion_id: "4110ab4c572381dbbba1e051c1f4db58"
---

# Gamma

## Explanation

Gamma describes how delta changes, not the option's entire dollar price change. A large gamma means the same small underlying move changes directional sensitivity more sharply. Conventional purchased calls and puts have positive gamma; selling them reverses the position exposure.

That sign alone does not establish a profitable position because premiums, time passing and other inputs still matter. We state gamma's units alongside delta's units when using either in an example. A constant-gamma calculation is a local approximation, not a claim that sensitivity stays fixed over a large move.

Near expiration, precise model inputs and the strike relationship become especially important.

## Hypothetical example

Hypothetical stock call: initial delta 0.50 and gamma 0.04 per $1 underlying move. For a $0.50 rise, a local estimate gives delta change 0.04 x 0.50 = 0.02 and new delta about 0.52. This computes delta, not an exact option-price gain.

## Related terms

Delta; Theta; Implied Volatility; Call Option

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — Gamma](https://www.optionseducation.org/advancedconcepts/gamma).

Short matching passage: "How Delta is expected to change".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Constant-gamma illustration only; not a full repricing or measured dealer-position model. No inference that positive gamma ensures profit.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
