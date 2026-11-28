---
title: "Market Statistic"
notion_id: "4090ab4c572381ad9099d9769af955ed"
---

# Market Statistic

`class MarketStatistic extends Knowledge` — a practical, evidence-based library of how markets behave and how often events occur. Instances: Market Behavior & Statistics. Not a glossary, strategy collection or trivia list.

**The question for every entry: what precisely happens, how often, under what conditions, and when is that useful?**

## Attributes: every record

- **Event definition:** precise and testable.
- **Result:** percentage, average, median, distribution or range, clearly labeled.
- **Market:** exact instrument or universe.
- **Session / timeframe:** time zone, regular or extended hours, window.
- **Sample / period:** start and end, exclusions, frequency.
- **Observations (N).**
- **Source:** direct link or reproducible calculation.
- **Calculation method:** formula, filters, missing data.
- **Conditional factors:** VIX regime, gap direction and size, overnight trend, weekday, opening location, volatility regime.
- **Caveats:** limits, survivorship or selection bias, structural breaks, descriptive or predictive.
- **Verification.**

If a field is unavailable, state it is unknown. Use the structured fields in Database rather than one notes field. Fill them only when the source or an actual calculation supports it. Never reverse-engineer a precise value from vague prose.

**Research class is routing, not evidence quality:** Probability / frequency, Conditional behavior, Return anomaly, Volume / liquidity, Market structure, Macro / fundamental, Historical event, General market fact.

## Attributes: coverage

Intraday gets the most practical emphasis; do not force equal coverage. Intraday: opening behavior, opening range, session highs and lows, overnight inventory, VWAP interaction, volume distribution, volatility, liquidity tests, trend vs rotation, time-of-day. Daily: when highs and lows form, prior-day interactions, gaps, range expansion, close location, follow-through. Weekly: range development, Monday behavior, weekdays, gaps, prior-week levels. Monthly and quarterly: calendar effects, range development, options expiration where measurable, volatility cycles. Long-term: return and drawdown distributions, regimes, correlations, participation, structural change.

**Instruments.** Primary: ES / S&P 500 and NQ / Nasdaq-100 futures. Proxies when the data uses them: SPY, QQQ. Context: US indices, volatility products, participation.

## Invariants

- **Instrument firewall.** CME ES and NQ futures, SPX cash, SPY and QQQ, Cboe-listed options, single stocks and consolidated equity statistics are separate datasets. No proxy silently substitutes. ES or NQ intraday claims need CME futures data or a clearly scoped futures study.
- **A probability is publishable only when:** numerator and denominator with the eligible universe are defined; exact instrument, session, time zone and timeframe; sample dates, exclusions and N; outcome precise, including ties, overlaps and partial sessions; calculation and data source retained; unconditional compared with conditioned, without data-mining arbitrary splits; subperiod and out-of-sample stability checked; frequency, predictive relationship and net tradable expectancy separated. Hold anything incomplete, stale or irreproducible.
- **Separate states.** Verified at source is not reproduced. Source audit status, Verification and Reproduction status are independent. Reproduction stays Not attempted until independently calculated from raw data. Blank means not assessed, never passed. A repository route or source family is a hint, not verification. Never promote one state from another.
- Research questions are not statistics; never enter illustrative percentages as facts.
- A large sample does not make a statistic useful. Significance does not make an edge.
- Do not mass-delete legacy records. Mark weak ones context-only or needing replication; promote only those meeting this standard.

## Methods: research()

1. Define the event before collecting data.
2. Choose the correct instrument, session and timeframe.
3. Prefer primary market data, official exchange data, peer-reviewed research.
4. Record sample period and N.
5. Reproduce when raw data is available.
6. Compare unconditional with relevant conditional subsets.
7. Check stability across subperiods and regimes.
8. Separate in-sample discovery from out-of-sample validation.
9. Label published findings, independent calculations and unverified claims distinctly.
10. Remove or downgrade what cannot be reproduced or is ambiguous.

**Usefulness test.** Keep a statistic if it answers: what is normal here? what is more or less likely now? what should I expect at this time or level? does this change the odds of continuation, reversal, expansion or failure? does the evidence support a rule or merely describe? Avoid trivia, redundancy and unsupported social-media claims.

**Priorities.** (1) Time-of-day distribution of ES and NQ highs and lows. (2) Opening range breakouts and failures. (3) Overnight range, gap and inventory effects. (4) Prior-day and overnight high and low interaction. (5) VWAP reclaim, rejection, revisit. (6) Intraday volume and realized volatility. (7) Trend, range and reversal day frequency with explicit definitions. (8) Behavior across VIX and realized-volatility regimes. (9) Daily and weekly range distributions and level-taking. (10) Longer-horizon seasonality, return, drawdown and volatility. Rank by relevance to decisions, not ease.

Example questions, not findings: how often does the opening range break and hold vs fail, and does that change with VIX, overnight direction, gap size or opening location? How often is the session high or low set by a given time? How often does price revisit VWAP after opening displacement?

**Update discipline.** Keep source and method on the record. Update Checked when revalidated. Record methodology or sample changes. Recheck when structure, hours, tick size or methods change. Do not refresh merely to look current.

## Methods: audit()

Work the queue in bounded batches: Source Audit Queue view in the database, or filter Source audit status = blank or Not assessed on the live schema. Open the source; match exact claim, instrument, dates, units, denominator and scope. Use [[Source Directory]]. No bulk promotion. Unsupported probabilities are not published; route uncertainty to research and fact-check and record the limit. Open audit work, counts and batch notes: [[Authoritative-source audit 260 market statistics|Authoritative-source audit]].
