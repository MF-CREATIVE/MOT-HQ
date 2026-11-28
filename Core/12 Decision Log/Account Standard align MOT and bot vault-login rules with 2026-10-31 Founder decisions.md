---
title: "Account Standard: align MOT and bot vault-login rules with 2026-10-31 Founder decisions"
type: "12 Decision Log"
Area: "Ops"
Date: "2026-10-31"
Decided by: "Founder"
Last edited: "2026-11-04T17:50"
Rationale: "The body says MOT may not touch the vault and that owner logins stay with the Founder. That conflicts with Founder decisions [[Founder authorization MOT may log into and use existing MOT accounts]] and [[Credential isolation GrokBot bots share one vault and computer, so keep critical credentials out of it]]. The Cloudflare open item is also stale. Diff: [[V2-MIG-03 SOP body diffs (proposal, 2026-10-31)]], section 6."
Proposed by: "MOT"
Status: "Decided"
notion_id: "40a0ab4c5723812784c1c13e86869d60"
---

# Account Standard: align MOT and bot vault-login rules with 2026-10-31 Founder decisions

Decided 2026-11-04 (Founder, applied by the Architect): Account (was Account Standard) now carries both 2026-10-31 decisions: MOT may use existing accounts whose credentials the Founder placed in the vault; critical-account passwords also live in the Founder's own password manager; agents on one runtime share a vault and are not a security boundary. The Cloudflare item now reads as not recorded.
