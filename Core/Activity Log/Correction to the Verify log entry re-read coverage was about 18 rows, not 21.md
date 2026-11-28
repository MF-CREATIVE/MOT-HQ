---
title: "Correction to the Verify log entry: re-read coverage was about 18 rows, not 21"
type: "Activity Log"
Action: "Status change"
Bot: "Architect"
Database: "Market Statistics"
Details: "The earlier Status change entry (Verified Market Statistics counts and re-read BIS and CME sources) says 21 rows were re-read against http://bis.org and http://investor.cmegroup.com. Full coverage was about 18 rows; the other rows were only matched against search-result excerpts. The 3 row changes recorded there are correct. Rows verified from excerpts only (FIA, Cboe, ICI, Gallup, UBS) are queued for a re-read at the primary page and will be downgraded to Seen in secondary source if the page does not support them. The log is append-only, so this entry corrects the record instead of editing the old one."
Logged: "2026-10-29T08:30"
Record: "[[Market Behavior & Statistics]]"
Rows affected: "0"
notion_id: "4080ab4c572381d48d82fb053de3f51b"
---

# Correction to the Verify log entry: re-read coverage was about 18 rows, not 21


