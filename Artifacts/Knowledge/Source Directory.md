---
title: "Source Directory"
notion_id: "4090ab4c572381ddbbbada2a28d26eb9"
---

# Source Directory

`class SourceDirectory extends MarketStatistic` — the best authoritative repository for each data family and the limits of what it can prove. A listed repository does not mean any statistic was checked or reproduced. Audit counts: Market Statistic, State.

## Source hierarchy and routing

| Source family | Preferred repository | Best use | Important limits |
| --- | --- | --- | --- |
| CME / exchange-traded futures | [CME DataMine](https://www.cmegroup.com/datamine.html); [CME market-data catalog](https://www.cmegroup.com/market-data/browse-data.html) | ES, NQ, YM and other CME futures: settlements, volume/open interest, time-and-sales, top-of-book, market depth, MBO and packet capture | Detailed historical data may require a paid license. Continuous contracts, roll rules, exchange timestamps, trade corrections and session templates must be documented. Daily bars cannot validate intraday/order-book claims. |
| SEC / US equities market structure | [SEC Market Structure Data Downloads](https://www.sec.gov/data-research/market-structure-data); [SEC Market Structure Analytics / MIDAS](https://www.sec.gov/featured-topics/market-structure-analytics) | US equity and ETP market activity, quote lifetimes, spreads/depth, trade-to-order and cancel-to-trade metrics, exchange-level structure | Equity/ETP data are not ES/NQ futures. The SEC's public datasets have defined coverage and some are historical. MIDAS metrics do not automatically prove directional trading probabilities. |
| Cboe / options and volatility | [Cboe historical options data](https://www.cboe.com/us/options/market_statistics/historical_data/); [Cboe historical equity market volume](https://www.cboe.com/markets/us/equities/market-statistics/historical-market-volume/); [Cboe DataShop](https://datashop.cboe.com/data-products) | Options volume, put/call, open-close summaries, option trades/quotes, VIX values and CFE futures trades/quotes; consolidated US equity venue volume | Cboe convenience statistics carry disclaimers; use licensed detailed data for research-grade reconstruction. Options on futures and non-US markets may be excluded from specific products. VIX index, VIX futures and SPX options are distinct instruments. |
| Federal Reserve / rates and macro | [FRED / ALFRED API](https://fred.stlouisfed.org/docs/api/fred/overview.html); [New York Fed reference rates](https://www.newyorkfed.org/markets/reference-rates); [New York Fed Markets Data APIs](https://markets.newyorkfed.org/static/docs/markets-api.html); [OFR Repo Markets Data Release](https://www.financialresearch.gov/short-term-funding-monitor/datasets/repo/) | Treasury yields, policy rates, inflation/labor and macro time series; EFFR, OBFR, SOFR, TGCR/BGCR; repo rates/volumes | FRED is a distribution platform: retain the original series source, release vintage, units, seasonal adjustment and observation date. Use ALFRED vintages for historical real-time macro tests. SOFR is a repo-based rate, not the federal funds rate. |
| CFTC / derivatives positioning | [CFTC Data](https://www.cftc.gov/data); [CFTC Market Data & Analysis](https://www.cftc.gov/MarketReports/index.htm) | Commitments of Traders, swaps, bank participation, FCM financials and staff market-event research | COT is a weekly Tuesday snapshot released later; it is not intraday positioning or a direct measure of current order flow. Preserve report type, futures-only vs futures-and-options, trader categories and release timestamp. |
| FINRA / retail and broker data | [FINRA data](https://www.finra.org/finra-data); [FINRA Investor Education Foundation](https://www.finrafoundation.org/) | Margin statistics, short interest and investor survey/behavior evidence | Survey samples, definitions and reporting windows matter. FINRA member/broker data are not the entire market. Secondary articles must not replace the underlying FINRA table/report. |
| Other regulator / exchange | [JPX statistics](https://www.jpx.co.jp/english/markets/statistics-equities/index.html); [SEC/CFTC staff reports](https://www.sec.gov/marketstructure); [SEBI research and statistics](https://www.sebi.gov.in/) | Non-US exchange activity, regulatory event studies, market-wide historical incidents and country-specific investor data | Keep country, venue, contract, currency, time zone and market microstructure explicit. Never generalize one market's results to US index futures without testing. |
| Industry / fund data | [ICI Fact Book](https://www.ici.org/research/stats); [S&P DJI SPIVA](https://www.spglobal.com/spdji/en/research-insights/spiva/); [Morningstar research](https://www.morningstar.com/research) | Fund assets/flows, investor behavior, fund performance and persistence | These are primary for their own datasets, but not exchange-level trading feeds. Check survivorship, fee treatment, benchmark selection, share-class handling and report edition. |
| Peer-reviewed / proprietary study | The original journal article, author repository, working paper, or disclosed study dataset | Empirical return anomalies, behavioral finance, academic event studies | A journal paper is primary evidence for its own study, not raw-market truth. Record data vendor, sample, universe, event definitions, code/data availability, revisions and replication status. |

## Matching rules

1. Match the source to the **instrument and measurement**, not merely the broad asset class.
2. ES/NQ intraday behavior requires CME futures data or a clearly disclosed futures study. SPY/QQQ, SPX cash index, Nasdaq Composite, and individual-stock evidence remain separate proxies.
3. Options statistics require the correct underlying, venue/feed, option class, expiry, trade condition, and timestamp. Do not treat options volume as futures order flow.
4. Market-wide US equity volume requires consolidated exchange/TRF coverage; a single exchange's tape is not the entire market.
5. Macro series must retain source, release date, observation period, units, seasonal adjustment and vintage. Historical backtests must avoid revised data leakage.
6. COT positioning must use the correct report family, trader category, contract market, and release timestamp.
7. If a source does not expose raw observations or sufficient methodology, record source verification only; do not mark the result reproduced.
8. When an authoritative repository does not cover the record's instrument or event, record a scope mismatch rather than forcing a proxy.

## Audit states

- **Not assessed:** repository family has not been checked against the claim.
- **Primary source matched:** the selected primary/authoritative source was opened and the stored claim, units, date and scope matched.
- **Primary source unavailable:** the proper source is identified but inaccessible, paywalled, proprietary or not downloadable.
- **Source mismatch:** the source does not support the stored value, date, definition or calculation.
- **Scope mismatch:** source evidence measures a different instrument, venue, universe, geography, session or event.
- **Stale / superseded:** a newer release or corrected source replaces the stored figure.
- **Not applicable:** the item is a conceptual definition or other item for which a data repository is not applicable.

Source audit status is separate from the legacy Verification field and from Reproduction status. Do not infer one from another.

## Minimum audit record

For each record retain:

- Canonical claim and exact source citation.
- Source family and repository route.
- Source audit status and date.
- Exact source table, file, series ID, dataset name or DOI.
- Instrument/universe, venue, session/timezone and timestamp convention.
- Units, denominator, sample dates, N and calculation method where applicable.
- Source release/vintage and any revisions.
- Reproduction artifact and status, if actually attempted.
- Explicit mismatch, access, scope and transferability limitations.

Existing records stay **Not assessed** until the primary source has been opened and checked. A family assignment is a retrieval hint only.
