---
title: "Shipped dashboard bare-address setup page to production (PR #4)"
type: "Activity Log"
Action: "Created"
Bot: "Architect"
Database: "Page (non-database)"
Details: "Founder could not get in: the bare address returned only Not found and the access key was not held by the Founder. The root path now serves a public how-to page with an in-browser key generator (no secret, no requests, connect-src none). Other paths unchanged: 404, non-GET 405, 24-character key gate, read-only Notion allowlist. Verified: 30/30 tests, browser checks at 1280/400/375 px, and live on the deployed site (200 on root, 404 elsewhere, 405 on POST, key button works). Not verified: live Notion rows on the deployed app, because that needs the private link. Dashboard Work Orders stay In review; none marked Done."
Logged: "2026-10-28T18:44"
Record: "https://github.com/MF-CREATIVE/mot-hq-dashboard/pull/4"
notion_id: "4070ab4c572381868aa9cf2374da74b6"
---

# Shipped dashboard bare-address setup page to production (PR #4)


