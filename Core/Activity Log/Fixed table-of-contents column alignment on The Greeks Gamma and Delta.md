---
title: "Fixed table-of-contents column alignment on The Greeks: Gamma and Delta"
type: "Activity Log"
Action: "Handoff"
Bot: "Architect"
Database: "Posts"
Details: "Founder flagged misaligned TOC columns on Gamma. Cause: site template li margins (5.25px top) dropped at the column break, and 18.75px list padding let two-digit numbers overhang. Scoped CSS added to POST_GM and POST_DL (li top margin 0, 46px marker room). Worker version 9e25fad4 deployed; rollback 9ae93979. Verified at 904px (both columns start at the same y) and 375px (no overflow)."
Logged: "2026-11-07T02:12"
Record: "[[The Greeks Gamma]]"
notion_id: "4110ab4c572381478feccf45cdb82aaf"
---

# Fixed table-of-contents column alignment on The Greeks: Gamma and Delta


