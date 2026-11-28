---
title: "Position Sizing"
type: "05 Glossary"
Category: "Risk"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Last touched by: "Architect"
Level: "Core"
Owner: "Fact-Checker"
Page type: "Own page"
Related terms: "Stop-Loss Order; Tick Value; Risk per Trade; Drawdown; Trading Expectancy"
Short definition: "Choosing how much to trade so that the estimated loss, under a defined exit scenario, fits a predetermined risk budget."
Slug: "position-sizing"
Source: "https://www.cmegroup.com/education/courses/trade-and-risk-management/proper-position-size.html"
Status: "Published"
notion_id: "4080ab4c5723816494f9e75850ec611f"
---

# Position Sizing

## Explanation

Position sizing converts a chosen risk budget into a quantity of shares, contracts or other units. CME says the calculation needs both the stop location and the amount the trader is willing to risk. Divide the budget by estimated loss per unit, including the chosen allowance for fees and slippage, then respect whole-unit and minimum-size constraints. For futures, use the actual contract's tick or point value; do not substitute one contract's specifications for another's. A stop-loss order defines an intended exit trigger, not a guaranteed fill price or maximum loss. Other positions and changing execution conditions can alter total exposure. This explanation does not prescribe a risk percentage or interpret any prop-firm rules.

## Hypothetical example

For illustration only, the planned loss budget is $100 and estimated loss per contract, including estimated costs, is $25. The calculation gives 100 / 25 = 4 contracts. If estimated loss were $30, whole-contract sizing within that budget would round down to 3, not up to 4.

## Practical use

State the instrument, contract specification, stop distance and cost allowance before calculating size. Recalculate when these assumptions change.

## Related terms

Stop-Loss Order; Tick Value; Risk per Trade; Drawdown; Trading Expectancy

## Research revision and evidence

Access/revision date: November 7, 2026 (Eastern Time). Prepared by DATA-BOT as research drafting, not independent review. Status remains Draft; copy review and independent factual clearance are pending.

Opened source: [CME Group, Proper Position Size](https://www.cmegroup.com/education/courses/trade-and-risk-management/proper-position-size.html).

Short supporting passage: "To determine the correct position size, you must know two things".

Scope and limitations: Supports the stop/risk-budget basis. The source's percentage-risk recommendation is not adopted. Hypothetical contract costs are assumptions, not ES/NQ specifications or guaranteed fills.

No actual market sample, verification outcome, publication date or performance claim is supplied by these hypothetical examples. Source access date is not a publication date.

## Prior review context retained

2026-11-07 Architect fact-check: HOLD. The CME Trade and Risk Management course overview does not define position sizing. Example math checks out ($100 / $25 = 4). Needs an authoritative source; drop or source the prop-firm mention.

Prior source URL: [https://www.cmegroup.com/education/courses/trade-and-risk-management.html](https://www.cmegroup.com/education/courses/trade-and-risk-management.html). Pre-revision snapshot retained in the local batch handoff; prior HOLD has not been independently cleared.

## v2 copy correction note

Revision date: November 7, 2026 (Eastern Time). Applied evaluated BLOG-BOT wording suggestions only; source evidence, prior factual HOLD, Draft status and independent-review requirements are unchanged.

## v3 bounded copy/source-scope revision

Access/revision date: November 7, 2026 (Eastern Time). Accepted the copy-review's generic contract-specification wording instead of adding unsourced ES/NQ names or values. CME supports stop distance and per-tick conversion; fees, slippage and whole-contract rounding remain declared modeling assumptions. Reopened Schwab supports the stop-price/fill-price distinction. The hypothetical $25/$30 loss-per-unit inputs are not specifications for any named contract.

Initial BLOG-BOT v2 feedback has been evaluated; revised copy and source fit require separate independent re-review. All existing factual HOLDs and prior review text are retained verbatim; no HOLD, Draft status or release gate is cleared. Source access is not publication dating.
