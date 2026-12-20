---
title: "Content reset live: all posts deleted, Markets, Resources, Categories and Tags removed"
type: "Activity Log"
Action: "Bulk write"
Bot: "Architect"
Database: "Page (non-database)"
Details: "Founder instruction 2026-12-20, permanent, no backup. Worker mot-footer-xlink: deployed version 61fdf7b0-9920-42db-8899-cd0ae321218b (CONTENT-RESET r1; rollback version ed8336eb-8459-4026-aacd-4a2c9d6adadb restores pages and widgets but not posts). It empties the baked post and category data (HIER_DATA categories, posts, search_index; HIER_HOME_POSTS; HIER_HOME_MOST_VISITED), which removes Market Pulse and Most visited from home; returns 410 for /markets/, /resources/, /categories/, /tags/, every /posts/<slug>/ and /api/pulse.json; strips links to those from every page, the sitemap and llms.txt; retires the 15-minute Markets data cron. KV mot-content: deleted 342 keys (posts/, staged/, drafts/, history of each, backup/, covers, in-post images, pins, social images, index.prev.json); index.json and drafts/index.json reset to empty. KV mot-content-staging: deleted 117 keys the same way; index.json reset. Kept: fonts, templates, glossary, draft-placeholder cover, bookshelf images, mkd-live, site-pool. Not touched: mot-staging Worker code, KV namespace mot-backup-20261119-prereset, Buffer queue. Verified live: home shows Recent posts / Coming soon; removed pages return 410; RSS has no items; sitemap lists 32 URLs."
Logged: "2026-12-20T14:10"
Record: "[[Site]]"
Rows affected: 459
---

# Content reset live: all posts deleted, Markets, Resources, Categories and Tags removed
