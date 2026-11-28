---
title: "Moneyness"
type: "05 Glossary"
Category: "Options"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer; definition corrected; source link replaced. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:30"
Level: "Basics"
Page type: "Own page"
Related terms: "Strike Price; Intrinsic Value; Call Option; Put Option"
Short definition: "The relationship between an option's strike price and its underlying price, used to classify it as in, at or out of the money."
Slug: "moneyness"
Source: "https://www.cmegroup.com/education/courses/introduction-to-options/calculating-options-moneyness-and-intrinsic-value"
Status: "Published"
notion_id: "4110ab4c572381e1937bc5b64a56b7c5"
---

# Moneyness

## Explanation

Moneyness answers where the underlying sits relative to the strike, not whether buying the option made money. A stock call is in the money when the stock is above its strike; a stock put is in the money when the stock is below its strike. At-the-money describes equality or proximity under the convention being used, so a screen's classification needs context.

The premium includes more than this price relationship. A call can finish in the money and still lose money after its purchase premium. Use the same underlying, timestamp and contract terms when comparing labels; do not confuse a moneyness label with a forecast.

## Hypothetical example

Hypothetical stock at $103: a $100-strike call is $3 in the money, while a $100-strike put is out of the money. If that call was bought for $4 per share and expires with the stock at $103, its $3 payoff leaves a $1-per-share loss before fees.

## Related terms

Strike Price; Intrinsic Value; Call Option; Put Option

## Existing full-guide context

Related reading in an existing opened guide: [The Greeks: Five Letters Behind Every Option Move](https://mindoverticks.com/posts/options-greeks/). Context only, not a dedicated guide for this term. Notion record: [[The Greeks Five Letters Behind Every Option Move|The Greeks: Five Letters Behind Every Option Move]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). Access date is not original publication or meaningful-update evidence.

Opened primary/authoritative source: [OCC Options Industry Council — What is an Option?](https://www.optionseducation.org/optionsoverview/what-is-an-option).

Exact short matching passage: "A call option is in-the-money if the current market value of the underlying stock is above the exercise price".

Scope and limitations: Stock-option classification and expiration arithmetic only. At-the-money proximity conventions vary; no probability or profitability inference.

Source supports the stated mechanism or concept within these limits. Numerical inputs and examples are stipulated hypothetical illustrations, not source market data, independent empirical reproduction or performance evidence.

Duplicate/concept review: Distinct classification relationship, not another definition of the existing dollar-valued Intrinsic Value; do not split ITM/ATM/OTM as filler.

Batch new-25-02, DATA-BOT author. Status Draft. Copy and independent factual/source review pending; author does not self-clear these gates. No publication, deployment, affiliate insertion or reviewer approval is represented. Owner/Last touched by remain unset because DATA-BOT is not an allowed schema option; no schema change made.

Local duplicate check uses the complete historical known55 ID/term/slug index plus serialized successful receipts. Stephen accepted that unknown external additions cannot be detected. MOT reports other writers review-only and no known additions/renames since 12:32:53 PM Eastern Time; this is coordination context, not a fresh live inventory or guarantee. Full database reconciliation is required before declaring 250.
