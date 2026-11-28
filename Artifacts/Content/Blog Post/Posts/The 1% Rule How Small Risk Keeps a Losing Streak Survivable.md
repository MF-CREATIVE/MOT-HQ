---
title: "The 1% Rule: How Small Risk Keeps a Losing Streak Survivable"
type: "Posts"
Affiliate links: false
Categories: "Position Sizing"
Last edited: "2026-11-12T07:23"
Live URL: "https://mindoverticks.com/posts/one-percent-rule/"
Primary category: "Position Sizing"
Site category: "Risk Management"
Slug: "one-percent-rule"
Spot-check: false
Status: "Published"
notion_id: "4110ab4c5723814ebf97ca3809fedec3"
---

# The 1% Rule: How Small Risk Keeps a Losing Streak Survivable

## Sources & claims

Revision of 2026-11-08 (full rebuild; staged/`one-percent-rule.md`). Writer filled columns 1 to 4; Verified is for the fact-checker. All sources opened 2026-11-08.

| # | Claim or key fact as written | Source: title, publisher, link, accessed | Passage that supports it | Verified |
| --- | --- | --- | --- | --- |
| 1 | Kelly approach chooses the bet that maximizes the expected logarithm of wealth | Thorp, The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market (1997, 10th Intl Conf. on Gambling and Risk Taking), [https://sites.oxy.edu/lengyel/M330/thorp/paper.htm](https://sites.oxy.edu/lengyel/M330/thorp/paper.htm), 2026-11-08 | Abstract: "which is to maximize the expected value of the logarithm of wealth" |  |
| 2 | Kelly's paper dates to 1956, Bell Labs | Kelly, A New Interpretation of Information Rate, Nokia Bell Labs publication record, [https://www.nokia.com/bell-labs/publications-and-media/publications/a-new-interpretation-of-information-rate/](https://www.nokia.com/bell-labs/publications-and-media/publications/a-new-interpretation-of-information-rate/), 2026-11-08 | Bell Labs publications page lists the paper dated "01 July 1956" |  |
| 3 | Fixed-fraction bettor never risks ruin in theory | MacLean, Thorp, Ziemba, Good and bad properties of the Kelly criterion (2010), [https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf), 2026-11-08 | "The ElogX bettor never risks ruin"; i.i.d. myopic policy gives "fixed fraction betting" |  |
| 4 | Betting above Kelly adds risk and lowers growth; at twice Kelly growth falls to zero above the risk-free rate | Same as 3 | "it never pays to bet more than the Kelly strategy because then risk increases (lower security) and growth decreases"; "the growth rate becomes zero plus the risk free rate when one bets exactly twice the Kelly wager" |  |
| 5 | Fractional Kelly trades growth for security | Same as 3 | "If you wish to have higher security by trading it off for lower growth, then use ... fractional Kelly strategy" |  |
| 6 | Stop order becomes a market order at the stop price; fill can differ in a fast-moving market | SEC [Investor.gov](http://Investor.gov), Stop Order, [https://www.investor.gov/introduction-investing/investing-basics/glossary/stop-order](https://www.investor.gov/introduction-investing/investing-basics/glossary/stop-order), 2026-11-08 | "When the specified price is reached, your stop order becomes a market order... the price at which your trade is executed may differ from the stop price, especially in a fast-moving market" |  |
| 7 | Futures: losses may exceed initial margin deposit; trader must cover them | CFTC, Understand Your Contractual Obligations, [https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/understandcontractobligations.html](https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/understandcontractobligations.html), 2026-11-08 | "the leveraged nature of transactions can result in significant losses or gains, and losses may exceed the initial margin deposit. If so, the individual is responsible for covering those losses" |  |
| 8 | Margin: can lose more than deposited; firm can sell without contacting you | FINRA Rule 2264, [https://www.finra.org/rules-guidance/rulebooks/finra-rules/2264](https://www.finra.org/rules-guidance/rulebooks/finra-rules/2264), 2026-11-08 | "You can lose more funds than you deposit in the margin account." "The firm can sell your securities or other assets without contacting you." |  |
| 9 | Break-even effect: after prior losses, a chance to break even is especially attractive; real-money experiments | Thaler and Johnson (1990), Management Science 36(6) 643-660, EconPapers record [https://econpapers.repec.org/RePEc](https://econpapers.repec.org/RePEc):inm:ormnsc:v:36:y:1990:i:6:p:643-660, 2026-11-08 | Abstract: "data from real money experiments supporting ... 'break-even effects' (in the presence of prior losses, outcomes which offer a chance to break even are especially attractive)" |  |
| 10 | TradingView tool inputs (Account Size, Risk as % or absolute, Entry Price, Stop Level, Leverage); quantity = min(risk qty, leverage qty) | TradingView help: How to use long and short position drawing tools, [https://www.tradingview.com/support/solutions/43000475660-how-to-use-long-and-short-position-drawing-tools/](https://www.tradingview.com/support/solutions/43000475660-how-to-use-long-and-short-position-drawing-tools/) and Long position drawing tool [https://www.tradingview.com/support/solutions/43000517002-long-position-drawing-tool/](https://www.tradingview.com/support/solutions/43000517002-long-position-drawing-tool/), 2026-11-08 | "enter your initial account size... and the risk amount either in absolute numbers or as a % of your account size"; "Qty = min(QtyRisk, QtyLvg)"; inputs list incl. Stop Level, Leverage |  |
| 11 | Tharp book has chapters on position sizing, protecting capital, R multiples | McGraw Hill catalog, [https://www.mheducation.com/highered/mhp/product/trade-your-way-financial-freedom.html](https://www.mheducation.com/highered/mhp/product/trade-your-way-financial-freedom.html), 2026-11-08 | ToC: "12. Protecting Your Capital", "8. New: Using R Multiples", "15. Position Sizing" |  |
| 12 | Hypothetical math: $10,000 at 1% = $100; ($50 − $48) → 50 shares; ten 1% losses leave $9,043.82 (≈90%), ten 10% losses $3,486.78 (≈35%); gains to recover +10.57% and +186.80%; $46 open → 50 × $4 = $200 = 2%; fixed $100 × 10 = $9,000 (falls faster than percent) | Computed in Python 2026-11-08 | balance = 10000 × (1 − r)^10; gain = 10000/balance − 1 |  |
| 13 | No single documented origin for the 1% figure | Writer's search found none; an absence claim. Reviewer: judge wording | — |  |

Notes: revenue methods (2): Amazon Associates book (Tharp, Library Sources row approved to link, tag mindovertic0e-20, disclosure + Associates statement adjacent) and a TradingView tool tip with a plain, non-affiliate link (TradingView Partner Program is held per Monetization; the old aff_id link was removed). Charts are inline SVG drawn from row 12, colors validated with the dataviz script (blue/red pass; green used as a status color). Correlation and contract-size points are mechanism reasoning, no statistic.
