---
title: "Staged Gmail access for the dashboard Inbox"
type: "12 Decision Log"
Area: "Ops"
Last edited: "2026-10-28T17:36"
Rationale: "Stage 1 only: a Gmail connection may be considered if the Founder approves it and its read-only scope is verified. The dashboard may read inbox counts and message content but must never modify Gmail or send messages. Stage 2 write actions (flag, mark read, save draft) are incompatible with the Founder-approved read-only dashboard and are removed. Until read-only Gmail access is actually connected and tested, the Email panel must show 13 Dashboard Feeds data or Not connected, never imply that live inbox data is available."
Proposed by: "Architect"
Status: "Open"
notion_id: "4070ab4c572381a19861ddbc97520a60"
---

# Staged Gmail access for the dashboard Inbox


