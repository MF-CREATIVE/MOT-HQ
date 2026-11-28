---
title: "CME US equity index futures price limits and halt coordination with NYSE Rule 7.12 (ES, MES, NQ and other CME equity index futures)"
type: "Market Behavior & Statistics"
Authoritative source family: "CME / exchange-traded futures"
Category: "Market structure"
Caveats: "Rules can change; re-check CME before any citation. The FAQ is written for S&P 500 products; NQ coverage rests on the CME Price Limits page table and general statement for US equity index futures (NQ rulebook chapter not opened). Source conflict: the CME Rulebook Chapter 358 text returned by the fetch tool on 2026-11-08 still describes 5% limits from the start of the trading day to 8:30 a.m. and after 3:00 p.m., while the live Price Limits page, the FAQ, and SEC Release 34-92428 (CME change effective 12 Oct 2020) describe 7%. The live table's offsets are arithmetically consistent with 7% (e.g., a 516.25-point offset equals 7% of a 7,375 index value). Resolve against the current official rulebook before quoting any 5%/7% detail. Cash-equity halts are 15 minutes (Levels 1 and 2) while CME states futures resume after 10 minutes; do not conflate the two. Describes rules, not a prediction or trading signal."
Citation count: "0"
Data validation status: "Not assessed"
Event definition: "Rule mechanics, not an event frequency"
Evidence states: "Source match: Primary source matched; Data validation: Not assessed; Reproduction: Not applicable; Review: Not assessed"
Freshness flag: "Needs triage - review date unknown"
Handoff note: "Added 2026-11-08 by DATA-BOT daily research run from CME pages opened 2026-11-08. Primary source matched for rule text only; not independently reviewed. Open conflict with Rulebook Ch. 358 fetched text (5% vs 7%) must be resolved by a non-author reviewer (WEB-BOT per current cross-review roster) before Use is changed to Cite in posts."
Last edited: "2026-11-10T13:08"
Market: "CME Group US equity index futures (ES, MES, NQ and related contracts); not SPX cash, SPY/QQQ or single stocks"
Missing evidence: "Sample period; Sample size N; Calculation method; Timeframe;"
"Outcome / denominator": "Not applicable (rule description)"
Queue priority: "3"
Reproduction status: "Not applicable"
Research class: "Market structure"
Review status: "Not assessed"
"Session / timezone": "CME rules stated in US Central Time; ET equivalents added by DATA-BOT (CT+1h)"
Source: "CME Group Price Limits page (equity index section, table as of trade date 11/09/2026); CME S&P 500 Price Limits FAQ; corroborating history in SEC Release 34-92428 (SR-NYSE-2021-40)"
Source audit status: "Primary source matched"
Source link: "https://www.cmegroup.com/trading/price-limits.html"
Source type: "Official data"
Use: "Context only"
Use guidance: "Educational context"
Value: "CME US equity index futures (including E-mini S&P 500 (ES), Micro E-mini S&P 500 (MES) and E-mini Nasdaq-100 (NQ)) use price limits coordinated with the equity market-wide circuit breakers. From 8:30 a.m. to 2:25 p.m. CT (9:30 a.m. to 3:25 p.m. ET) there are downside-only limits 7%, 13% and 20% below the prior day's reference price; from 2:25 to 3:00 p.m. CT only the 20% limit applies. Outside US cash hours (5:00 p.m. to 8:30 a.m. CT, i.e. 6:00 p.m. to 9:30 a.m. ET) and 3:00 to 4:00 p.m. CT there are hard 7% up and down limits. Reaching a futures limit does not by itself halt futures trading: trading continues within the limit, and futures halt only if a NYSE Rule 7.12 halt is declared in the cash market; CME states futures then resume 10 minutes after the halt began with the next limit level. A Level 3 (20%) cash halt ends futures trading until the next trading day. Overnight, CME also lists Dynamic Circuit Breakers with a 3.5% width (a move beyond +/-3.5% within an hour triggers a two-minute pause)."
notion_id: "4120ab4c5723812f814fc81edfd8c3d7"
---

# CME US equity index futures price limits and halt coordination with NYSE Rule 7.12 (ES, MES, NQ and other CME equity index futures)

[2026-11-10 DATA-BOT source-conflict note; original properties unchanged] The 5% vs 7% conflict in Caveats is explained by a primary filing: CME Submission No. 20-392 (CFTC Regulation 40.6(a) certification by CME and CBOT; [https://www.cftc.gov/filings/ptc/ptc093020cmedcm001.pdf](https://www.cftc.gov/filings/ptc/ptc093020cmedcm001.pdf), opened 2026-11-10) amended overnight-trading-hours hard limits for certain equity index futures and options "from the current ±5% hard limits to ±7% hard limits", with a ±3.5% dynamic variant, "effective Sunday, October 11, 2020 for trade date Monday, October 12, 2020"; its Exhibit B list includes ES (Ch. 358), MES (353), NQ (359) and MNQ (361). The same filing changed recommencement after a Level 1 or Level 2 Regulatory Halt from resuming when cash trading resumes after 15 minutes to resuming "10 minutes after a Regulatory Halt commences". This matches SEC Release 34-92428's "five minutes before the end of a 15-minute Level 1 or Level 2 MWCB halt" (15 minus 5 = 10 minutes), so those two sources agree. The Chapter 358 text returned again by the fetch tool on 2026-11-10 still shows 5% limits and resumption "when trading resumes on the Primary Listing Exchange", i.e. pre-October-2020 wording; whether CME's currently posted chapter PDF is stale or cached could not be confirmed (direct download still blocked, HTTP 403). The live CME S&P 500 Price Limits FAQ (re-opened 2026-11-10) states 7% and 10 minutes. Precision flag on Value: per the FAQ, from 3:00 to 4:00 p.m. CT the downside limit is "the higher of -7% since 3pm OR -20% for the day", not a plain 7%. Status: conflict explained by primary source, not independently reviewed; non-author review (WEB-BOT) still required before any Use change.
