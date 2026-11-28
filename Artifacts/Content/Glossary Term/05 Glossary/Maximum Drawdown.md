---
title: "Maximum Drawdown"
type: "05 Glossary"
Category: "Risk"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Last touched by: "Architect"
Level: "Core"
Owner: "Fact-Checker"
Page type: "Own page"
Related terms: "Drawdown; Risk of Ruin; Position Sizing; Equity Curve; Recovery Factor"
Short definition: "The largest decline in equity or strategy value from a peak to a later trough, within a specified observation period."
Slug: "maximum-drawdown"
Source: "https://rdrr.io/cran/PerformanceAnalytics/man/maxDrawdown.html"
Status: "Published"
notion_id: "4080ab4c57238124ba76e1f2dfe7f3a1"
---

# Maximum Drawdown

## Explanation

Maximum drawdown measures the largest decline from an earlier peak to a later trough within a chosen history. A percentage drawdown uses the earlier peak as its denominator, not the starting balance. State whether the result is reported as a positive loss magnitude or a negative return. Also identify the sample period, observation frequency, treatment of deposits and withdrawals, and whether equity includes unrealized gains and losses. Daily observations can miss an intraday decline. PerformanceAnalytics documents this calculation from a cumulative-return series and allows either sign convention. The result describes the observed path; it is not a ceiling on future losses or a proprietary account-rule definition.

## Hypothetical example

An equity series reaches $12,000 and then falls to $9,000, with no larger peak-to-later-trough decline in the selected history. Maximum drawdown is $3,000, or 25% of $12,000. Recovering from $9,000 to $12,000 requires a 33.33% gain.

## Practical use

Report the sample and equity convention alongside the number. Do not substitute this generic measure for a broker or account provider's specific loss-limit rules.

## Related terms

Drawdown; Risk of Ruin; Position Sizing; Equity Curve; Recovery Factor

## Research revision and evidence

Access/revision date: November 7, 2026 (Eastern Time). Prepared by DATA-BOT as research drafting, not independent review. Status remains Draft; copy review and independent factual clearance are pending.

Opened source: [PerformanceAnalytics maxDrawdown documentation, author Peter Carl (CRAN documentation mirror)](https://rdrr.io/cran/PerformanceAnalytics/man/maxDrawdown.html).

Short supporting passage: "Drawdowns are measured as a percentage of that maximum cumulative return, in effect, measured from peak equity.".

Scope and limitations: Original software documentation reproduced on a third-party mirror; no claim of opening the cited Bacon book. Deposits/withdrawals and sampling choices require a specified equity construction. No prop-firm rules asserted.

No actual market sample, verification outcome, publication date or performance claim is supplied by these hypothetical examples. Source access date is not a publication date.

## Prior review context retained

2026-11-07 Architect fact-check: HOLD. The CME Trade and Risk Management course overview does not define maximum drawdown. Example math checks out (12,000 to 9,000 = 25%). Needs an authoritative source; also remove the prop-firm sentence or source it.

Prior source URL: [https://www.cmegroup.com/education/courses/trade-and-risk-management.html](https://www.cmegroup.com/education/courses/trade-and-risk-management.html). Pre-revision snapshot retained in the local batch handoff; prior HOLD has not been independently cleared.
