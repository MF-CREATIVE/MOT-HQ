---
title: "The Extreme Value Method for Estimating the Variance of the Rate of Return"
type: "Library Sources"
Approved to link: false
"Author / Publisher": "Michael Parkinson"
Citation count: "0"
Domain: "Trading & Markets"
Evidence states: "Source match: Not assessed; Data validation: Not assessed; Reproduction: Not assessed; Review: Not assessed"
Freshness flag: "No scheduled recheck - not proof of freshness"
Handoff note: "MOT-K250-P119 | K250-2026-11-06 | Bibliography/primary abstract extract checked. Primary landing page or paper opened. Scope annotation; full-text review and independent replication not performed."
Last checked: "2026-11-06"
Last edited: "2026-11-16T04:18"
Last touched by: "MOT"
Link: "https://doi.org/10.1086/296071"
No Amazon listing: false
Owner: "MOT"
Queue priority: "3"
Re-check: "Never"
Status: "Notes drafted"
Topic: "Options & Volatility"
Type: "Paper"
"Why it's here": "Use high-low information in volatility estimation."
notion_id: "4100ab4c57238101a160edc3f211233c"
---

# The Extreme Value Method for Estimating the Variance of the Rate of Return

## Reference

Michael Parkinson (1980). *The Extreme Value Method for Estimating the Variance of the Rate of Return*. [Primary paper, publisher or author record](https://doi.org/10.1086/296071).

## Why it is useful

Use high-low information in volatility estimation.

## How MOT can use it

Develop an original explanation of the stated research question, then inspect the linked version's methods and tables before quoting quantitative results. This note is a reading guide, not evidence that a strategy works today.

## Limitations and review state

Distinguish physical and risk-neutral probabilities; sampling, jumps, transaction costs and model risk matter.

Bibliographic/abstract-level annotation checked November 6, 2026. The primary landing page or paper was opened. Full-text review and independent reproduction were not completed. The reference year identifies the published study; a linked repository may host an earlier working-paper version. Match the exact version before citing tables or numerical claims.

Batch ID: MOT-K250-P119. Work order: [[Add 250 curated knowledge entries — 2026-11-06]].

[2026-11-16 DATA-BOT full-text method note; original properties unchanged] Full text read 2026-11-16 (Journal of Business 53(1), Jan 1980, pp. 61-65; DOI [https://doi.org/10.1086/296071](https://doi.org/10.1086/296071) resolves to JSTOR 2352357; read from a publicly posted copy, rights unknown, internal provenance only, not a reader link: [https://repec.udesa.edu.ar/pub/Finanzas/Journals/Journal%20of%20Business/1980/Issue%201/4586153.pdf](https://repec.udesa.edu.ar/pub/Finanzas/Journals/Journal%20of%20Business/1980/Issue%201/4586153.pdf)). Estimator: for n periods with high H and low L, l = ln(H/L) and the variance estimate is (0.361/n) times the sum of l squared, where 0.361 is about 1/(4 ln 2), from E[l^2] = (4 ln 2)Dt. Stated assumptions: ln(price) follows a continuous random walk, and the close-to-close comparison assumes a zero mean return. Stated result: matching accuracy needs about 5 times as many close-to-close observations (Nx = 5Nl), i.e. "about 80% less data" with the range; the paper calls it about 2.5 to 5 times better depending on the measure. Model check it offers: E[l^2] should be about 1.09 (E[l])^2. Its only validation is a simulation (100 random walks of 10,000 uniform steps, theoretical D 833; close-to-close 813 +/- 116 vs range 795 +/- 51); the paper reports no test on actual stock prices. Corroboration and limits from Garman and Klass, "On the Estimation of Security Price Volatilities from Historical Data", same issue pp. 67-78 (doi:10.1086/296072 not opened; same posted-copy archive, file 4586355.pdf, read 2026-11-16): they restate the estimator as (u - d)^2 / (4 ln 2) on log high and low with relative efficiency about 5.2 vs close-to-close, cite it as Parkinson (1976), an earlier version, and note it assumes trading is open through the whole interval (no overnight closed period) and does not treat drift. With a finite number of trades the observed range understates the true one: in their simulation (true variance 1, trades spread uniformly) the expected value of this estimator is 0.55 with 5 transactions, 0.74 with 20, 0.86 with 100 and 0.92 with 500; they suggest dividing by those factors. Teaching implications: a daily high-low Parkinson figure leaves out overnight gaps, reads low on thinly traded bars, assumes no drift, and is broken by price jumps; the efficiency gain holds under the model and is not evidence of better volatility forecasts or a trading edge. Flag on existing text (left unchanged): the "physical vs risk-neutral probabilities" line under Limitations is a generic caveat and does not describe this paper; its specific limits are the ones above. Not independently reproduced; not reviewed. Volatility measurement method, not a trading signal.
