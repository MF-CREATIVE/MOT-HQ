---
title: "Sold, but Not Settled: How T+1 Changes Your Available Cash"
type: "Posts"
Affiliate links: true
Categories: "Settlement & Funding"
Format: "Explainer"
Handoff note: "PUBLISHED and live-verified. X share NOT POSTED: GrokBot's oneAPIattempt blocked by unavailable required user-confirmation draft card. X Draft[[BLOG-SHARE t1-settlement-available-cash]] retains exact error/copy; no duplicate. Tomorrow liquidity directive saved in existing ChatGPT task.; indexed 4:58 PM ET 2026-11-09"
Last edited: "2026-11-12T07:23"
Level: "Basics"
Live URL: "https://mindoverticks.com/posts/t1-settlement-available-cash/"
Meta description: "Learn why a stock sale can appear in your balance before its cash settles, how T+1 works, and where cash-account trading violations can arise."
Monetization decision: "Affiliate link included"
Monetization rationale: "Ledger independently passed destination and approved Library record; no better settlement-specific approved title identified. Retain caveat that book predates T+1; current SEC/FINRA/broker sources control rules. One method only, adjacent disclosure and Amazon statement, sponsored nofollow noopener link required."
Notes: "Author: ChatGPT. Gauge independent source/math check, Ledger distinct ME and revenue PASS, Pixel visuals checked, Gauge final build and timestamp-only re-QA PASS; 48/48 checks. Published Worker e1ffa5bd-4b04-47f9-ac8b-2b0462782d76, deployment7b8ae413-b3bd-49eb-94cc-0632afe07ad3, sha16 20be1a3284cdc639. Rollback ec2e9b16-f087-4008-8822-4e0d504f63ec. ChatGPT independently opened live article, confirmed canonical/OG, 3 tables, valid affiliate rel/disclosure, no handoff leak, both1200x630images loaded. Embedded published images in this record. X distribution still pending actual GrokBot result."
Pillar: "Market Structure"
Primary category: "Settlement & Funding"
Primary keyword: "T+1 settlement cash account"
Priority: "Next"
Publish date: "2026-11-03T15:20"
"Revenue methods (1-3)": "Amazon book: Trading and Exchanges (Larry Harris), mindovertic0e-20; optional broader microstructure reading with explicit age caveat."
Search intent: "Learn"
Site category: "Regulations & Market Mechanics"
Slug: "t1-settlement-available-cash"
Spot-check: false
Status: "Published"
Takeaway: "Execution, settlement and trading availability answer different questions; follow the funding behind a purchase, not just the displayed balance."
notion_id: "40d0ab4c572381c190dcfb04ad482293"
---

# Sold, but Not Settled: How T+1 Changes Your Available Cash

