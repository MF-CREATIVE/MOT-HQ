---
title: "The 1% Rule — editorial revision"
notion_id: "40e0ab4c572381c690e6f490d2a90ba0"
---

# The 1% Rule — editorial revision

**Revision author:** ChatGPT

**Status:** Proposed replacement manuscript; not live. Independent fact-check and managing-editor release review are not recorded.

**Reader and purpose:** Basics · risk mathematics.

**Assessment:** Distinguish a planned loss budget from a guaranteed cap; compare fixed dollars, compounding and execution costs.

[Current live article](https://mindoverticks.com/posts/one-percent-rule/)

---

Risk & Execution · Basics

# The 1% Rule: How Small Risk Keeps a Losing Streak Survivable

Risking a small, fixed share of your account per trade makes a normal losing streak much easier to recover from.

November 1, 2026 · 6 min read

![Cover: a large 1% with the headline Small losses. Long game. A 10 by 10 grid of 100 squares: 99 outlined in blue and one solid red, labeled 1% at risk. MindOverTicks logo.](https://mindoverticks.com/img/covers/one-percent-rule-2026.webp)

Cover: a large 1% with the headline Small losses. Long game. A 10 by 10 grid of 100 squares: 99 outlined in blue and one solid red, labeled 1% at risk. MindOverTicks logo.

*Educational content only, not financial advice. All numbers in this post are hypothetical examples, not real results or predictions. [Full Disclaimer](https://mindoverticks.com/terms/)*

A $10,000 account can recover from ten losses very differently depending on how much was risked on each one. The entry signals can be identical; the sizing changes the damage.

The 1% rule is a planning convention: set the intended loss on one trade at 1% of current account equity. It is not a guarantee that the eventual loss will stop there. This lesson explains the sizing math, how repeated losses compound, and where actual execution can depart from the plan.

## Terms we'll use

- **Planned risk per trade:** the estimated loss if the position exits at the assumed stop price, before any costs excluded from the estimate.
- **Stop level:** a price selected in an exit plan. A stop order triggered there becomes a market order; the eventual fill need not equal that price.
- **Stop distance:** the gap between your entry price and your stop.
- **Drawdown:** how far your account has fallen from its last high.
- **Fixed fractional sizing:** risking the same percent of your current account each time. After a loss, the dollar amount gets smaller. After a gain, it gets bigger.

## What the rule limits

The percentage sets a **planned loss budget**, not the purchase amount. Buying $2,500 of stock and planning to lose $100 are different quantities. Position size and the distance to the assumed exit determine that $100 estimate. The SEC explains that a triggered [stop order can execute at a different price](https://www.investor.gov/introduction-investing/investing-basics/glossary/stop-order).

The rule uses your account as it is now. So after each loss, the next 1% is a few dollars smaller. That is why a 1% account falls slowly during a streak.

## Worked example: ten losses in a row

Hypothetical model: a $10,000 account takes ten consecutive losses. Each loss equals exactly the chosen fraction of the balance immediately before that trade; there are no fees, gaps, deposits or withdrawals. These assumptions isolate the compounding math.

| Losses in a row | Risk 1% per trade | Risk 10% per trade |
| --- | --- | --- |
| 0 | $10,000.00 | $10,000.00 |
| 1 | $9,900.00 | $9,000.00 |
| 3 | $9,702.99 | $7,290.00 |
| 5 | $9,509.90 | $5,904.90 |
| 10 | $9,043.82 | $3,486.78 |

![Two horizontal bars on a 0–100% scale showing the share of a hypothetical $10,000 account left after ten straight losses: 1% risk, 90.4% ($9,043.82); 10% risk, 34.9% ($3,486.78).](https://mindoverticks.com/img/posts/one-percent-rule-2026/inpost-streak-chart-1200x600.webp)

Two horizontal bars on a 0–100% scale showing the share of a hypothetical $10,000 account left after ten straight losses: 1% risk, 90.4% ($9,043.82); 10% risk, 34.9% ($3,486.78).

After ten losses, the 1% account still has about 90.4% of its money. The 10% account has about 34.9%. Both columns use the same math: ending balance = starting balance x (1 - risk)^losses.

Getting back is the hard part. From $9,043.82, you need a gain of about 10.6% to reach $10,000 again. From $3,486.78, you need about 186.8%. The deeper the hole, the bigger the gain you need. That gap grows fast.

## Fixed dollars and fixed percentages are different

Keeping the loss at a fixed $100 would leave $9,000 after ten losses: $10,000 − (10 × $100). Recalculating 1% after each loss leaves $9,043.82 because the dollar risk shrinks. At a $9,000 balance, that same fixed $100 is about 1.11% of equity. Neither calculation predicts when the losses will occur.

## What the streak probabilities mean

This is a simple model. It is not market history, and it is not a forecast. It assumes each trade is separate from the last one, like a coin flip, and that each trade wins with the same chance. That chance is your win rate. If your win rate is 60%, each trade loses 40% of the time.

The chance that your next few trades all lose is the loss chance (1 minus your win rate) multiplied by itself once per trade. In symbols: (1 - win rate)^k, where k is the streak length. At a 50% win rate, 3 losses in a row is 0.5 x 0.5 x 0.5 = 12.5%.

![Table of hypothetical model chances that your next trades all lose, assuming independent trades with a fixed win rate. 60% win rate: 3 losses in a row 6.40%, 5 in a row 1.02%, 10 in a row 0.01%. 50% win rate: 12.50%, 3.13%, 0.10%. 40% win rate: 21.60%, 7.78%, 0.60%. Not market history or a forecast.](https://mindoverticks.com/img/posts/one-percent-rule-2026/inpost-streak-probabilities.webp)

Table of hypothetical model chances that your next trades all lose, assuming independent trades with a fixed win rate. 60% win rate: 3 losses in a row 6.40%, 5 in a row 1.02%, 10 in a row 0.01%. 50% win rate: 12.50%, 3.13%, 0.10%. 40% win rate: 21.60%, 7.78%, 0.60%. Not market history or a forecast.

Two things to keep in mind. First, this is the chance for your next few trades only. It is not the chance of seeing a streak somewhere in a long run of trades. Over hundreds of trades, a long streak somewhere along the way is far more likely than these numbers show. Second, real trades are not always separate, and win rates are not fixed. Losses can bunch together when the market changes. These chances also don't change the survival numbers above (90.4% and 34.9%).

## From 1% to a share count

- Account: $10,000. 1% of that is $100. That is your risk.
- Entry: $50.00. Stop: $48.00. So you risk $2.00 per share.
- Shares = dollar risk / stop distance = $100 / $2.00 = 50 shares.

![Four steps: account $10,000, risk 1% = $100, stop distance $50.00 - $48.00 = $2.00, position size $100 / $2.00 = 50 shares. If the stop fills at $48.00, the loss is about $100 (1%) before fees and slippage.](https://mindoverticks.com/img/posts/one-percent-rule-2026/inpost-share-count-1200x520.webp)

Four steps: account $10,000, risk 1% = $100, stop distance $50.00 - $48.00 = $2.00, position size $100 / $2.00 = 50 shares. If the stop fills at $48.00, the loss is about $100 (1%) before fees and slippage.

If all 50 shares exit at exactly $48, the price loss is $100: 50 × ($50 − $48). At a $47.50 fill it is $125 before costs. A wider planned stop requires fewer shares for the same planned dollar risk; moving the stop closer merely to allow more shares changes the trade being evaluated.

If a hypothetical $5 round-trip fee must fit inside the $100 budget, only $95 remains for the planned price loss. With a $2 stop distance and whole shares, round down to 47 shares: 47 × $2 + $5 = $99. This allowance still cannot guarantee the fill price.

Tool tip

## Size a trade with TradingView's Long and Short Position tools

*Disclosure: Some links are affiliate links. If you buy through them, MindOverTicks may earn a commission at no additional cost to you.*

The manual formula above is the lesson. If you want a chart to check your math, [TradingView](https://www.tradingview.com/?aff_id=1173794) has two drawing tools for it: **Long Position** (you buy, stop below entry) and **Short Position** (you sell short, stop above entry). Menus can differ a little by version and device.

**Draw the tool**

- Open a chart and find the left toolbar group with the forecasting and measurement tools (it looks like a ruler or a small long/short box).
- Pick **Long Position** for a buy or **Short Position** for a short sale.
- Click the chart at your entry price. A box appears with a green profit zone and a red stop zone.
- Drag the red zone's edge to your stop price. For a long, it goes below entry. For a short, it goes above.
- Drag the green zone's edge to your target, if you have one. The tool shows the reward-to-risk ratio.

**Set it to size the trade**

- Double-click the box (or right-click and choose **Settings**) to open the **Inputs** tab.
- Enter your **Account size**, for example 10,000.
- Set **Risk** to 1 and choose **%** as the unit (some versions let you enter risk as a dollar amount instead).
- Check **Entry price** and **Stop level/price** match your plan. You can type exact prices here.
- Read the **Qty** (quantity) shown on the box. For the ordinary-stock example, use point value 1, lot size 1 and sufficient leverage/capital allowance. Account $10,000, risk 1%, entry $50 and stop $48 give a risk-based size of 50 shares. Other instrument settings can change the result.

**Check it before you trade**

- Confirm the number by hand: dollar risk / stop distance ($100 / $2.00 = 50). If they don't match, check the risk unit, the lot size setting and the prices.
- Remember what the tool can't see: gaps, slippage and fees (next section). The box is a planning aid, not an order.

## Where it breaks

- **Gaps and slippage.** Once price reaches your stop, a stop order becomes a market order. In a fast market, your fill can be worse than your stop price ([Investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/stop-order)). Price can also jump past your stop overnight. Either way, you can lose more than 1%.
- **Trades that move together.** Say you hold five positions that are highly correlated, meaning they tend to rise and fall together. One move can hit all five. That is closer to one 5% bet than five 1% bets.
- **Big contract sizes.** In futures, one contract can risk more than 1% of a small account, even with a sensible stop. Then the trade is too big for the account. Moving your stop closer to make it fit defeats the point.
- **1% is an example, not an optimum.** A fixed percentage does not establish whether a strategy is sound or its risk is affordable. The number must be evaluated alongside possible loss size, costs, leverage and combined exposure.
- **It doesn't give you an edge.** Small risk helps you survive losing streaks. It can't turn a losing strategy into a winner. It only slows the losses.
- **Costs add up.** Commissions and fees are losses too. They matter more when your positions are small.

## How to think about it

Make the decision while you're calm, so you don't have to make it while you're upset. Picture a trader who loses three in a row. Now they want to double the next trade to get back to even. Research calls a related pattern the "break-even effect." After losses, a chance to break even feels especially attractive (Thaler & Johnson, 1990). A limit you wrote down in advance takes that choice away.

A quick check before each trade:

- Where is my stop, and why there?
- What is 1% (or my chosen limit) of my account right now?
- Does dollar risk / stop distance give a share or contract count I can actually trade?
- Do any of my open positions move together with this one?

If any answer is unclear, the trade isn't ready.

## Takeaway

- Planned risk is an estimate; actual execution and costs can make the loss larger.
- In the example, ten 1% losses leave about 90.4% of the account. Ten 10% losses leave about 34.9%.
- Deeper drops need much bigger gains to recover.
- Position size = dollar risk / stop distance.
- Gaps, correlated trades and contract size can break the rule. Check them before you enter.

The useful distinction is between choosing a loss budget and controlling a final loss. Sizing determines the first; execution, costs and combined positions also affect the second.

## Further reading

*Disclosure: Some links are affiliate links. If you buy through them, MindOverTicks may earn a commission at no additional cost to you. As an Amazon Associate, MindOverTicks earns from qualifying purchases.*

- Van K. Tharp, [*Trade Your Way to Financial Freedom*](https://www.amazon.com/dp/007147871X/?tag=mindovertic0e-20) (2nd ed., McGraw-Hill) on Amazon. Cited only for its chapters on position sizing. They treat sizing as its own decision, separate from entries and exits. No result or income outcome is implied.

## Sources and method

Tool reference: [TradingView: how position drawing tools calculate risk and quantity](https://www.tradingview.com/support/solutions/43000475660-how-to-use-long-and-short-position-drawing-tools/). This is documentation, not an additional affiliate recommendation.

- Method: every dollar figure is a calculated example. Streak chance = (1 - win rate)^k for the next k trades, assuming independent trades with a fixed win rate. Not the chance of ever seeing a k-loss streak in N trades (illustrative math, not market frequencies or a forecast). Ending balance = starting balance x (1 - risk)^losses. Recovery gain = 1 / (1 - risk)^losses - 1. Shares = dollar risk / stop distance. Results are rounded to the cent or to one decimal place. No market data or study statistics are used.
- [Investor.gov](http://Investor.gov) (U.S. SEC), ["Stop Order" glossary entry](https://www.investor.gov/introduction-investing/investing-basics/glossary/stop-order)
- Thaler, R. H., & Johnson, E. J. (1990). [Gambling with the House Money and Trying to Break Even: The Effects of Prior Outcomes on Risky Choice](https://doi.org/10.1287/mnsc.36.6.643). Management Science, 36(6), 643-660. doi:10.1287/mnsc.36.6.643

*No real account, instrument or period is shown. [Full Disclaimer](https://mindoverticks.com/terms/)*

**Keep reading:** [Markets](https://mindoverticks.com/markets/) for session context, and the [Disclaimer and terms](https://mindoverticks.com/terms/). Position sizing in plain numbers is planned as the next post. We'll link it once it is live. [Share on X](https://x.com/intent/post?url=https%3A%2F%2Fmindoverticks.com%2Fposts%2Fone-percent-rule%2F).
