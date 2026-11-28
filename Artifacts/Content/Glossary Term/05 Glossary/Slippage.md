---
title: "Slippage"
type: "05 Glossary"
Category: "Execution"
Handoff note: "2026-11-07 Architect: fact-checked (CME liquidity article ties slippage to liquidity and transaction costs), edited, published at /glossary/slippage/ (Worker v190)."
Last edited: "2026-11-07T03:02"
Last touched by: "Architect"
Level: "Core"
Owner: "Glossary Editor"
Page type: "Own page"
Related terms: "Market Order; Liquidity; Bid–Ask Spread; Stop Order; Transaction Costs"
Short definition: "Difference between an expected or requested execution price and the actual fill price."
Slug: "slippage"
Source: "https://www.cmegroup.com/education/articles-and-reports/how-traders-measure-liquidity.html"
Status: "Published"
notion_id: "4080ab4c572381768670d24853d24c6a"
---

# Slippage

## Explanation

Slippage occurs when an order fills at a different price from the one expected. It can be favorable or unfavorable, though traders usually focus on adverse slippage. Causes include rapid price movement, thin liquidity, large order size, wide spreads, and stop orders triggering during a gap or news event. Slippage is separate from commissions and can make backtests that assume perfect signal-price fills look unrealistically profitable. Its size varies by instrument, time, order type, and conditions.

## Hypothetical example

A stop-market exit triggers at 4,500.00, but the next available bids are 4,499.75 and 4,499.50. The fill may be below the trigger.

## Practical use

Track actual fills against intended prices and use realistic slippage assumptions in testing. A stop price is a trigger, not a guaranteed fill.

## Related terms

Market Order; Liquidity; Bid–Ask Spread; Stop Order; Transaction Costs
