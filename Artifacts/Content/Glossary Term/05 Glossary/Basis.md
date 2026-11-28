---
title: "Basis"
type: "05 Glossary"
Category: "Commodities"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Level: "Core"
Page type: "Own page"
Related terms: "Futures Contract; Hedging; Contango; Backwardation"
Short definition: "The cash (spot) price of a commodity minus the price of a futures contract, usually the nearby one, on the same or a related commodity."
Slug: "basis"
Source: "https://www.cmegroup.com/education/glossary"
Status: "Published"
notion_id: "4110ab4c5723811bba29c49d2aab16f1"
---

# Basis

## Explanation

Basis compares a cash price with a futures reference, rather than two delivery months in the futures curve. We use local cash minus nearby futures here, the convention stated in CME's glossary. Other documents can reverse the subtraction, so a sign without its formula is incomplete.

Location, grade, delivery period and units also affect which prices are comparable. A change in this difference can leave a cash exposure and its futures hedge imperfectly offset. The example calculates only the price difference; it does not measure hedge effectiveness or establish a forecast.

This commodity usage is distinct from a basis point, a unit equal to 0.01 percentage point, and from an option premium.

## Hypothetical example

Hypothetical grain prices in dollars per bushel: local cash $4.80 and the specified nearby future $5.00. Under cash-minus-futures, basis is -$0.20 per bushel. If cash later becomes $4.90 while that future remains $5.00, basis is -$0.10: a $0.10 strengthening under this convention.

## Related terms

Futures Contract; Hedging; Contango; Backwardation

## Existing full-guide context

Context in an existing, opened full guide: [Hedging: How Traders Cap a Loss, and What It Costs](https://mindoverticks.com/posts/hedging/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[Hedging How Traders Cap a Loss, and What It Costs|Hedging: How Traders Cap a Loss, and What It Costs]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [CME Group Glossary — Contango Market / Backwardation / Basis](https://www.cmegroup.com/education/glossary).

Short matching passage: "local cash market price minus the price of the nearby futures contract".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: Cash-minus-futures convention deliberately explicit; some market sources reverse it. Hypothetical comparable commodity/units only, not a cross-asset statistical hedge estimate.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
