---
title: "Content reset cleanup: dead Worker code removed on live and staging"
type: "Activity Log"
Action: "Bulk write"
Bot: "Architect"
Database: "Page (non-database)"
Details: "Founder instruction 2026-12-20. Worker mot-footer-xlink: deployed version cdb71a09-6c15-46a6-834e-005857a6d03f (CONTENT-RESET r3; rollback 09221bfb-5179-40ef-8e36-5622ac4826e6). Removed the Markets Session Desk block, Market Pulse, the old categories page data and other unreferenced declarations (174 top-level declarations; source about 1.10 MB to 0.64 MB); the old /categories/ shell is kept as an empty main because /search/ renders inside it. Removed the Worker's 15-minute cron trigger. Deleted KV key mkd-live/all-v1 (Markets data) from mot-content and mot-content-staging. Worker mot-staging: deployed version bbdf344c-4dd6-440e-99ad-4f35ab76e5ef (rollback 7bb3c56e-5878-4b72-9eee-fffdee12b89f) with the same reset and cleanup; STG_KEY kept. Live checked page by page against the previous version (home, posts, glossary index and term, about, terms, contact, search, sitemap, RSS, llms.txt, 404, 410s): identical output. Staging checked only as far as the access gate (401) and robots.txt; pages behind the key were not viewed. Left in place: post-specific SEO tables in the Worker (SEO_DIMS, R4_META, SEO_GK_ALT), KV bookshelf images, site-pool and history/templates, Worker mot-market-calendar and its KV namespace."
Logged: "2026-12-20T14:45"
Record: "[[Site]]"
Rows affected: 2
---

# Content reset cleanup: dead Worker code removed on live and staging
