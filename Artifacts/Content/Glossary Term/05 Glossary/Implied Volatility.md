---
title: "Implied Volatility"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Core"
Page type: "Own page"
Related terms: "Vega; Volatility; Option Premium; Strike Price; Theta"
Short definition: "The volatility input that makes a chosen option pricing model match an observed option price."
Slug: "implied-volatility"
Source: "https://www.optionseducation.org/referencelibrary/faq/technical-information"
Status: "Published"
notion_id: "4110ab4c572381fc9ceed01736d28024"
---

# Implied Volatility

## Explanation

Implied volatility works backward from an option price through a specified pricing model. It is not the same as historical volatility measured from past returns, nor is it a direct observation of future price movement. The result depends on the strike, expiration, model and other inputs, including the underlying price.

Options traders normally express it as an annualized percentage, even for a short-dated contract. We therefore need both the quote convention and contract identity when comparing two readings. Different strikes can carry different implied volatilities.

A larger reading does not tell us whether the underlying will rise or fall, or whether buying the option will make money.

## Hypothetical example

Hypothetical displays show annualized implied volatility of 20% and then 25% for the same option under the same model convention. That is a five-percentage-point increase, or 25% relative to the initial 20%. No option price or realized future move is inferred.

## Related terms

Vega; Volatility; Option Premium; Strike Price; Theta

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — Technical Information, How is volatility measured?](https://www.optionseducation.org/referencelibrary/faq/technical-information).

Short matching passage: "calculated indirectly from current options prices using an option-pricing model".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Annualized quote convention; no model calibration or future-volatility forecast performed. Model fit can differ across strikes and expirations, as the opened FAQ explains.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
