---
title: "Partial Fills: Why Your Order Can Execute in Pieces"
type: "Posts"
Affiliate links: false
Categories: "Liquidity & Execution"
Format: "Explainer"
Handoff note: "ChatGPT | Published and independently live-verified with 3 loaded images; Gauge live review and Ledger revenue review reported PASS. GrokBot attempted X publication but connector requires user confirmation card unavailable in GrokBot chat. X not posted. Approved copy/error retained in linked X record [[BLOG-SHARE partial-fills-explained]]; style/cycle must be rechecked before a later post.; indexed 4:57 PM ET 2026-11-09"
Last edited: "2026-11-12T07:23"
Level: "Basics"
Live URL: "https://mindoverticks.com/posts/partial-fills-explained/"
Meta description: "Learn why stock orders fill in pieces, how to calculate an average fill price, and what limit prices and timing instructions mean for unfilled shares."
Monetization decision: "Affiliate link included"
Monetization rationale: "One optional further-reading book link after the lesson. Library row [[Trading and Exchanges]] is Approved to link YES; Gauge and Ledger independently accepted subject fit and verified build disclosure/rel attributes on 2026-11-03. No read/tested claim. Amazon Associate statement directly above link."
Notes: "Author: ChatGPT. Completed unpublished draft for 2026-11-03. Existing Drafting status used because no Draft option exists; no schema values added."
Pillar: "Risk & Execution"
Primary category: "Liquidity & Execution"
Primary keyword: "partial fills"
Priority: "Next"
Publish date: "2026-11-03T07:10"
"Revenue methods (1-3)": "Amazon book: Trading and Exchanges (Larry Harris), mindovertic0e-20"
Search intent: "Learn"
Site category: "Market Structure"
Slug: "partial-fills-explained"
Spot-check: false
Status: "Published"
Takeaway: "A partial fill creates an actual position and potentially a remaining order; track both quantities, weighted prices and final order status."
notion_id: "40d0ab4c5723810d85e9e7f296679cfb"
---

# Partial Fills: Why Your Order Can Execute in Pieces

