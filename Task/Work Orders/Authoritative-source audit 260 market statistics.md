---
title: "Authoritative-source audit: 260 market statistics"
type: "Work Orders"
Assigned to: "MOT"
Audited: false
Cold archive: false
Created: "2026-10-30T06:44"
Evidence level: "V1 unverified"
Last edited: "2026-11-03T21:05"
Last touched by: "Research Lead"
Notes: "Audit all 260 canonical Market Behavior & Statistics records against the Authoritative Market Data Source Directory. Do not treat source-family assignment as verification. For every record: inspect exact source and claim; match instrument/universe, venue, session/timezone, dates, units, numerator/denominator, N and method; select audit status; preserve source/version/vintage; update Handoff note with exact source citation and limitations. Use primary repositories where they actually cover the measure: CME DataMine for CME futures; SEC MIDAS for US equity structure; Cboe for options/volatility and exchange volume; FRED/ALFRED, New York Fed and OFR for macro, rates and repo; CFTC for derivatives positioning; FINRA for retail/broker data; other exchanges/regulators and original academic/industry datasets as appropriate. Keep SPX/SPY/QQQ, ES/NQ, single-stock, options and consolidated-equity data distinct. Do not mark Reproduced without independent calculation from raw data."
notion_id: "4090ab4c5723815ebfd3c7d01ef45295"
---

# Authoritative-source audit: 260 market statistics

Progress at 2026-10-30: 260 records total; 43 Primary source matched; 3 Primary source unavailable; 1 Stale / superseded; 4 explicitly Not assessed; 209 blank source-audit statuses; 213 remain in the live queue. Status subtotals are arithmetic from the last successful aggregate count plus 10 confirmed page updates because a fresh SQL aggregate recount was blocked by the Query Data Source allowance. The saved Source Audit Queue view was paginated (100 + 100 + 13) and confirms 213 queue records. Source-family assignments exist on 51 records and are navigation hints only. None of the 43 matched records has been independently reproduced by this audit.

The original 22 source checks remain: 10 CME 2025 annual/Q4/December volume records; 6 Cboe August 2026 volume records; one Federal Reserve Z.1 Q2 2026 equity-holdings record; one New York Fed ES overnight-drift study; and four earlier records (SEC 2015 LULD, SEC/CFTC May 2010 E-Mini event, JPX 2025 night-session activity, SIFMA 2025 equity capitalization).

The subsequent 14 existing-record checks added: two Chague et al. Brazilian equity-index futures day-trader findings; Lucca–Moench pre-FOMC drift paired with Kurov et al.'s finding of disappearance after 2015; a second New York Fed ES final-hour relative-signed-volume dispersion finding; TradeIntel's dated SPX high/low timing table (held from trade use due missing N/feed/raw data and SPX-vs-ES scope); SEBI FY26 individual equity-derivatives loss incidence; four FINRA Foundation 2024 NFCS survey findings (trading frequency, under-35 options/margin use, recent investor entry, and risk appetite); two Barber et al. Taiwan day-trader skill/persistence findings; and two Odean disposition-effect findings.

One new ES-specific record was added: Onur, Roberts & Tuzun (2023), passive liquidity demand and ES price impact. It is source-matched and marked Educational context only. The study uses historical 2015–2016 non-public CFTC account-level audit-trail data; do not treat it as a directly observable or standalone retail signal. The 155,394 N is from the FEDS 2017 version and requires confirmation against the final publication before external quoting.

10 additional existing intraday records were audited on 2026-10-30 with ES/NQ transferability as the priority. Six were marked Primary source matched: two Heston, Korajczyk & Sadka (2010) NYSE-stock periodicity records; two Berkman, Koch, Tuttle & Zhang (2012) stock overnight/open-to-close records; Lou, Polk & Skouras (2019) CRSP value-weighted stock-index decomposition; and the SEC/CFTC May 6, 2010 equity/ETF extreme-price event. Three were marked Primary source unavailable: Harris (1986) and two Gao et al. (2018) SPY ETF records, where only secondary abstract-level evidence was accessible. One early CXO summary of a 2014 Gao draft was marked Stale / superseded. Berkman records now include 3,268 trading days, the daily valid-firm range, TAQ/CRSP sources, quote definitions and calculation method. These equity/ETF records are explicitly not ES/NQ futures probabilities. The intraday queue returned no unassessed record explicitly scoped to ES or NQ futures; existing direct ES research includes the New York Fed overnight-drift studies and Onur et al. (2023).

For each remaining record, audit exact claim and primary source, not just domain. Group work by unique source URL/institution/instrument to reduce redundant lookup, but update every record individually. Preserve values and history; correct errors with an explicit handoff note. Record unsupported, stale, secondary-only, inaccessible and scope-mismatched items explicitly. Final output: per-record disposition, counts by audit status/source family, material corrections, duplicate/stale clusters, missing metadata, and unresolved replication queue. Keep Status In progress until all 260 are reviewed; then request independent QA before marking complete.
Output: [[Source Directory]]
Reopened: No
Requested by: Founder
Status: In progress
Type: QA

## Routing reconciliation — 2026-11-03

Former assigned role: Research Lead. Current accountable triage: MOT. Functional route: Ledger. Status, original scope, deliverables and evidence are preserved. MOT must assign a bounded authorized executor and independent reviewer before further work; this change does not certify or activate an agent or expand any grant.
