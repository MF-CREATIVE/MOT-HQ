---
title: "Knowledge"
notion_id: "4070ab4c5723819dac3dd31c0199f0e5"
---

# Knowledge

`class Knowledge extends Artifacts` — the reference material behind content and business decisions. Instances: Library Sources, Market Behavior & Statistics, 05 Glossary (definitions). Subclass: [[Market Statistic]].

## Methods: retrieve() override

Search the canonical database directly, open the exact record, then follow only direct evidence links. The views below show original records, so nothing needs synchronizing. A view is a locator, never proof. Search before creating; a source appears once. The legacy Knowledge Index is retired: never query or maintain it.

| Layer | Holds | Owner |
| --- | --- | --- |
| MOT-HQ classes | Canonical rules, specs, decisions | Founder, MOT |
| Library Sources, Market Statistics, Glossary | Sources, findings, definitions | Research |
| Agent memory | One-line pointers and the most-used distilled principles | MOT |

Agent memory never holds a different version of a rule. If they differ, Notion wins.

## Attributes: pipeline

To acquire → Reading → Notes drafted → Distilled → In agent memory. A replaced source is Superseded, never deleted.

**Distilled note** (page body of each source): (1) title, author or publisher, edition or URL, date accessed; (2) 10 to 20 key principles in our words, each with a chapter or section reference; (3) how we apply this at MindOverTicks; (4) what to ignore: outdated, wrong for us, contested; (5) best short quote, optional, under 15 words, attributed.

## Invariants

- **Copyright:** our own notes and at most one short quote per source. Full texts only if legally owned, as private reference, never reproduced. Writers draft from source packs.
- **Freshness:** legal, platform-rule and SEO documents re-checked quarterly with the date noted. Books do not need this.
- **Quality:** primary and authoritative sources first. A blog post is never the canonical source for a rule. Read legal sources; never paraphrase a law from memory.
- **No orphan numbers.** Every statistic carries its market, sample period, source link and caveats. If Market or Sample / period says "confirm," the row is not ready to cite.
- **Verification levels:** Verified at source (read on the primary or authoritative page), Seen in secondary source (check the primary before publishing), Needs replication (weak or old; recompute from raw data first).
- **Statistics describe the past; they never predict.** Re-check before every publish; intraday and market-structure numbers drift.
- **Our own numbers beat borrowed ones.** When a statistic matters (time-of-day highs and lows, first-hour range breaks), recompute it from raw data with published code, verify independently, and it becomes an original "numbers nobody posts" piece.

## Attributes: domains

Names match the Domain select. Add domains by Decision Log row.

| Domain | Use it for | Re-check |
| --- | --- | --- |
| Trading & Markets | Posts, glossary terms, X posts. Books by Topic; official docs for rules, specs, data methods | Books never; official docs quarterly |
| Site Building & SEO | Site, performance, accessibility, search rules, hosting | Quarterly |
| Social Media | Platform rules and writing craft | Rules quarterly; books never |
| Revenue | Affiliate terms, disclosure rules, offers | Terms and rules quarterly; books never |
| Business | Strategy, running an agent-run company | Never |
| Web Design | Layout, charts, typography | Never |
| Legal (VA) | Binding rules for an online business, Virginia | Quarterly |

**Topic to Pillar** (a working map, not a rule).

| Pillar | Library Topics to pull |
| --- | --- |
| Markets & Instruments | Futures & Commodities · Fixed Income & FX · Options & Volatility · Investing Classics |
| Market Structure | Market Structure · Volume & Order Flow |
| Price Action & TA | Technical Analysis · Day & Swing Trading |
| Economics & Data | Macro & Central Banking |
| Theory & Quant | Systematic & Quant · Statistics & Probability · Options & Volatility |
| Risk & Execution | Risk & Money Management |
| Trading Psychology | Psychology & Behavioral |
| History & People | Market History · Traders & Biography |
| Tools | No Topic yet. A software review cites vendor documentation; add it as a Website source |

**Row conventions.** Source: exact published title. Author / Publisher: authors joined with &, three or more by commas; official docs, the publisher. Link: required for Official doc, Website, Paper, Course. Why it's here: one line starting with what we get from it. Re-check: Quarterly for legal, platform-rule, SEO or data-method; Never for books. Topic: set on every Trading & Markets row. Amazon checkboxes: Monetization rule 6.

## Instances and children

[[Library Sources]]

[[Market Behavior & Statistics]]

[[Market Statistic]]

[[Source Directory]]

[[Market Behavior & Statistics|Untitled]]

[[Library Sources|Untitled]]
