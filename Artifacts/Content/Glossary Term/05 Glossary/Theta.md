---
title: "Theta"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Level: "Core"
Page type: "Own page"
Related terms: "Time Value; Gamma; Option Premium; Implied Volatility"
Short definition: "An option-price sensitivity estimating the change in premium as time passes, with the model's other inputs held fixed."
Slug: "theta"
Source: "https://www.optionseducation.org/advancedconcepts/theta"
Status: "Published"
notion_id: "4110ab4c572381229c46dc5c0545661f"
---

# Theta

## Explanation

Theta isolates the model's time-passing contribution to an option price. It is often quoted as premium change per day, but the day-count convention and sign must be stated. The Options Industry Council notes that models do not share one industry-wide decay method.

We therefore cannot multiply a displayed theta across a week and assume the result is an exact loss. Time decay is nonlinear, and the option's other pricing inputs can change at the same time. Theta also differs from time value: one is a sensitivity and the other is a premium component.

The hypothetical below stipulates one calendar day and a per-share quote.

## Hypothetical example

Hypothetical stock call: theta -$0.04 per share per calendar day, with all other inputs held fixed. The one-day local estimate is -$0.04; an assumed 100-share contract implies about -$4 before fees. This does not establish the actual weekend price change.

## Related terms

Time Value; Gamma; Option Premium; Implied Volatility

## Existing full-guide context

Context in an existing, opened full guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). This is a contextual guide link, not a claim that a dedicated guide exists for every term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). This is an access date, not an original-publication or meaningful-update date.

Opened authoritative source: [OCC Options Industry Council — Theta](https://www.optionseducation.org/advancedconcepts/theta).

Short matching passage: "there is no industry-wide method for decaying options".

Claim support: the passage supports the core definition/mechanism; examples and sensitivity inputs are explicitly hypothetical, not source market data.

Scope and limitations: One-day local estimate with explicit calendar-day convention. Negative theta is stipulated for this example, not asserted for every option configuration. No fixed daily fee or seller income promise.

Prepared by DATA-BOT, batch new-25-01. Status Draft. Copy review and independent factual/source review are pending; no independent review, actual-market reproduction, publication or deployment is represented. Example arithmetic is checked by the drafting agent only. Owner and Last touched by are left unset because DATA-BOT is not a live schema option; no role enum is created.
