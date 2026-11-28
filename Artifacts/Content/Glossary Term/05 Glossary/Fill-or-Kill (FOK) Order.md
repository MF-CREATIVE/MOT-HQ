---
title: "Fill-or-Kill (FOK) Order"
type: "05 Glossary"
Category: "Execution"
Handoff note: "2026-11-22 Claude review (Founder order): short definition checked against an opened source by an independent reviewer. Live on the /glossary/ hub as a short definition only; the full term page body is still unreviewed and not published."
Last edited: "2026-11-22T09:29"
Level: "Core"
Page type: "Own page"
Related terms: "Immediate-or-Cancel (IOC) Order; All-or-None (AON) Order; Partial Fill"
Short definition: "An instruction requiring immediate execution of the entire order; otherwise the whole order is canceled without a partial fill."
Slug: "fill-or-kill-fok-order"
Source: "https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14"
Status: "Published"
notion_id: "4110ab4c572381279e4afa9bad056f3d"
---

# Fill-or-Kill (FOK) Order

## Explanation

FOK combines an immediacy requirement with an entire-quantity requirement. If the whole requested quantity cannot execute under the order's price conditions immediately, none executes. That is different from IOC, which may retain a partial immediate fill and cancel the remainder.

It also differs from AON, where the entire-quantity requirement does not by itself require immediate execution. These distinctions come from the SEC OIEA stock-order bulletin and still need the broker's actual handling rules. The example supplies a simplified accessible quantity and does not model routing, quote changes or how a particular venue searches for a complete fill across prices.

## Hypothetical example

Hypothetical FOK buy for 100 shares at a $20 limit: only 60 shares are immediately executable under all stated conditions. The whole order cancels: 0 shares purchased, not 60 purchased with 40 canceled. If a full 100-share fill were instead immediately available at $20, its value would be $2,000 before fees.

## Related terms

Immediate-or-Cancel (IOC) Order; All-or-None (AON) Order; Partial Fill

## Existing full-guide context

Related reading in an existing opened guide: [Partial Fills: Why Your Order Can Execute in Pieces](https://mindoverticks.com/posts/partial-fills-explained/). Context only, not a dedicated guide for this term. Notion record: [[Partial Fills Why Your Order Can Execute in Pieces|Partial Fills: Why Your Order Can Execute in Pieces]].

## Evidence and review handoff

Source access/as-of date: November 7, 2026 (Eastern Time). Access date is not original publication or meaningful-update evidence.

Opened primary/authoritative source: [SEC Office of Investor Education and Assistance — Understanding Order Types, updated August 18, 2026](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-14).

Exact short matching passage: "must be executed immediately in its entirety; otherwise, the entire order will be canceled".

Scope and limitations: U.S. stock-order concept only; no cross-venue matching or broker implementation established. Full quantity and price tests stipulated.

Source supports the stated mechanism or concept within these limits. Numerical inputs and examples are stipulated hypothetical illustrations, not source market data, independent empirical reproduction or performance evidence.

Duplicate/concept review: No same concept, alias or bundled component identified in the known55 index; semantic review also performed.

Batch new-25-02, DATA-BOT author. Status Draft. Copy and independent factual/source review pending; author does not self-clear these gates. No publication, deployment, affiliate insertion or reviewer approval is represented. Owner/Last touched by remain unset because DATA-BOT is not an allowed schema option; no schema change made.

Local duplicate check uses the complete historical known55 ID/term/slug index plus serialized successful receipts. Stephen accepted that unknown external additions cannot be detected. MOT reports other writers review-only and no known additions/renames since 12:32:53 PM Eastern Time; this is coordination context, not a fresh live inventory or guarantee. Full database reconciliation is required before declaring 250.
