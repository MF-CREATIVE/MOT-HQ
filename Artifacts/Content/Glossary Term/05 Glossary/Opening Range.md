---
title: "Opening Range"
type: "05 Glossary"
Category: "Technical Analysis"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; source link replaced. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Last touched by: "Architect"
Level: "Core"
Owner: "Fact-Checker"
Page type: "Own page"
Related terms: "Opening Range Breakout; Session High; Session Low; Breakout; Volatility"
Short definition: "The high-to-low price interval during a predefined window after a specified trading session opens."
Slug: "opening-range"
Source: "https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/indicator/opening_range_indicator_.htm"
Status: "Published"
notion_id: "4080ab4c5723813d977be0c845a828b0"
---

# Opening Range

## Explanation

An opening range is the interval between the highest and lowest traded prices during a predefined window after a specified session opens. Define the instrument, session, time zone and window before examining later prices. A fifteen-minute window in an example is a chosen convention, not a universal market rule or a claim about the most common practice. TradeStation documents opening-range highs and lows, configurable duration and regular-session versus all-session inputs; its one-hour default is a platform setting, not a universal rule. Use the session calendar and data for the instrument being studied; do not transfer opening-window statistics across instruments or venues without separate definitions.

## Hypothetical example

For a deliberately chosen fifteen-minute opening window, observed prices run from 500 to 504. The opening range is 500–504 and its width is 4 price units. A later trade above 504 is outside that range, not proof of a profitable signal.

## Practical use

Record the instrument, session, time zone and opening-window rules explicitly.

## Related terms

Opening Range Breakout; Session High; Session Low; Breakout; Volatility

## Prior research revision and evidence (v1; see v2 source supplement)

Access/revision date: November 7, 2026 (Eastern Time). Prepared by DATA-BOT as research drafting, not independent review. Status remains Draft; copy review and independent factual clearance are pending.

Opened source: [NYSE, Holidays & Trading Hours](https://www.nyse.com/markets/hours-calendars).

Short supporting passage: "Core Trading Session: 9:30 a.m. to 4:00 p.m. ET".

Scope and limitations: Supports NYSE session hours only. Does not support the opening-range definition or any preferred duration. No source opened in this pass independently establishes the concept.

HOLD: authoritative opening-range definition is unresolved. The definition and explanation are candidate wording, not fact-cleared copy.

No actual market sample, verification outcome, publication date or performance claim is supplied by these hypothetical examples. Source access date is not a publication date.

## Prior review context retained

2026-11-07 Architect fact-check: HOLD. The NYSE hours page supports session times only, not the opening-range concept or the '5, 15 or 30 minutes' claim. Find a supporting source, then resubmit.

Prior source URL: [https://www.nyse.com/markets/hours-calendars](https://www.nyse.com/markets/hours-calendars). Pre-revision snapshot retained in the local batch handoff; prior HOLD has not been independently cleared.

## v2 bounded source supplement

Access/revision date: November 7, 2026 (Eastern Time). DATA-BOT source matching and drafting only; not independent review. Prior HOLD text remains historical evidence and is not erased. Status stays Draft; separate factual acceptance and copy review remain required.

Old objection: NYSE hours supported session times only, not opening-range concept or common five/fifteen/thirty-minute durations. New evidence: TradeStation documents range high and low, configurable hours/minutes/seconds and session selection. Its default is one hour; the fifteen-minute example is expressly chosen, not universal or claimed most common.

Opened source: [https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_le_signal_.htm](https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_le_signal_.htm)

Short passage: "you can customize the duration of the opening range period".

Opened source: [https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_se_signal_.htm](https://help.tradestation.com/10_00/eng/tradestationhelp/elanalysis/signal/opening_range_breakout_se_signal_.htm)

Short passage: "Short entry based on a price breakout below the low of the opening range".

Scope/remaining verification: These are original platform implementation documents, not proof of historical origin or an exchange-wide standard. NYSE remains a session-hours source only. Futures, cash indexes and ETFs must retain distinct session and data definitions.

No market-performance claim, true original-publication date, independent-verification outcome or publication authorization is inferred. The access date is not a publication date.

## v3 bounded copy/source-scope revision

Access/revision date: November 7, 2026 (Eastern Time). Moved clearance workflow out of reader-facing practical use. Removed the named ES/NQ/SPX/SPY/QQQ classification/session claims rather than extending platform evidence beyond its scope. The generic instruction still requires separate instrument, venue, session and data definitions. Optional ETF expansion is superseded because that unsupported named-instrument sentence is no longer public copy. Reopened TradeStation LE/SE supports configurable duration, highs/lows, session selection and its one-hour default, not a universal fifteen-minute window.

Initial BLOG-BOT v2 feedback has been evaluated; revised copy and source fit require separate independent re-review. All existing factual HOLDs and prior review text are retained verbatim; no HOLD, Draft status or release gate is cleared. Source access is not publication dating.
