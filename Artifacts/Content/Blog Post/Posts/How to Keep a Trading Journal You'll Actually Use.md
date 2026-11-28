---
title: "How to Keep a Trading Journal You'll Actually Use"
type: "Posts"
Affiliate links: false
Categories: "Behavioral Biases, Journaling & Review"
Format: "Explainer"
Handoff note: "DEPLOYED/LIVE ~1:02 AM EDT 2026-11-01 (Runner curl 200; og PNG d45a13020750d16f, cover webp 6d3a2d3410b49d75, in-post 74ccf2fc6c25e2a5 verified). Gauge PASS; CF 6598188090dc4aaeb83d169614fee994 Worker v38 (mot-footer-xlink) [corrected 1:03 AM; rollback deploy-v37-header.js]. Tips 0. Local draft: /workspace/org/v2/mvp/blog-redesign/second-post-trading-journal/http://trading-journal-DRAFT-content-engine.md"
Last edited: "2026-11-12T07:23"
Level: "Basics"
Live URL: "https://mindoverticks.com/posts/trading-journal/"
Monetization decision: "Affiliate link included"
Monetization rationale: "Book deepens the topic; Tips 0 (cadence + no repeat TradingView after 1% Rule)."
Notes: "Pairs with a free, ungated Trading Journal template download (NOT built; draft uses inline 6-field table). Tips 0. Knowing When to Trade = rejected runner-up, not live."
Pillar: "Trading Psychology"
Primary category: "Journaling & Review"
Primary keyword: "trading journal"
Priority: "Next"
Publish date: "2026-11-01"
"Revenue methods (1-3)": "1: Amazon Associates book (Steenbarger, The Daily Trading Coach, ASIN 0470398566)"
Search intent: "How-to"
Site category: "Trading Performance"
Slug: "/posts/trading-journal/"
Spot-check: false
Status: "Published"
Takeaway: "The best journal is short enough to fill in on a bad day and structured enough to show patterns."
Work orders:
  - "[[Reconcile the ten live website posts with the Notion Posts database]]"
notion_id: "4070ab4c572381cd99a1e1c25f812eed"
---

# How to Keep a Trading Journal You'll Actually Use

## Subject-and-audience editorial revision

Revision author: ChatGPT. Full revised manuscript: [[Trading Journal — editorial revision]]. Assessment and source checks: [[Existing articles — subject and audience editorial review — 2026-11-04]].

Status: staged revision, not deployed. Existing Published status describes the current live version. Independent fact-check and managing-editor sign-off are not recorded for this revision. GrokBot was not involved.

## Sources & claims

Full rebuild 2026-11-08 (writer fork; staged file staged/`trading-journal.md`, not live). Verified column left blank for the independent fact-checker. All sources opened 2026-11-08.

