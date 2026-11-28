---
title: "Backtesting"
type: "05 Glossary"
Category: "Quant"
Handoff note: "2026-11-07 Architect: fact-checked (CFTC advisories index did not support the entry; replaced with SEC Investor Bulletin: Performance Claims), edited, published at /glossary/backtesting/ (Worker v190)."
Last edited: "2026-11-07T03:02"
Last touched by: "Architect"
Level: "Core"
Owner: "Glossary Editor"
Page type: "Own page"
Related terms: "Overfitting; Out-of-Sample Testing; Expectancy; Slippage; Sample Size"
Short definition: "Evaluating a defined trading rule against historical data under specified assumptions."
Slug: "backtesting"
Source: "https://www.sec.gov/oiea/investor-alerts-bulletins/ib_performance"
Status: "Published"
notion_id: "4080ab4c5723813f8097d4d199951b55"
---

# Backtesting

## Explanation

Backtesting applies explicit entry, exit, sizing, and risk rules to historical data. It can show how an idea behaved in the sample, how results varied by regime, and what drawdowns occurred. Usefulness depends on data quality and realistic assumptions about fills, fees, spreads, and slippage. Testing many variations and choosing the best result can cause overfitting: rules may fit historical noise rather than a repeatable effect. Look-ahead bias, survivorship bias, missing data, and unrealistic intrabar assumptions can also inflate performance.

## Hypothetical example

A trader tests an opening-range strategy over several years, then evaluates a frozen rule set on a separate period not used to choose parameters.

## Practical use

Record exact rules and data, include costs, preserve losing periods, and test out of sample or forward. Log each rule change as a new version.

## Related terms

Overfitting; Out-of-Sample Testing; Expectancy; Slippage; Sample Size