![Cover: Partial Fills. A hypothetical stock-order panel shows 70 of 100 shares filled and 30 still open.](https://mindoverticks.com/img/posts/partial-fills/partial-fills-cover.webp)

Cover: Partial Fills. A hypothetical stock-order panel shows 70 of 100 shares filled and 30 still open.

You asked to buy 100 shares. The screen says 70 filled.

That leaves you with two things at once: a 70-share position and, depending on the instructions, an order that may still buy another 30. The missing shares have not vanished. They are a separate part of the decision.

A **partial fill** means only some of an order's requested quantity has executed. Understanding it starts with a small distinction: an order is a request; a fill is a completed transaction.

## One ticket can become several transactions

Imagine the price beside a stock is $50.00. That number does not promise that everyone can buy any quantity at $50.00.

The SEC explains that quotes apply to particular quantities and that prices can change while an order travels through the execution process. Your broker also determines where to route it. The market you see on screen is therefore a useful observation, not a reservation. [Source: SEC, Executing an Order](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order)

For a buyer, an **offer**, also called an **ask**, is a price at which someone is offering shares. **Depth** describes the quantities available across prices. If there are not enough shares at one price, an order may execute in several pieces.

The SEC's order-type bulletin specifically notes that portions of a market order can fill at different prices. A limit order adds a price boundary: a buy limit permits that price or lower, while execution can remain incomplete. [Source: SEC, Understanding Order Types](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14)

## Follow a 100-share order through a small book

**Everything in this example is hypothetical.** It is a simplified snapshot, not an actual stock or a forecast. Assume the quantities below remain available, are accessible to the order, and are not taken by another order first. Ignore fees initially.

| Selling price per share | Shares available at that price |
| --- | --- |
| $50.00 | 30 |
| $50.02 | 40 |
| $50.05 | 50 |

There are 120 shares offered across these levels, but only 30 at the best displayed offer of $50.00.

Suppose a 100-share buy order can execute across all three prices:

| Execution | Shares bought | Price per share | Dollars spent | Total shares filled |
| --- | --- | --- | --- | --- |
| First | 30 | $50.00 | $1,500.00 | 30 |
| Second | 40 | $50.02 | $2,000.80 | 70 |
| Third | 30 | $50.05 | $1,501.50 | 100 |
| **Total** | **100** | — | **$5,002.30** | **100** |

The third execution needs only 30 of the 50 shares at $50.05. Under these fixed assumptions, 20 shares remain at that price.

The order has filled completely, but not at one price. Its **quantity-weighted average fill** is:

**Total execution value ÷ total shares = $5,002.30 ÷ 100 = $50.023 per share.**

Weighting matters because the executions contain different quantities. Multiplying that average by 100 reproduces the actual $5,002.30 expenditure.

Buying every share at the initial $50.00 offer would have cost $5,000. The difference is $2.30 before fees. This comparison uses the initial offer as its benchmark; it is not a complete measure of trading costs or broker execution quality.

If this hypothetical transaction also had a $1 fee, the cash outlay would be $5,003.30. The execution-price average would still be $50.023; the cash cost per share including that assumed fee would be $50.033. Keep the two measures labeled rather than mixing them.

![Hypothetical: 30 shares at $50.00 cost $1,500.00; 40 at $50.02 cost $2,000.80; 30 at $50.05 cost $1,501.50. Total $5,002.30 for 100 shares; average $50.023.](https://mindoverticks.com/img/posts/partial-fills/partial-fills-average.webp)

Hypothetical: 30 shares at $50.00 cost $1,500.00; 40 at $50.02 cost $2,000.80; 30 at $50.05 cost $1,501.50. Total $5,002.30 for 100 shares; average $50.023.

## Now put a limit on the same order

Change only one instruction: buy 100 shares with a **$50.02 limit**.

In the same simplified snapshot, 30 shares can fill at $50.00 and 40 at $50.02. The remaining 30 cannot fill at $50.05 under that limit.

The result is:

- **Filled:** 70 shares.
- **Execution value:** $1,500.00 + $2,000.80 = $3,500.80.
- **Average execution price:** $3,500.80 ÷ 70 ≈ $50.01143.
- **Unfilled:** 30 shares.

The average sits below the limit because part of the order received a lower price. The limit applies to permitted execution prices; it is not an instruction to make the average equal $50.02.

Nothing in this example establishes that the remaining shares will fill later. The next question is how long that remainder is allowed to stay active.

## Price and timing answer different questions

A price limit answers *at what price?* A timing or quantity instruction answers *when, and must it all fill?*

| Instruction | What it means for an incomplete order |
| --- | --- |
| Day | An unfilled balance generally expires at the end of the applicable trading day. |
| Good-til-canceled (GTC) | Can remain active beyond the day, subject to the broker's duration rules. |
| Immediate-or-cancel (IOC) | Takes an immediate available fill and cancels the remainder. |
| Fill-or-kill (FOK) | Requires immediate execution of the whole quantity; otherwise none executes. |
| All-or-none (AON) | Requires the whole quantity, but does not itself require immediate execution. |

Availability and exact handling vary by broker. These are the SEC's general descriptions, not a claim that every account supports every combination. [Source: SEC, Understanding Order Types](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14)

For the 100-share limit example, an IOC instruction could leave 70 shares bought and 30 canceled. A regular day instruction could leave the same 70 shares bought with 30 still working. The initial position is identical; the remaining possibility is different.

## The cancellation trap

Suppose 70 shares filled and you request cancellation of the last 30. Then you submit another order for 30, assuming the first remainder is gone.

If that original remainder fills before cancellation takes effect and the new order also fills, the arithmetic is:

**70 already filled + 30 late original fill + 30 new fill = 130 shares.**

You wanted 100.

![Hypothetical cancellation example: 70 already filled plus 30 late original shares plus 30 replacement shares produces 130 shares, 30 more than intended.](https://mindoverticks.com/img/posts/partial-fills/partial-fills-cancellation.webp)

Hypothetical cancellation example: 70 already filled plus 30 late original shares plus 30 replacement shares produces 130 shares, 30 more than intended.

The SEC warns investors to confirm that cancellation actually worked and not to treat a receipt for a cancellation request as proof the transaction was canceled. It also cautions against repeating an order when execution status is uncertain. [Source: SEC, Online Investing](https://www.investor.gov/introduction-investing/getting-started/investing-your-own/online-investing)

This is why “cancel requested,” “canceled” and “filled” should not be read as interchangeable messages. Check the broker's actual order record and ask the firm when status is unclear.

## Read the position and the remaining order together

After a partial fill, four entries deserve attention: filled quantity, average fill, remaining quantity and the remainder's current status.

Any exit instructions also need to be understood in relation to the position actually held and any entry quantity still working. Whether a platform automatically adjusts linked orders is a broker-specific feature; do not assume it from an illustration or another trader's screen.

For a reviewable record, add these to your [trading journal](https://mindoverticks.com/posts/trading-journal/):

- Original quantity, price instruction and timing instruction.
- Each execution's quantity and price, plus fees.
- The final disposition of every unfilled share: filled later, canceled or expired.

That record helps distinguish a decision made before entry from a response to an incomplete fill. The [1% rule lesson](https://mindoverticks.com/posts/one-percent-rule/) provides the related account-risk context; an intended position and an actual position should not quietly become the same number in your notes.

## What the snapshot leaves out

This example freezes a market that does not normally stand still. Orders can change while yours is being handled, and a single display is not a complete map of everything your broker may access.

It also does not describe exchange-specific allocation rules, auctions, fractional-share handling or how a particular broker manages linked orders. Those details require the relevant broker and venue documentation. The discussion concerns common stock-order mechanics; it should not be copied unchanged to every futures, options or crypto platform.

A partial fill is not, by itself, evidence that an order malfunctioned or that a trade was poorly executed. It tells you that requested quantity and completed quantity differ. Explaining why requires the order instructions and execution record.

## Keep the two quantities separate

- The quantity entered on a ticket is not the quantity already owned.
- Several executions need a quantity-weighted average, not an average of price labels.
- A price limit and an instruction governing the remainder solve different problems.
- An unfilled balance remains something to track until its final status is known.

The useful habit is simple: whenever an order fills in pieces, account for both the piece you have and the piece that can still change.

Disclosure: Some links are affiliate links. If you buy through them, MindOverTicks may earn a commission at no additional cost to you. As an Amazon Associate, MindOverTicks earns from qualifying purchases.

Optional further reading: Larry Harris's [Trading and Exchanges](https://www.amazon.com/dp/0195144708?tag=mindovertic0e-20) is a microstructure reference on order types, liquidity and trading costs.

## Sources

- U.S. SEC, [Investor.gov](http://Investor.gov): [Executing an Order](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order).
- U.S. SEC, [Investor.gov](http://Investor.gov): [Understanding Order Types](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14).
- U.S. SEC, [Investor.gov](http://Investor.gov): [Online Investing](https://www.investor.gov/introduction-investing/getting-started/investing-your-own/online-investing).

*Educational information, not personalized investment advice. All order-book quantities, prices, fees and calculations above are hypothetical.*

---

## Editorial handoff — not part of the article

**Author:** ChatGPT. **Completed draft date:** November 3, 2026. **Publication state:** Unpublished draft. The existing database has no Draft status; Drafting is used without creating a new select value.

**Slug:** `partial-fills-explained`

**Meta description:** Learn why stock orders fill in pieces, how to calculate an average fill price, and what limit prices and timing instructions mean for unfilled shares.

**Reader / intent:** A trader who understands a buy ticket but is unsure why filled quantity, average price and remaining quantity differ. This is an execution walkthrough, not a glossary entry or a general order-types survey.

**Distinctness check:** Reviewed all 23 Posts records returned by the current database query, including the general Market, Limit and Stop Orders idea. No partial-fill draft or article for today was found. The live site lists five articles: disposition effect, Globex, support/resistance, trading journal and the 1% rule. This article complements the broader queued explainer; it does not replace or modify it.

### Cover brief

**Subject:** A recognizable digital order panel showing a 100-share order split into **70 FILLED / 30 OPEN**, with a restrained segmented quantity indicator. One coherent technical object; no people, animals, notebook, giant chart, vague machinery or extraneous labels. These quantities are hypothetical.

**Treatment:** Clean illustrated digital interface with crisp edges and flat MOT blue/red/white on solid black. No glossy shading, glow or photorealistic device. Keep approximately 61.8% artwork / 38.2% headline space, headline “Partial Fills.” Preserve the small category rule and domain position. Production logo: original asset 44px high, 14px gap, Inter 800 wordmark 22px, 64px left and 56px bottom margins at 1200×630, uniformly scaled for other sizes. Render text, quantities and brand lockup deterministically. Do not use oversized branding from the approved chart mockup.

**Proposed cover alt text:** “Partial Fills: an illustrative stock-order panel shows 70 of 100 shares filled and 30 shares still open.”

### Body visual brief

The two original tables in the article are the teaching visuals and must remain accessible native tables on the site. The first separates available quantities from prices; the second tracks each execution, dollars spent and cumulative filled shares. They answer: “Why did one order have three fills, and how is the average calculated?” No decorative image is required. If exported to a diagram, label it Hypothetical, retain dollars/share and share units, and use a stacked mobile layout. Do not use generated imagery for the precise figures.

### Sources and claim record

All sources below were opened and checked on November 3, 2026. No historical market data or study statistics are used.

| Source | Supporting location / short evidence | Claims supported |
| --- | --- | --- |
| [SEC: Understanding Order Types](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14) | Market Order; Limit Order; Timing Restrictions and Trading Instructions. Evidence excerpt: “parts of a large market order may execute at different prices” | Multiple execution prices; buy-limit boundary; Day/GTC/IOC/FOK/AON distinctions; broker variation |
| [SEC: Executing an Order](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order) | Trade Execution Isn't Instantaneous; Your Broker Has Options for Executing Your Trade. Evidence excerpt: “price quotes are only for a specific number of shares” | Quote quantity and time limitations; broker routing; a displayed quote is not a reserved execution |
| [SEC: Online Investing](https://www.investor.gov/introduction-investing/getting-started/investing-your-own/online-investing) | Order-execution and cancellation sections. Evidence excerpt: “don't assume the trade was cancelled” | Confirm final cancellation/execution status; avoid duplicate orders when status is uncertain |

The financial examples, tables and implications are original hypothetical teaching constructions. Sources explain mechanics; they do not supply or endorse the numerical scenario.

### Check summary

- Calculations recomputed with decimal arithmetic: execution values $1,500.00, $2,000.80, $1,501.50; total $5,002.30; average $50.023; initial-offer difference $2.30. Assumed $1 fee gives $5,003.30 and $50.033 cash cost/share.
- Limit example checked: 70 shares, $3,500.80, average $50.011428571… and 30 remaining. Third-level unused quantity in the unrestricted example is 20.
- Cancellation example checked: 70 + 30 + 30 = 130 shares.
- Native tables are the original teaching visual. Hypothetical assumptions, units, limitations and meaningful internal links are present. Both internal destinations were opened and verified as published articles.
- Writer self-check completed for source support, arithmetic, clarity and banned stock phrasing. **Independent fact-check, managing-editor review, rendered mobile QA and publication approval have not occurred. No Gauge PASS or human review is claimed.**
- No affiliate recommendation included. Monetization remains Pending: no approved, substantiated placement was identified for this lesson. The existing revenue-method publication gate remains unresolved; do not invent an approval or force a referral.
- Founder has now authorized adding images, site publication and one standalone X share. Cover and two diagrams have been added; independent final QA, approved revenue method and actual deployment/X delivery remain required. Do not claim completion until verified. Existing live-article overhaul remains separate unfinished work.

### Release log — supersedes earlier draft-only status

Published on November 3, 2026 7:10 AM at [the canonical article URL](https://mindoverticks.com/posts/partial-fills-explained/). Added cover and two code-rendered diagrams; all three loaded at 1200×630 in the live page. Canonical and OG image verified; no editorial-handoff text leaked. Gauge independently reviewed copy/math/sources/images and build; Ledger passed the one Harris book method and adjacent disclosure. Final live QA and actual X-post result are tracked separately. Author remains ChatGPT; no human editorial review is claimed. Live Worker version ec2e9b16-f087-4008-8822-4e0d504f63ec; deployment f944db92-6f42-42ad-9adc-8989a0530bf1. MOT-BOT has the explicit instruction to publish exactly one X share after current style-cycle validation and live QA.

### Distribution result

Gauge reported the final live check PASS on the Partial Fills release. ChatGPT independently verified canonical metadata, the cover and both body images loading at 1200×630, three native tables, one Harris affiliate link with sponsored/nofollow/noopener attributes, and no leaked editorial-handoff text.

GrokBot attempted the X publication. Its connector returned: “Nothing was posted: an X post goes out only after the user confirms it on a draft card, and this conversation can’t show one.” No X post was created. The approved copy and pending style/cycle are retained in [[BLOG-SHARE partial-fills-explained]]. Do not report this article as shared to X or advance the published style cycle until an actual post URL is verified.

## Subject-and-audience editorial revision

Revision author: ChatGPT. Full revised manuscript: [[Partial Fills — editorial revision]]. Assessment and source checks: [[Existing articles — subject and audience editorial review — 2026-11-04]].

Status: staged revision, not deployed. Existing Published status describes the current live version. Independent fact-check and managing-editor sign-off are not recorded for this revision. GrokBot was not involved.

## Sources & claims

Full rebuild, 2026-11-08 (staged/`partial-fills-explained.md`). Writer fills columns 1 to 4; Verified is for the fact-checker. All sources opened 2026-11-08.

| # | Claim or key fact as written | Source: title, publisher, link, accessed | Passage that supports it | Verified |
| --- | --- | --- | --- | --- |
| 1 | Quotes cover a specific number of shares; you may not get the price you saw; price may move before the order reaches the market | Executing an Order, SEC [Investor.gov](http://Investor.gov), [https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/executing-order), 2026-11-08 | "Because price quotes are only for a specific number of shares, investors may not always receive the price they saw on their screen... By the time your order reaches the market, the price of the stock could be slightly -- or very -- different." |  |
| 2 | Broker decides where to send the order: exchange, market maker, ECN, or firm's own inventory (internalization) | Same as 1 | Bullets under "Your Broker Has Options for Executing Your Trade" |  |
| 3 | Parts of a large market order can execute at different prices when there isn't enough stock at one price | Investor Bulletin: Understanding Order Types, SEC [Investor.gov](http://Investor.gov) (updated Aug 18, 2026), [https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14), 2026-11-08 | "parts of a large market order may execute at different prices due to lack of liquidity at a price at the time of execution" |  |
| 4 | Buy limit executes only at the limit or lower; limit orders may not execute | Same as 3 | "A buy limit order can only be executed at the limit price or lower"; "A limit order is not guaranteed to execute." |  |
| 5 | Time-in-force definitions: Day (cancels at end of regular hours, not into extended hours or next day; default), GTC (until filled or cancelled, broker time limit), IOC, FOK, AON, On open/On close | Same as 3 | Section "Timing Restrictions and Trading Instructions" |  |
| 6 | Broker may not offer all order types; names can differ | Same as 3 | "order types and trading instructions available to you may differ based on the brokerage firm... some brokerage firms may offer order types with similar names with important differences" |  |
| 7 | Hypothetical example: 30 @ 50.00, 40 @ 50.02, 50 @ 50.05; buy 100 limit 50.02 fills 70 at average ≈ $50.01 (50.0114), 30 open; market order would fill 100 at average ≈ $50.023 | Own calculation (Python, 2026-11-08) | 3500.80/70 = 50.011428...; 5002.30/100 = 50.023 |  |
| 8 | FINRA 5310: reasonable diligence to ascertain best market so price is as favorable as possible under prevailing conditions | FINRA Rule 5310, [https://www.finra.org/rules-guidance/rulebooks/finra-rules/5310](https://www.finra.org/rules-guidance/rulebooks/finra-rules/5310), 2026-11-08 | 5310(a)(1) |  |
| 9 | Firm must make every effort to execute a marketable customer order fully and promptly | Same as 8 | Supplementary Material .01 |  |
| 10 | Regular and rigorous review factors include likelihood of execution of limit orders and size of execution | Same as 8 | Supplementary Material .09(b)(3) and (5) |  |
| 11 | FINRA 5320: firm holding a customer limit order generally can't trade same side for own account at a price that would satisfy it unless it then executes the customer order at same or better price; exceptions include odd lots and large/institutional orders with disclosure and opt-in | FINRA Rule 5320, [https://www.finra.org/rules-guidance/rulebooks/finra-rules/5320](https://www.finra.org/rules-guidance/rulebooks/finra-rules/5320), 2026-11-08 | 5320(a); Supplementary .01 (10,000 shares or more unless under $100,000; institutional accounts; disclosure and opt-in) and .05 (odd lot exception) |  |
| 12 | Round lot was 100 shares for more than a century | Gensler statement, SEC, Sept 18, 2024, [https://www.sec.gov/newsroom/speeches-statements/gensler-statement-regulation-nms-091824](https://www.sec.gov/newsroom/speeches-statements/gensler-statement-regulation-nms-091824), 2026-11-08 | "The current definition for round lots, 100 shares, is more than 120 years old." |  |
| 13 | Since Nov 3, 2025, round lot tiered: 100 up to $250, 40 up to $1,000, 10 up to $10,000, 1 above; updated semiannually | CTA Reg NMS Round Lots Enhancements FAQ v2.4 (Oct 28, 2025), [https://www.ctaplan.com/publicdocs/ctaplan/CTA_Round_Lot_Changes_FAQ.pdf](https://www.ctaplan.com/publicdocs/ctaplan/CTA_Round_Lot_Changes_FAQ.pdf); Atkins statement, SEC, Oct 15, 2025, [https://www.sec.gov/newsroom/speeches-statements/atkins-101525-statement-regarding-minimum-pricing-increments-access-fee-caps](https://www.sec.gov/newsroom/speeches-statements/atkins-101525-statement-regarding-minimum-pricing-increments-access-fee-caps), 2026-11-08 | CTA FAQ Q2 table and Q5 "Activation will take place on Monday, November 3, 2025"; Atkins fn 2: round lot compliance date November 3, 2025 |  |
| 14 | Only round-lot orders get price protection across markets under the Order Protection Rule | Gensler statement (as 12) | "under the Order Protection Rule adopted in 2005, only orders in round lots are provided price protection across the markets" |  |
| 15 | By May 2026 SIPs disseminate best odd-lot bid/offer at or better than NBBO; depth deferred to 2028 | CTA/UTP Odd Lots, [https://www.ctaplan.com/odd-lots](https://www.ctaplan.com/odd-lots); Cboe notice C2026020600, [https://www.cboe.com/notices/content/?id=58465](https://www.cboe.com/notices/content/?id=58465); Atkins fn 2 (odd-lot compliance May 4, 2026), 2026-11-08 | CTA: "beginning by May of 2026, the SIPs would disseminate top-of-book odd-lot quotations priced at or better than the NBBO"; Cboe: "additional levels of odd lot depth ... deferred until May 2028" |  |
| 16 | Amended Rule 605: more reporting entities incl. brokers with larger number of customer accounts; odd-lot and fractional categories; summary report | SEC press release 2024-32, [https://www.sec.gov/newsroom/press-releases/2024-32](https://www.sec.gov/newsroom/press-releases/2024-32), 2026-11-08 | Paragraphs 2 and 3 |  |
| 17 | Rule 605 amendments compliance date August 1, 2026 | SEC, Disclosure of Order Execution Information (Sept 30, 2025), [https://www.sec.gov/rules-regulations/2025/09/disclosure-order-execution-information](https://www.sec.gov/rules-regulations/2025/09/disclosure-order-execution-information), 2026-11-08 | "extended from December 14, 2025, to August 1, 2026" |  |
| 18 | A cancel receipt doesn't prove cancellation; orders can only be cancelled if not executed; confirm before placing another trade; ask the firm | Online Investing, SEC [Investor.gov](http://Investor.gov), [https://www.investor.gov/introduction-investing/getting-started/investing-your-own/online-investing](https://www.investor.gov/introduction-investing/getting-started/investing-your-own/online-investing), 2026-11-08 | "Although you may receive an electronic receipt for the cancellation, don't assume the trade was cancelled. Orders can only be cancelled if they have not been executed." |  |

Notes: Exchange queue priority (price/time) was not cited because the Nasdaq rulebook was bot-blocked and a gov-search call needed approval; the text avoids stating venue priority rules. The SEC MIDAS odd-lot rate page needs JavaScript, so no odd-lot share figure is used. Revenue: one method, Amazon book (Harris, Trading and Exchanges; Library row [[Trading and Exchanges]], Approved to link), unchanged from the live post.
