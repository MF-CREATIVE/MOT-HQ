---
title: "Wrote 129 Market Statistics rows from fix2; held 156 for collisions or non-URL artifacts"
type: "Activity Log"
Action: "Bulk write"
Bot: "NOTION-BOT"
Database: "Market Statistics"
Details: "NOTION-BOT bulk write of QC-passed stats-1000-20261110-fix2 rows into Market Behavior & Statistics. Authority: MOT-BOT, 3:39 PM ET Nov 10, 2026. Source: /workspace/mot-hq/stats-1000-20261110-fix2/ (SHA256SUMS 8aa1428636691a9dce40ef0ec1deb5bf326650bcfa4485d900cd1a41415ec33c; sha256sum -c 184/184 OK). Batch has 285 rows. Wrote 129 rows that had no exact-title collision, no measure collision, and no possible fuzzy title match (similarity >= 0.9) versus live rows or within the batch, and whose Reproduction artifact and Source link were already http(s) URLs or blank. The first 30 of those 129 were written earlier this session and were confirmed still live (unique URLs, no title duplicates) before the remaining 99 were written from raw/payloads/batch-03..09.json. Pre-remaining-write live total: 306 (276 pre-existing + 30 already written), counted on Full Registry Audit view pagination to has_more=false (100+100+100+6). After all 129 writes: live total 405 unique URLs, Full Registry Audit pagination to has_more=false (100+100+100+100+5). All 129 written URLs are present. No title or URL duplicates in the live set. Held 156 rows. Category counts (a row may be in more than one): live measure collision 14; within-batch measure collision 6; possible fuzzy match 76; non-URL Reproduction artifact or Source link 138. Exclusive combinations: 14 live measure only; 4 possible fuzzy only; 66 non-URL only; 66 non-URL plus possible fuzzy; 6 non-URL plus possible fuzzy plus within-batch measure. No schema changes, no new select options, no deletes, no archives, no relation list replacements beyond what the CSV specified (no relations were set). Mapped properties on all 129 created pages were re-verified against the CSV with 0 mismatches. Packet: /workspace/mot-brain/team/notion/stats-write-fix2-20261110/."
Logged: "2026-11-10T15:55"
Record: "[[Market Behavior & Statistics]]"
Rows affected: "129"
notion_id: "4140ab4c572381f8b888c4a1d751845d"
---

# Wrote 129 Market Statistics rows from fix2; held 156 for collisions or non-URL artifacts

Bulk write of 129 QC-passed rows from `/workspace/mot-hq/stats-1000-20261110-fix2/` into Market Behavior & Statistics.

- Authority: MOT-BOT, 3:39 PM ET Nov 10, 2026, executed by NOTION-BOT.
- Source SHA256SUMS: `8aa1428636691a9dce40ef0ec1deb5bf326650bcfa4485d900cd1a41415ec33c` (184/184 OK).
- Live total after the write: 405, counted on the Full Registry Audit view to has_more=false (100+100+100+100+5).
- Held 156 of 285: live measure collision 14; within-batch measure 6; possible fuzzy match 76; non-URL artifact or source link 138 (counts overlap).
- No schema changes, no deletes, no invented select options.