| # | Claim or key fact as written | Source: title, publisher, link, accessed | Passage that supports it | Verified |
| --- | --- | --- | --- | --- |
| 1 | Fischhoff (1975): people told the outcome rated it more likely and were largely unaware outcome knowledge changed their view | Fischhoff, Hindsight ≠ foresight, JEP:HPP 1(3) 288–299, [MIT-hosted PDF](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Fischhoff_1975_Hindsight_is_not_equal_to_foresight.pdf), 2026-11-08 | "receipt of such outcome knowledge was found to increase the postdicted likelihood of reported events… Judges were, however, largely unaware of the effect that outcome knowledge had on their perceptions" |  |
| 2 | Baron & Hershey (1988): people rated the same decision better thought out when it ended well, though they said outcomes shouldn't count | Baron & Hershey, Outcome bias in decision evaluation, JPSP 54(4) 569–579, [APA PsycNet record](https://psycnet.apa.org/record/1988-20051-001), 2026-11-08 | "Subjects rated the thinking as better… when the outcome was favorable… Although subjects who were asked felt that they should not consider outcomes… they did so." |  |
| 3 | 138 experiments: prompting progress monitoring helped goal attainment; larger when physically recorded or reported; none on trading | Harkin et al. 2016, Psychological Bulletin, [PubMed 26479070](https://pubmed.ncbi.nlm.nih.gov/26479070/), 2026-11-08 (also confirmed via Firecrawl research index) | "138 studies (N = 19,951)… promoted goal attainment (d+ = 0.40)… larger effects… when the outcomes were reported or made public, and when the information was physically recorded" | "None on trading" is writer's reading of scope |
| 4 | Gollwitzer & Sheeran: 94 tests of if-then plans, medium-to-large effect on reaching the goal | Gollwitzer & Sheeran 2006, Adv. Exp. Soc. Psych. 38, 69–119, [Konstanz repository](https://kops.uni-konstanz.de/entities/publication/2e749bfb-8533-437c-8203-7e788c910c5f), 2026-11-08 | "Findings from 94 independent tests showed that implementation intentions had a positive effect of medium-to-large magnitude (d= .65) on goal attainment" |  |
| 5 | Kluger & DeNisi: feedback improved performance on average, worsened it in over a third of cases; less effective as attention moves toward the self; moderators poorly understood | Kluger & DeNisi 1996, Psych. Bulletin 119(2) 254–284, [HUJI record](https://cris.huji.ac.il/en/publications/the-effects-of-feedback-interventions-on-performance-a-historical/), 2026-11-08 | "FIs improved performance on average (d =.41) but that over 1/3 of the FIs decreased performance… FI effectiveness decreases as attention moves up the hierarchy closer to the self… still poorly understood" |  |
| 6 | Barber & Odean: 66,465 households, 1991–1996; most active traders 11.4%/yr after costs vs market 17.9%; little difference before costs | Barber & Odean 2000, JF 55(2) 773–806, [Berkeley PDF](https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/Individual_Investor_Performance_Final.pdf), 2026-11-08 | Abstract: "66,465 households… those that trade most earn an annual return of 11.4 percent, while the market returns 17.9 percent"; intro: "very little difference in the gross performance of households that trade frequently… and those that trade infrequently" |  |
| 7 | Standard error shrinks with √n, so four times the trades halves the wobble | Illowsky & Dean, Statistics ch. 7 key terms, [OpenStax](https://openstax.org/books/statistics/pages/7-key-terms), 2026-11-08 | "the standard deviation of the distribution of the sample means, σ/√n, is called the standard error of the mean"; 1/√4 = 0.5 computed in code |  |
| 8 | Hypothetical week: total −0.5R; followed 6 trades +2.7R, won half, avg win 1.9× avg loss; broken 4 trades −3.2R | Own calculation, /home/claude/rebuild/tj/calc_`numbers.py` | Trades (R): +2, −1, −1(N), +1.5, −1, −1.6(N), +0.4(N), −1, +2.2, −1(N) |  |
| 9 | The Daily Trading Coach: Wiley 2009, 101 lessons, each a challenge plus a specific suggestion | [Wiley catalog](https://www.wiley.com/en-us/the-daily-trading-coach-101-lessons-for-becoming-your-own-trading-psychologist-p-9780470456675) and [Amazon B08BX6GPB3](https://www.amazon.com/dp/B08BX6GPB3), 2026-11-08 | Wiley: "March 2009… 101 practical lessons"; Amazon: "Each lesson follows the same general format: identifying an everyday challenge… an approach… and a specific suggestion" |  |
| 10 | Library Sources row "The Daily Trading Coach": Approved to link yes, No Amazon listing no; link B08BX6GPB3 (audiobook ASIN) | Library Sources (Notion) | Queried 2026-11-08 |  |

Notes: revenue method 1 = Amazon book (Daily Trading Coach, Library Sources link; text says the link opens the audiobook edition). Asset: free CSV template at /img/posts/trading-journal-2026/trading-journal-template-v1.csv (QA: served 200, 9 columns, one hypothetical row). Canva template card considered and skipped: the CSV plus the in-post table carry the template; no numbers placed inside images. Scorecard grades journaling-improves-results as Unproven (no trading study found).
