---
title: "Opening Range Breakout (ORB)"
type: "05 Glossary"
Category: "Technical Analysis"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Last touched by: "Architect"
Level: "Core"
Owner: "Fact-Checker"
Page type: "Own page"
Related terms: "Opening Range; Breakout; False Breakout; Stop-Loss Order; Backtesting"
Short definition: "A trading setup with explicit rules for a move beyond a previously measured opening range."
Slug: "opening-range-breakout-orb"
Source: "https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_le_signal_.htm"
Status: "Published"
notion_id: "4080ab4c572381549ec7e751b62113b8"
---

# Opening Range Breakout (ORB)

## Explanation

An opening range breakout uses an opening window's high and low as boundaries for a later trading rule. Define that window before looking for a trigger. A rule might require the first trade outside a boundary, a candle close, or a retest; these are different strategies and should not be combined in one result. Entry, stop, exit, costs and missed-fill assumptions also need explicit definitions. This is a description of a setup, not evidence that it has an edge. TradeStation generates a long entry order after a close above the opening-range high, or a short entry order after a close below its low, for the next bar's open; duration and offsets are configurable. Do not attach win rates or return claims without instrument-specific evidence.

## Hypothetical example

An illustrative window covering the first fifteen minutes of the specified session has a low of 100 and a high of 102. An illustrative rule recognizes a long trigger only after a subsequent one-minute candle closes above 102. This specifies a trigger, not a recommendation or a profitability claim.

## Practical use

Before testing, specify instrument, session, window, entry and exit rules. The platform documentation establishes a method, not a profitable edge; no performance assertion has been validated.

## Related terms

Opening Range; Breakout; False Breakout; Stop-Loss Order; Backtesting

## Prior research revision and evidence (v1; see v2 source supplement)

Access/revision date: November 7, 2026 (Eastern Time). Prepared by DATA-BOT as research drafting, not independent review. Status remains Draft; copy review and independent factual clearance are pending.

Legacy source (unverified): [https://www.cmegroup.com/education/courses/technical-analysis.html](https://www.cmegroup.com/education/courses/technical-analysis.html).

Scope and limitations: The legacy CME course-overview URL is retained as historical context only and does not verify ORB. No suitable supporting passage was obtained.

HOLD: authoritative description of ORB unresolved. Candidate wording is not fact-cleared copy.

No actual market sample, verification outcome, publication date or performance claim is supplied by these hypothetical examples. Source access date is not a publication date.

## Prior review context retained

2026-11-07 Architect fact-check: HOLD. The CME Technical Analysis course overview does not cover opening range breakouts. Needs a supporting source (e.g., the original published description of the method), then resubmit.

Prior source URL: [https://www.cmegroup.com/education/courses/technical-analysis.html](https://www.cmegroup.com/education/courses/technical-analysis.html). Pre-revision snapshot retained in the local batch handoff; prior HOLD has not been independently cleared.

## v2 bounded source supplement

Access/revision date: November 7, 2026 (Eastern Time). DATA-BOT source matching and drafting only; not independent review. Prior HOLD text remains historical evidence and is not erased. Status stays Draft; separate factual acceptance and copy review remain required.

Old objection: generic CME overview did not cover ORB. New evidence: TradeStation explicitly names Opening Range Breakout LE and SE, documents entries after closes beyond high/low, configurable duration, session choice and price offsets. A published platform description addresses the missing method source; historical-origin attribution is not claimed.

Opened source: [https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_le_signal_.htm](https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_le_signal_.htm)

Short passage: "a bar closes above the high of the opening range period".

Opened source: [https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_se_signal_.htm](https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_se_signal_.htm)

Short passage: "a short entry order is generated for the next bar's open".

Scope/remaining verification: This is one implementation: signal on a qualifying close and order for next bar open. The glossary example describes a trigger, not an assumed fill. Configurable defaults are not universal. No edge, win rate or profitability evidence is asserted.

No market-performance claim, true original-publication date, independent-verification outcome or publication authorization is inferred. The access date is not a publication date.

## v3 bounded copy/source-scope revision

Access/revision date: November 7, 2026 (Eastern Time). Distinguished order generation for the next bar's open from a qualifying close and from actual execution, matching reopened TradeStation LE/SE. This establishes one platform method, not historical origin, a universal strategy, actual fills or edge.

Initial BLOG-BOT v2 feedback has been evaluated; revised copy and source fit require separate independent re-review. All existing factual HOLDs and prior review text are retained verbatim; no HOLD, Draft status or release gate is cleared. Source access is not publication dating.