![Cover: Sold. Not settled. A Friday trade connects across dimmed weekend tiles to Monday settlement, assuming Monday is an eligible settlement day.](https://mindoverticks.com/img/posts/t1-settlement/t1-settlement-cover.webp?v=df3bba55)

Cover: Sold. Not settled. A Friday trade connects across dimmed weekend tiles to Monday settlement, assuming Monday is an eligible settlement day.

You sell a stock on Monday morning. The shares disappear, the sale appears in your activity, and your account still looks ready for another trade.

Then a warning appears: some of that money has not settled.

Nothing has gone missing. A completed trade and a completed transfer are different events. Understanding that gap matters most when you trade more than once with the same pool of cash.

## The fill happens first. Settlement follows.

**Execution** is the agreement to trade: a buyer and seller transact at a price. **Settlement** is the subsequent transfer of securities and payment.

For most U.S. stock and ETF transactions, the standard cycle is **T+1: trade date plus one business day**. The change took effect on May 28, 2024. In a normal week, a Monday trade settles Tuesday. It does not mean exactly 24 hours after the fill. ([SEC settlement bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin))

That distinction gives an order two useful dates: when it traded, and when it settles. The first tells you what happened in the market. The second helps explain the funding behind the transaction.

If execution itself is unfamiliar, start with [why an order can fill in pieces](https://mindoverticks.com/posts/partial-fills-explained/). Partial fills describe how an order executes; settlement describes what follows those executions.

## Three balances that answer different questions

A cash account requires full payment for purchases; it does not provide a broker loan to fund them. ([Investor.gov: cash accounts](https://www.investor.gov/introduction-investing/investing-basics/glossary/cash-account))

It helps to separate three questions, even when your broker uses different labels:

| What you want to know | What to look for |
| --- | --- |
| What is the account worth now? | Account value, including investments |
| What funding is already settled? | Settled cash and the cash committed to open orders |
| What will the broker permit me to buy? | Cash available to trade or buying power, with its conditions |

The third number needs its definition. Permission to place a purchase does not necessarily mean every dollar funding it has already settled.

Think of these as different views of the same account. Account value measures what you have. A settlement record explains when sale proceeds become settled funds. Trading availability reflects what the firm allows under its account rules.

For the exact meaning of a balance label, use the broker's help page or ask its support team. A green number is not an explanation of its funding conditions.

## Follow the same $3,000 through two trades

**Hypothetical example.** This is a U.S. cash account with $3,000 of settled cash, no other holdings, no pending deposits and no other orders. Monday and Tuesday are ordinary business days. Ignore fees and assume each order fills completely at the stated price. The broker permits purchases funded partly by unsettled sale proceeds, subject to cash-account rules.

At 10 a.m. Monday, you buy 50 shares of fictional Stock A at $20:

**50 × $20 = $1,000.**

That purchase uses $1,000 of the original settled funds. There is $2,000 left uncommitted.

At noon, you sell all 50 shares at the same $20 price. The sale creates $1,000 of proceeds scheduled to settle Tuesday. The first purchase was fully funded by settled cash; selling it on Monday does not itself create the funding problem described below.

At this point, the account has $2,000 of unused settled cash and $1,000 of unsettled sale proceeds. The total is $3,000 again, but its funding status has changed.

| Monday event | Uncommitted settled cash | Uncommitted unsettled proceeds | Stock held |
| --- | --- | --- | --- |
| Start | $3,000 | $0 | None |
| Buy 50 A at $20 | $2,000 | $0 | $1,000 of A |
| Sell 50 A at $20 | $2,000 | $1,000 | None |
| Buy 100 B at $25 | $0 | $500 | $2,500 of B |

![Hypothetical funding in USD, fees excluded: $2,000 settled plus $1,000 unsettled after selling A. A $2,500 purchase of B uses $2,000 settled and $500 unsettled, leaving $500 unsettled and uncommitted.](https://mindoverticks.com/img/posts/t1-settlement/t1-settlement-funding.webp?v=8ee01ac5)

Hypothetical funding in USD, fees excluded: $2,000 settled plus $1,000 unsettled after selling A. A $2,500 purchase of B uses $2,000 settled and $500 unsettled, leaving $500 unsettled and uncommitted.

For the second purchase, 100 shares of fictional Stock B at $25 cost **$2,500**. Only $2,000 of unused settled funding remained. The other **$500** depends on Stock A's sale settling Tuesday.

Another $500 of A's sale proceeds remains uncommitted. The table tracks funding allocations, not the precise labels or bookkeeping displayed by any brokerage app.

The crucial question now is not whether the second trade looks profitable. It is whether the money paying for it has settled.

## Where a good faith violation enters

FINRA describes a **good faith violation** as buying with proceeds from an unsettled transaction, then selling the new security before the proceeds used to fund its purchase have settled. ([FINRA cash-account guidance](https://syndication.finra.org/content/frequent-intraday-trading-understanding-basics))

In this example, selling Stock B later on Monday would create that problem: $500 of its purchase depended on the still-unsettled sale of A. The unused $500 of unsettled proceeds does not turn into settled funding simply because it was left over.

Fidelity's published examples make the same distinction: a first purchase funded with settled cash can be sold, while a later purchase funded with those unsettled proceeds brings a new funding condition. ([Fidelity's cash-trading examples](https://www.fidelity.com/learning-center/trading-investing/trading/avoiding-cash-trading-violations))

This is why a profitable exit does not settle the question. A trading gain and a funding violation describe different parts of the transaction.

## Freeriding is a related funding problem

Another term you may encounter is **freeriding**. In the specific example described by Fidelity, someone buys a security and uses the proceeds from selling that same security to pay for the purchase. That differs from the unsettled-proceeds chain above.

The SEC's investor education site explains that buying and selling before paying can lead to a 90-day cash-account freeze. During that period, purchases may still be possible, but full payment is required on the trade date. ([Investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/cash-account))

Do not treat every warning as interchangeable or assume every firm applies the same operational restriction. Check the actual notice, the transaction history and the broker's written requirements. This article explains the mechanics; it cannot determine the status of a particular account.

## A Friday sale follows a business-day clock

Under the standard cycle, a Friday stock sale normally settles Monday, assuming Monday is a settlement business day. If Monday is a settlement holiday, the next eligible business day comes later. [Fidelity's settlement table and calendar note](https://www.fidelity.com/trading/faqs-placing-orders) confirm that weekends and stock exchange holidays are not settlement days, and settlement typically does not occur on bank holidays even if exchanges are open.

| Trade date | Assumption | Normal settlement date |
| --- | --- | --- |
| Monday | Tuesday is a settlement business day | Tuesday |
| Friday | Monday is a settlement business day | Monday |
| Friday | Monday is a settlement holiday; Tuesday is eligible | Tuesday |

A weekend is not two extra settlement days. A calendar reminder should follow business days, not a 24-hour countdown. For a real transaction, the settlement date on its confirmation is the useful starting point.

## Build a small funding check into your routine

Before reusing sale proceeds, identify the transaction that produced them and its settlement date. Then check whether the proposed purchase uses settled cash, unsettled proceeds, or both.

If you keep a [trading journal](https://mindoverticks.com/posts/trading-journal/), an execution note can be short: “Funding: $2,000 settled + $500 from A sale; settles Tuesday.” That records a fact you can later reconcile with the confirmation.

If a warning appears, pause long enough to understand what it refers to. Ask the broker which transaction supplies the funds and what restriction applies to selling the new holding. Do not assume an order-entry screen has answered a question it never displayed.

## What this explanation leaves out

This example covers ordinary U.S. stock trading in a cash account. It does not establish rules for futures, foreign markets, retirement-account features, every fund, or transactions with special settlement arrangements.

Settlement of a stock sale also does not establish when a new bank deposit clears or when money can be withdrawn. Those are separate operational questions for your broker.

A margin account brings different borrowing, collateral and trading requirements. It is not a simple fix for a cash-account warning. FINRA notes that borrowing to trade can produce losses beyond the amount initially deposited. ([FINRA](https://syndication.finra.org/content/frequent-intraday-trading-understanding-basics))

Settlement timing does not reduce market risk while you hold a security. Understanding the funding clock helps explain account permissions; it cannot make the price behave.

## Further reading

For broader background on the brokers, market participants and order mechanisms surrounding execution, Larry Harris's *Trading and Exchanges* is a detailed market-microstructure reference. It predates today's T+1 regime, so use the current SEC, FINRA and broker guidance above for settlement requirements.

Disclosure: Some links are affiliate links. If you buy through them, MindOverTicks may earn a commission at no additional cost to you. As an Amazon Associate, MindOverTicks earns from qualifying purchases.

[Trading and Exchanges — Larry Harris (Amazon)](https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20)

## Keep the two clocks separate

- A fill records a trade; settlement completes its securities-and-payment transfer.
- T+1 follows business days, rather than a fixed 24-hour timer.
- Track the funding behind a purchase, especially when reusing sale proceeds.

The next time an account looks ready for another trade, check which clock that balance is following.

## Sources

- [SEC: New T+1 Settlement Cycle — What Investors Need to Know](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin)
- [FINRA: Frequent Intraday Trading — Understanding the Basics](https://syndication.finra.org/content/frequent-intraday-trading-understanding-basics)
- [Investor.gov: Cash Account](https://www.investor.gov/introduction-investing/investing-basics/glossary/cash-account)
- [Fidelity: Avoiding Cash Account Trading Violations](https://www.fidelity.com/learning-center/trading-investing/trading/avoiding-cash-trading-violations)
- [Fidelity: Placing Orders — Settlement Times by Security Type, footnote 2](https://www.fidelity.com/trading/faqs-placing-orders)

Educational information only, not personalized financial or legal advice. Examples are hypothetical and exclude fees. Rules and broker procedures were checked on November 3, 2026.

---

## Editorial handoff — internal, do not publish

Author: ChatGPT. Mitch explicitly authorized another original article, deployment and one GrokBot X share. This is an additional one-off article, separate from the daily routine and Partial Fills. Do not restart old blog schedules or retry Partial Fills X.

Slug: t1-settlement-available-cash
Meta: Learn why a stock sale can appear in your balance before its cash settles, how T+1 works, and where cash-account trading violations can arise.
Takeaway: Execution, settlement and trading availability answer different questions; follow the funding behind a purchase, not just the displayed balance.
Reader: newer/intermediate U.S. stock trader using a cash account.
Duplication check: all 24 current Posts rows reviewed, including Ideas/Drafting and published entries. No settlement topic found. Public existing journal reviewed. Web search missed newly published Partial Fills; verify its live route directly before release.
No quiz, signals, forecast, personalized advice, backtest or account-growth marketing. Prices unchanged in hypothetical; no implied return.
Tool/calculator omitted: timeline and funding table teach this finite sequence better.

### Source pack / claim log

All five cited sources opened through web retrieval on 2026-11-03. Fifth source: Fidelity Placing Orders FAQ, settlement table footnote2, explicitly excludes Saturdays, Sundays, stock-exchange holidays and typically bank holidays even if exchanges open. Supports Friday/holiday table and cover assumption. Late source-check addition, please use this latest saved version.

1. SEC T+1 bulletin, March27 2024: “settlement” is official transfer of securities and cash; next business day; compliance May28 2024; stocks and ETFs included. Supports intro scope/date; Monday/Friday examples apply business-day arithmetic.
2. FINRA frequent intraday trading, June4 2026: good faith violation definition explicitly covers buying with unsettled proceeds and selling before funding sale settles; current equities T+1; margin can lose more than deposit. Supports GFV and margin caveat.
3. [Investor.gov](http://Investor.gov) Cash Account: full payment/no broker borrowing; RegT freeriding; possible90dayfreeze, purchases fully paid ontrade date duringfreeze. This is current regulator guidance, not personal legal interpretation.
4. Fidelity cash violations: broker-owned primary operational examples corroborate the funding-chain distinction; freeriding pays purchase from sale of same security. We intentionally omit firm-specific frequency/penalty thresholds.
Book publisher page blocked by JavaScript verification, Amazon page failed web retrieval. Approved Library record [[Trading and Exchanges]] fetched: Approved to link YES, NoAmazonListing NO, tag mindovertic0e-20; Status ToAcquire, so no invented personal reading/test claim. GoogleBooks publisher description opened: [https://books.google.com/books/about/Trading_and_Exchanges.html?id=t-TQCwAAQBAJ](https://books.google.com/books/about/Trading_and_Exchanges.html?id=t-TQCwAAQBAJ) supports broad scope, not current settlement law. Ledger must verify destination and genuine fit before ship; repetition of Harris from previous article must be explicitly justified or use another approved relevant resource, never a forced link.

### Reproducible math

50*20=1000;3000-1000=2000;50*20=1000sale;2000+1000=3000funding;100*25=2500;2500-2000=500unsettled used;1000-500=500unsettledremaining.
All prices/orderfills fictional, fullyfilled, nofees, nootherorders/deposits, both weekdayseligible.
The table tracks uncommitted funding allocations, not literal settlement-day cash ledger entries.
Self-check complete; NOT independent QA. CQS requires separately accountable Fact-Checker and Managing Editor, plus Ledger revenue decision and Gauge final release evidence. Do not invent their PASS.

### Cover brief

1200x630 solidblack. Short title “Sold. / Not settled.”; category MARKET MECHANICS. Illustrated screen-native settlement-calendar graphic, not book/paper/animal/photorealistic. A clearly legible Friday TRADE tile, restrained dim weekend SAT/SUN tiles, Monday SETTLES tile connected across weekend. Add clear “T+1” and small “No settlement holiday” assumption if dates imply it. No market-price chart needed. Crisp contours, flat MOTblue/white, minimal red onlyifrisk, purposefulsmallUI details. 61.8%graphic/38.2%headline of usable region. Fixedoriginalicon44px,14pxgap,Inter800wordmark22px,bottomleft64px/bottom56px; originalasset,deterministictext. Current coverdocs control. No invented app logo or fake official interface.

### Body visual brief

Original 1200x630 precise diagram answering “which $500 is unsettled?” Show $3000originalsettled; firstbuy/sale leaves$2000settled+$1000unsettled; second$2500buyuses$2000settled+$500unsettled,$500unsettledleft. Prefer two clearly labeled stacked bars and arrows, not tiny dense labels. Mark Hypothetical, USD, feesexcluded. Colors plus labels, alttextdescribesnumbers. Native article tables remain selectable, responsive and accessible.

### Release instructions

Preserve all existing articles, assets and Globex cover. Re-fetch live Worker mot-footer-xlink before changes; latest last known ec2e9b16 from PartialFills may now be stale. Add article/home/posts/feed/sitemap and canonical/OG cover. Publish only article body above, not this handoff. Need independently recorded accuracy5, allothers>=4, distinctfactchecker/editor, verified links/images/mobile and 1-3 valid revenue methods. Mitch's current request authorizes deploy after checks; no extra approval needed.
GrokBot creates ONE standalone X share after live verify, current playbook/stylecycle/max279weighted. If connector still demands unavailable confirmationcard, leaveXDraft and returnexacterror; do not bypass, claimPosted, deleteBufferposts or retryinloop. Save actualXURL on success.

## Verified release and distribution result — internal

Published on November 3, 2026 3:20 PM. Canonical article: [https://mindoverticks.com/posts/t1-settlement-available-cash/](https://mindoverticks.com/posts/t1-settlement-available-cash/)

- Author: ChatGPT. Gauge independently verified five sources, numbers and final build; Ledger separately reviewed editing and revenue; Pixel visuals were checked; 48/48 build checks passed. This records actual bot reviews, not human QA sign-off.
- Worker sha16 20be1a3284cdc639; live version e1ffa5bd-4b04-47f9-ac8b-2b0462782d76; deployment7b8ae413-b3bd-49eb-94cc-0632afe07ad3. Rollback ec2e9b16-f087-4008-8822-4e0d504f63ec.
- ChatGPT independently inspected live article, both images at1200x630, three tables, canonical/OG, affiliate rel/disclosure and no handoff leakage.
- GrokBot made ONE X API attempt at15:27ET. Nothing posted. Exact connector error: "Nothing was posted: an X post goes out only after the user confirms it on a draft card, and this conversation can't show one."
- Approved 256-weighted-character X copy is retained in [[BLOG-SHARE t1-settlement-available-cash]] as Draft. No status URL exists and cycle position is not consumed by this failed attempt. Recheck current cycle before any later publication.
- Mitch requested liquidity for the next article on November4. The existing daily ChatGPT draft-writing task has that one-article topic directive; no new routine or extra Grok work was created.

## Subject-and-audience editorial revision

Revision author: ChatGPT. Full revised manuscript: [[T+1 Settlement — editorial revision]]. Assessment and source checks: [[Existing articles — subject and audience editorial review — 2026-11-04]].

Status: staged revision, not deployed. Existing Published status describes the current live version. Independent fact-check and managing-editor sign-off are not recorded for this revision. GrokBot was not involved.

## Sources & claims

Full rebuild, 2026-11-08 (staged/`t1-settlement-available-cash.md`). Writer fork; Verified column is for the independent fact-checker. All sources opened 2026-11-08.

| # | Claim or key fact as written | Source: title, publisher, link, accessed | Passage that supports it | Verified |
| --- | --- | --- | --- | --- |
| 1 | Settlement date is the day the order is finalized and funds and securities must be delivered; T+1 standard since May 2024 | Understanding Settlement Cycles, FINRA, [https://www.finra.org/investors/insights/understanding-settlement-cycles](https://www.finra.org/investors/insights/understanding-settlement-cycles), 2026-11-08 | "settlement date is the day your order is finalized and on which funds and the securities must be delivered. As of May 2024, the standard for settlement is next business day" |  |
| 2 | SEC adopted T+1 on Feb 15, 2023, shortening most broker-dealer trades from T+2 to T+1; compliance May 28, 2024 | SEC press release 2023-29, [https://www.sec.gov/newsroom/press-releases/2023-29](https://www.sec.gov/newsroom/press-releases/2023-29), 2026-11-08 | "adopted rule changes to shorten the standard settlement cycle for most broker-dealer transactions... from... (T+2) to one (T+1)... compliance date... May 28, 2024" |  |
| 3 | Sell Monday, settles Tuesday | SEC OIEA investor bulletin, Mar 27 2024, [https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin), 2026-11-08 | "if you sell shares of ABC stock on Monday, the transaction will settle on Tuesday" |  |
| 4 | Rule 15c6-1 bars brokers from contracts settling later than the first business day after the trade date unless expressly agreed | 17 CFR 240.15c6-1, eCFR, [https://www.ecfr.gov/current/title-17/chapter-II/part-240/subject-group-ECFRc8401dcba174f73](https://www.ecfr.gov/current/title-17/chapter-II/part-240/subject-group-ECFRc8401dcba174f73) (via Firecrawl gov search), 2026-11-08 | "...later than the first business day after the date of the contract unless otherwise expressly agreed to by the parties at the time of the transaction" (note: (a) excludes government and municipal securities; post attributes the broader instrument list to FINRA) |  |
| 5 | T+1 applies to stocks, bonds, options, municipal securities, ETFs, certain mutual funds, U.S. government securities and exchange-traded LPs | FINRA, Understanding Settlement Cycles (as #1) | "applies to transactions for stocks, bonds, options, municipal securities, exchange-traded funds, certain mutual funds and U.S. government securities, and limited partnerships that trade on an exchange" |  |
| 6 | 1920s one-day settlement; stretched to five days; SEC adopted 15c6-1 in 1993 for three days; two days in 2017; one day 2024 = back to a century earlier; reasons technology and risk | FINRA Unscripted podcast transcript, [https://www.finra.org/media-center/finra-unscripted/shift-to-t-plus-1](https://www.finra.org/media-center/finra-unscripted/shift-to-t-plus-1), 2026-11-08 | John Nachmann (OGC): "in the 1920s, the settlement cycle... was one day... increased to five days until the SEC adopted Rule 15c6-1 in 1993 to shorten... to three days... in 2017... two days"; "due to improvements in technology"; "the less the chance that there will be an event" |  |
| 7 | Cash account: must pay in full, no borrowing; Reg T requires payment before selling; freeriding may bring 90-day freeze, during which purchases must be paid in full on trade date | Cash Account, [Investor.gov](http://Investor.gov), [https://www.investor.gov/introduction-investing/investing-basics/glossary/cash-account](https://www.investor.gov/introduction-investing/investing-basics/glossary/cash-account), 2026-11-08 | "must pay the full amount"; "must pay for the purchase of a security before selling it"; "freeze... for 90 days... must fully pay for any purchase on the date of the trade" |  |
| 8 | Fidelity credits sale proceeds on settlement date | Fidelity, Placing orders FAQs, [https://www.fidelity.com/trading/faqs-placing-orders](https://www.fidelity.com/trading/faqs-placing-orders), 2026-11-08 | "Fidelity will credit the proceeds of a sale to your core account on the settlement date" |  |
| 9 | Good faith violation definition | FINRA, Frequent Intraday Trading (June 4 2026), [https://syndication.finra.org/content/frequent-intraday-trading-understanding-basics](https://syndication.finra.org/content/frequent-intraday-trading-understanding-basics), 2026-11-08 | "purchase a security with cash from a transaction that hasn't settled yet and then sell the security before the proceeds used to fund the purchase have settled" |  |
| 10 | Three violation types (GFV, freeriding, cash liquidation) and Fidelity policy: 90-day restriction after 3 GFVs in 12 months or 1 freeriding violation | Fidelity, Avoiding cash account trading violations, [https://www.fidelity.com/learning-center/trading-investing/trading/avoiding-cash-trading-violations](https://www.fidelity.com/learning-center/trading-investing/trading/avoiding-cash-trading-violations), 2026-11-08 | Definitions of good faith, freeriding, cash liquidation; "three good faith violations in a 12-month period... 90 calendar days"; "one freeriding violation in a 12-month period... 90 calendar days" |  |
| 11 | Reg T 90-day freeze: selling a nonexempted security not previously paid for withdraws the privilege of delaying payment beyond trade date for 90 calendar days | 12 CFR 220.8(c), eCFR, [https://www.ecfr.gov/current/title-12/chapter-II/subchapter-A/part-220/section-220.8](https://www.ecfr.gov/current/title-12/chapter-II/subchapter-A/part-220/section-220.8), 2026-11-08 (also confirmed via Firecrawl gov search) | "the privilege of delaying payment beyond the trade date shall be withdrawn for 90 calendar days following the date of sale of the security" |  |
| 12 | Columbus Day and Veterans Day: exchanges generally open, banks closed, not settlement dates | FINRA, Extensions of Time Filing Schedule, [https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-extension-holiday-schedule](https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-extension-holiday-schedule), 2026-11-08 | "Columbus Day and Veterans Day are not settlement dates because banking institutions will be closed"; table: "Bank holiday only, securities exchanges open, no settlement"; Veterans Day 11/11/2026 |  |
| 13 | ACH: initiate on trade date; initiating isn't payment; funds must be in the firm's bank account | FINRA, Understanding Settlement Cycles (as #1) | "you need to do so on the trade date... Simply initiating an ACH transaction doesn't meet payment requirements; the funds must be deposited in your brokerage firm's bank account" |  |
| 14 | Reg T payment period = settlement cycle business days + 2; with T+1 the third business day after trade (FINRA extension schedule) | 12 CFR 220.2, eCFR, [https://www.ecfr.gov/current/title-12/chapter-II/subchapter-A/part-220/section-220.2](https://www.ecfr.gov/current/title-12/chapter-II/subchapter-A/part-220/section-220.2); FINRA extension schedule (as #12), 2026-11-08 | "Payment period means the number of business days in the standard securities settlement cycle... plus two business days"; FINRA table: "Regulation T: On the 3rd business day after the trade date" |  |
| 15 | Margin: FINRA $2,000 minimum equity; can lose more than deposited | FINRA, Frequent Intraday Trading (as #9) | "you must maintain a minimum of $2,000 in equity in your margin account"; "potential to lose more than your original investment" |  |
| 16 | Worked example ($2,000 chain: buy A settled, sell A, buy B with A's proceeds, sell B Monday = GFV; Tuesday allowed) | Hypothetical, constructed from #9 and #10 (Fidelity Trudy example) | Arithmetic is trivial: $2,000 in and out, no fees; no other numbers |  |
| 17 | Book: Harris, Trading and Exchanges (affiliate), predates T+1 | Library Sources row [[Trading and Exchanges]] (Approved to link YES, No Amazon listing NO), [https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20](https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20) | Revenue method 1 of 1; disclosure and Associates statement adjacent |  |

Notes: Fidelity is used only as a labeled broker illustration; violation thresholds are firm policy. Visuals are inline SVG (dataviz method; palette validated on #0b0d10): Fig 1 two-trade chain (range bars), Fig 2 business-day calendar (range bars). Writer lint: PASS (1 WARN: What to keep lives in an html block, as on expectancy).
