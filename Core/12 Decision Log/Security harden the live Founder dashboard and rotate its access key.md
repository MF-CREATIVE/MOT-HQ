---
title: "Security: harden the live Founder dashboard and rotate its access key"
type: "12 Decision Log"
Area: "Site"
Date: "2026-10-28"
Decided by: "Founder"
Last edited: "2026-11-08T12:26"
Rationale: "Before the rebuild the dashboard's secret link sat in plain text in Notion, readable by every bot (all bots share one Notion connection). It is no longer stored in HQ. Proposed: rotate the access key now; then add a server-side passphrase check with lockout, a short-lived session instead of the URL, no-referrer and noindex headers, no third-party scripts, a read-only scoped integration token, and a private repo with branch protection and secret scanning. Work Orders: Dashboard hardening. Updated 2026-10-28: PIN step-up dropped because the dashboard is now read-only (see Founder dashboard is a read-only monitor). Risk: none to bots; the Founder re-bookmarks once."
Proposed by: "Architect"
Status: "Superseded"
notion_id: "4070ab4c5723816eb6a2c559178a1271"
---

# Security: harden the live Founder dashboard and rotate its access key


