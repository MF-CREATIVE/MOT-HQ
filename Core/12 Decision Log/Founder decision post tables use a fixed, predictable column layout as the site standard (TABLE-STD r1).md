---
title: "Founder decision: post tables use a fixed, predictable column layout as the site standard (TABLE-STD r1)"
type: "12 Decision Log"
Area: "Site"
Date: "2026-11-19"
Decided by: "Founder"
Last edited: "2026-11-19T11:04"
Rationale: "Founder 2026-11-19 11:01 AM ET, on the markets table in The Complete Trading Learning Path: 'Fix the formatting on this table, and make proper formatting be the standard, these tables come out odd too often.' Cause: post tables used the browser's automatic layout, so one long cell stretched its column and squeezed the others. Standard: templates/post.css TABLE-STD r1 sets table-layout fixed, a label first column of 24% (34% under 640px, with 14px text and label words never split mid-word) and the other columns sharing the rest equally, wrapping inside each column, numeric (.n) cells kept on one line. Writers keep cells short (a phrase, not a paragraph), at most 4 columns in prose tables, no stacked label/value cards. Applied in mot-content-staging; carried to production templates/post.css at go-live."
Proposed by: "Founder"
Status: "Decided"
notion_id: "41d0ab4c57238133ba30c2f1bedafa54"
---

# Founder decision: post tables use a fixed, predictable column layout as the site standard (TABLE-STD r1)


