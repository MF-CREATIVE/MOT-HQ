---
title: "TWAP (Time-Weighted Average Price)"
type: "05 Glossary"
Category: "Execution"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Last touched by: "Architect"
Level: "Core"
Owner: "Fact-Checker"
Page type: "Own page"
Related terms: "VWAP; Benchmark; Market Order; Slippage; Execution"
Short definition: "A time-weighted price benchmark, or an execution approach that schedules an order across a defined time window."
Slug: "twap"
Source: "https://docs.kraken.com/exchange/guides/algo-trading/twap"
Status: "Published"
notion_id: "4080ab4c572381c0be2ed1b61b2cb22a"
---

# TWAP (Time-Weighted Average Price)

## Explanation

TWAP stands for time-weighted average price. As a benchmark, its calculation must specify the observation window, price input and time weights. For an equally spaced sampling convention, observations receive equal weights; uneven intervals require an explicit treatment of elapsed time. As an execution approach, TWAP generally refers to scheduling parts of a larger order over time, not guaranteeing a benchmark price. A schedule is distinct from actual fills, which can differ in size, timing and price. Kraken documents an execution algorithm for spot pairs, while TradeStation describes a stock route targeting a TWAP benchmark through time-based execution. Neither guarantees the benchmark price or full execution. The sampled-price convention below is an illustration, not a universal platform formula.

## Hypothetical example

A purely hypothetical schedule releases 60 units as six 10-unit child orders at minutes 0, 5, 10, 15, 20 and 25 within a 30-minute window. Six times 10 equals 60. Separately, if a sampled benchmark is explicitly defined as the equal-weight mean of three equally spaced price observations, stipulated inputs of 100, 102 and 104 give (100 + 102 + 104) / 3 = 102. This conditional arithmetic is not a reproduced vendor benchmark or evidence of actual prices or fills. A release schedule does not guarantee execution, and an execution algorithm need not use these fixed slices.

## Practical use

Specify whether TWAP means a benchmark or an execution algorithm, then document the window and implementation. A release schedule does not guarantee fills by the window's end; reproducing a particular benchmark requires its own precise sampling rules.

## Related terms

VWAP; Benchmark; Market Order; Slippage; Execution

## Prior research revision and evidence (v1; see v2 source supplement)

Access/revision date: November 7, 2026 (Eastern Time). Prepared by DATA-BOT as research drafting, not independent review. Status remains Draft; copy review and independent factual clearance are pending.

Legacy source (unverified): [https://www.investopedia.com/terms/t/twap.asp](https://www.investopedia.com/terms/t/twap.asp).

Scope and limitations: Legacy Investopedia URL retained as historical context only. IBKR attempts timed out or returned a generic guide; Binance page returned no readable content. None verifies this candidate wording.

HOLD: authoritative TWAP definition and implementation source unresolved. No benchmark reproduction or execution claim is approved.

No actual market sample, verification outcome, publication date or performance claim is supplied by these hypothetical examples. Source access date is not a publication date.

## Prior review context retained

2026-11-07 Architect fact-check: HOLD. Investopedia source could not be opened during this check; no alternative authoritative TWAP source confirmed. Attach a verified source, then resubmit.

Prior source URL: [https://www.investopedia.com/terms/t/twap.asp](https://www.investopedia.com/terms/t/twap.asp). Pre-revision snapshot retained in the local batch handoff; prior HOLD has not been independently cleared.

## v2 bounded source supplement

Access/revision date: November 7, 2026 (Eastern Time). DATA-BOT source matching and drafting only; not independent review. Prior HOLD text remains historical evidence and is not erased. Status stays Draft; separate factual acceptance and copy review remain required.

Old objection: Investopedia was not opened and no authoritative TWAP alternative was confirmed. New evidence: Kraken original execution documentation and TradeStation original route documentation explicitly explain time-based execution targeting a separate price benchmark. The generic missing-source objection is addressed at research stage.

Opened source: [https://docs.kraken.com/exchange/guides/algo-trading/twap](https://docs.kraken.com/exchange/guides/algo-trading/twap)

Short passage: "Child order sizes and timing vary.".

Opened source: [https://docs.kraken.com/exchange/guides/algo-trading/twap](https://docs.kraken.com/exchange/guides/algo-trading/twap)

Short passage: "TWAP aims for an average price close to the market's time-weighted average price over the window, but it's not guaranteed.".

Opened source: [https://help.tradestation.com/10_00/eng/TradeStationHelp/routes/twap-algo.htm](https://help.tradestation.com/10_00/eng/TradeStationHelp/routes/twap-algo.htm)

Short passage: "A TWAP-ALGO order trades based on time intervals to match the Time Weighted Average Price (TWAP) in a security".

Scope/remaining verification: Kraken describes its spot implementation, not futures; TradeStation describes a stock route. Neither establishes a universal sampled benchmark formula. The futures-sized order schedule is deliberately hypothetical, not a Kraken capability or schedule. The three-price mean is a specified arithmetic illustration only. Any real benchmark reproduction must obtain that benchmark's input, sampling and time-weighting specification; this implementation-specific verification remains open.

No market-performance claim, true original-publication date, independent-verification outcome or publication authorization is inferred. The access date is not a publication date.

## v3 bounded copy/source-scope revision

Access/revision date: November 7, 2026 (Eastern Time). Reopened Kraken covers spot pairs and variable child size/timing; TradeStation documents a stock route, not the hypothetical futures-sized schedule referenced in v2 notes. V3 now uses instrument-neutral units and makes the sampled benchmark explicitly conditional on a stipulated equal-weight, equal-spacing definition. The two illustrations are separate; neither is a vendor implementation, market-data reconstruction or actual fill. Actual benchmark reproduction still requires its own series, timestamps, price-input rule and weighting specification; that gap remains open.

Initial BLOG-BOT v2 feedback has been evaluated; revised copy and source fit require separate independent re-review. All existing factual HOLDs and prior review text are retained verbatim; no HOLD, Draft status or release gate is cleared. Source access is not publication dating.
