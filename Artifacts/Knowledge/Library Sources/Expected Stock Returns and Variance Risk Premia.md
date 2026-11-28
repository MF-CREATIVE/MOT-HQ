---
title: "Expected Stock Returns and Variance Risk Premia"
type: "Library Sources"
Approved to link: false
"Author / Publisher": "Tim Bollerslev, George Tauchen, Hao Zhou"
Citation count: "0"
Domain: "Trading & Markets"
Evidence states: "Source match: Not assessed; Data validation: Not assessed; Reproduction: Not assessed; Review: Not assessed"
Freshness flag: "No scheduled recheck - not proof of freshness"
Handoff note: "MOT-K250-P117 | K250-2026-11-06 | Bibliography/primary abstract extract checked. Direct open unavailable; linked primary record found in search. Scope annotation; full-text review and independent replication not performed."
Last checked: "2026-11-06"
Last edited: "2026-11-17T04:15"
Last touched by: "MOT"
Link: "https://doi.org/10.1093/RFS/HHP008"
No Amazon listing: false
Owner: "MOT"
Queue priority: "3"
Re-check: "Never"
Status: "Notes drafted"
Topic: "Options & Volatility"
Type: "Paper"
"Why it's here": "Compare implied and realized variance in return forecasting."
notion_id: "4100ab4c57238109aeecd5071b4a5406"
---

# Expected Stock Returns and Variance Risk Premia

## Reference

Tim Bollerslev, George Tauchen, Hao Zhou (2009). *Expected Stock Returns and Variance Risk Premia*. [Primary paper, publisher or author record](https://doi.org/10.1093/RFS/HHP008).

## Why it is useful

Compare implied and realized variance in return forecasting.

## How MOT can use it

Develop an original explanation of the stated research question, then inspect the linked version's methods and tables before quoting quantitative results. This note is a reading guide, not evidence that a strategy works today.

## Limitations and review state

Distinguish physical and risk-neutral probabilities; sampling, jumps, transaction costs and model risk matter.

Bibliographic/abstract-level annotation checked November 6, 2026. Direct page access was unavailable; primary bibliographic/abstract material was retrieved through search. Full-text review and independent reproduction were not completed. The reference year identifies the published study; a linked repository may host an earlier working-paper version. Match the exact version before citing tables or numerical claims.

Batch ID: MOT-K250-P117. Work order: [[Add 250 curated knowledge entries — 2026-11-06]].

[2026-11-17 DATA-BOT full-text method note; original properties unchanged] Full text read 2026-11-17: Review of Financial Studies 22(11), 2009, pp. 4463-4492 (doi:10.1093/rfs/hhp008, Crossref record checked; read from an author-hosted copy, internal provenance only, not a reader link: [https://public.econ.duke.edu/~boller/Published_Papers/rfs_09.pdf](https://public.econ.duke.edu/~boller/Published_Papers/rfs_09.pdf)). Version warning: the Federal Reserve FEDS 2007-11 paper with the same title ([https://www.federalreserve.gov/pubs/feds/2007/200711/200711pap.pdf](https://www.federalreserve.gov/pubs/feds/2007/200711/200711pap.pdf), opened 2026-11-17) is an earlier two-author version (Bollerslev and Zhou, dated December 2006, sample 1990-2005) whose abstract claims "more than fifteen percent" of quarterly return variation; the published paper reports an adjusted R^2 of 6.82% at the quarterly horizon for 1990-2007. Do not quote working-paper figures as the published result. Method: S&P 500, monthly data, January 1990 to December 2007. Variance risk premium = IV - RV, where IV is the squared "new" model-free VIX and RV is the sum of 78 five-minute squared intraday returns per day plus the close-to-open overnight return over the past month (about 22 x 78 = 1,716 returns); both are known at month end. Sample means: IV 33.23, RV 14.93, premium 18.30 (annualized percent squared); the premium is "almost always positive" and has first-order autocorrelation 0.49, versus 0.94-0.99 for P/E, P/D, CAY and the other predictors. Results (in-sample regressions of S&P 500 log excess returns over the 3-month T-bill on the lagged premium, overlapping monthly observations, Hodrick 1992 t-statistics): 1 month slope 0.39 (t 1.76), adjusted R^2 1.07%; 3 months 0.47 (t 2.86), 6.82%; 6 months 0.30 (t 2.15), 5.42%; 12 months 0.12 (t 1.00), 1.23%; 24 months 0.01 (t 0.11), -0.50%. IV or RV alone is not significant. With older measures (at-the-money Black-Scholes IV and daily-return RV) the quarterly R^2 falls to 2.16% (t 1.72), so the authors call the model-free measures "crucial". A forward-looking version using an HAR-RV forecast gives t 2.27 and R^2 4.27%, and the authors note look-ahead bias because the HAR model was fitted on the full sample. The paper reports no out-of-sample forecast test, no trading strategy and no transaction costs. Independent re-test: Bekaert and Hoerova, "The VIX, the Variance Premium and Stock Market Volatility", ECB Working Paper 1675, May 2014 ([https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1675.pdf](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1675.pdf), opened 2026-11-17; journal version not checked). They say the BTZ measure treats the conditional variance as a martingale, an assumption "not supported by the data". On data through September 2010 the BTZ-style quarterly R^2 rises from 7% to 13%, so the 2008 crisis strengthens it, but with their preferred variance forecasts the premium is significant only at longer horizons, with R^2 of about 2 to 4.5%. They conclude BTZ "exaggerate the predictive power" while the premium "remains a reliable predictor". Teaching implications: this is an in-sample association over one 18-year sample with overlapping returns, and its size depends on how expected variance is measured; it is not evidence of a current trading edge. The existing Limitations line (physical vs risk-neutral probabilities) does apply here: IV is a risk-neutral expectation and RV is realized variation. Not independently reproduced; not reviewed. Research finding, not a trading signal.
