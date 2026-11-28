---
title: "Trading Expectancy"
type: "05 Glossary"
Category: "Quant"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected; source link replaced. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Last touched by: "Architect"
Level: "Core"
Owner: "Fact-Checker"
Page type: "Own page"
Related terms: "Win Rate; Average Win; Average Loss; Risk–Reward Ratio; Backtesting"
Short definition: "The average gain or loss per trade, calculated from a record of past trades."
Slug: "trading-expectancy"
Source: "https://www.schwab.com/learn/story/5-elements-smart-trade-plan"
Status: "Published"
notion_id: "4080ab4c5723812b954ce7c6ec5a6133"
---

# Trading Expectancy

## Explanation

Trading expectancy is the average trade outcome implied by a specified probability model or estimated from a defined trade sample. The mathematical basis is expected value: possible outcomes weighted by their probabilities. With only wins and losses, it is win probability times average win minus loss probability times average loss magnitude. Treat breakevens explicitly rather than forcing every trade into a win or loss. Use consistent units and include costs, or clearly label them as excluded. Historical frequencies estimate probabilities; they do not establish future probabilities. Report the instrument, sample period and trade count when using real data. This glossary example is arithmetic, not a tested strategy or a forecast.

## Hypothetical example

A hypothetical 100-trade sample contains 40 wins averaging $300 and 60 losses averaging $100, with no breakevens. Total winning gains are $12,000 and total losses are $6,000, leaving $6,000, or $60 per trade, excluding trading costs. Equivalently, 0.40 x $300 - 0.60 x $100 = $60.

## Practical use

Use complete trade records and state sample size, costs and uncertainty. A historical sample average is not a promise of future results.

## Related terms

Win Rate; Average Win; Average Loss; Risk–Reward Ratio; Backtesting

## Research revision and evidence

Access/revision date: November 7, 2026 (Eastern Time). Prepared by DATA-BOT as research drafting, not independent review. Status remains Draft; copy review and independent factual clearance are pending.

Opened source: [Marco Taboga, Expected value, Statlect (author's probability textbook appendix)](https://www.statlect.com/fundamentals-of-probability/expected-value).

Short supporting passage: "The expected value is a weighted average of the possible realizations of the random variable".

Scope and limitations: Supports the general expected-value principle, not a trading edge or observed market frequencies. The trading formula is the two-outcome specialization, with losses entered as negative values. Sample inputs are hypothetical.

No actual market sample, verification outcome, publication date or performance claim is supplied by these hypothetical examples. Source access date is not a publication date.

## Prior review context retained

2026-11-07 Architect fact-check: HOLD. The CME course overview does not define expectancy. Example math checks out ((0.40 x 300) - (0.60 x 100) = 60). Needs an authoritative source, then resubmit.

Prior source URL: [https://www.cmegroup.com/education/courses/trade-and-risk-management.html](https://www.cmegroup.com/education/courses/trade-and-risk-management.html). Pre-revision snapshot retained in the local batch handoff; prior HOLD has not been independently cleared.

## v2 copy correction note

Revision date: November 7, 2026 (Eastern Time). Applied evaluated BLOG-BOT wording suggestions only; source evidence, prior factual HOLD, Draft status and independent-review requirements are unchanged.
