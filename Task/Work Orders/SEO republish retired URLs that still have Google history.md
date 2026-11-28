---
title: "SEO: republish retired URLs that still have Google history"
type: "Work Orders"
Assigned to: "MOT"
Audited: false
Cold archive: false
Created: "2026-11-07T02:39"
Due: "2026-11-21"
Evidence level: "V3 verified"
Last edited: "2026-11-07T02:43"
Last touched by: "Architect"
Notes: "Cancelled 2026-11-07 by Founder: do not restore the retired URLs right now. The 301s (Worker v184) were removed in v185; the Posts slug changes were reverted. URL list below kept for reference only."
Reopened: false
Requested by: "Architect"
Risk tier: "Medium"
Status: "Cancelled"
Type: "Data / Notion"
notion_id: "4110ab4c5723818c8f0ff1374e9d801a"
---

# SEO: republish retired URLs that still have Google history

## Why

The Oct 26 restart turned indexed post URLs into 404s, against the Site migration invariant (keep or 301 indexed URLs). Search Console, last 28 days to Nov 4: 643 impressions, 0 clicks, average position 35.8; most of it on retired URLs.

## Retired URLs still getting impressions (slug, impressions, avg position)

| Slug | Impr. | Pos. | Route |
| --- | --- | --- | --- |
| order-types | 485 | 39.0 | Posts row set (Market, Limit and Stop Orders) — publish next |
| price-and-time-in-trading | 27 | 6.4 | New Posts row |
| market-structure-trading | 21 | 19.0 | New Posts row |
| 24-hour-market-clock | 17 | 11.3 | 301 to /posts/globex/ (live) |
| auction-market-theory-explained | 16 | 58.4 | New Posts row |
| wyckoff-method-explained | 7 | 58.1 | New Posts row (ICT/Wyckoff series rules apply) |
| candlestick-basics | 6 | 8.7 | Posts row set (Reading a Candlestick) |
| trading-discipline-tips | 5 | 55.2 | Later |
| fomo-in-trading | 3 | 6.7 | New Posts row |
| stop-placement | 3 | 38.7 | Fold into ATR Stops idea; use this slug |
| how-to-handle-a-losing-streak-in-trading | 3 | 62 | 301 to /posts/one-percent-rule/ (live) |
| how-to-stop-revenge-trading | 3 | 79.3 | Later |
| position-sizing | 2 | 18.5 | 301 to one-percent-rule now; Posts row set |
| reading-volume, how-to-stop-overtrading, price-action-trading-guide | 1 each | — | Later |

## Rules

- Publish at the original slug; never redirect to a page that does not answer the same query (Google treats that as a soft 404).
- On publish: add the slug to the Worker isPost list (it is excluded from the GONE 404 rule), and if the slug is in MOVED301, delete that entry.
- Quality bar unchanged: each must beat the current top results; no thin rewrites.

## Done when

Every slug above is published, 301'd to a true equivalent, or marked Killed on purpose; URL Inspection shows each published one indexed.
