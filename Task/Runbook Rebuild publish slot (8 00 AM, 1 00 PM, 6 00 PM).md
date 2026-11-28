---
title: "Runbook: Rebuild publish slot (8:00 AM, 1:00 PM, 6:00 PM)"
notion_id: "41d0ab4c57238102a407e1878d74304e"
---

# Runbook: Rebuild publish slot (8:00 AM, 1:00 PM, 6:00 PM)

> **Cutover 2026-11-28.** Notion is retired. Every Notion read or write in this runbook now means the matching note or folder in this repo (`AGENTS.md`, Notion → vault translation), committed to GitHub. Images and video: Fal only. Code: OpenCode only.

Scheduled jobs "MOT rebuild: publish 8:00 AM / 1:00 PM / 6:00 PM". Each run publishes at most ONE Ready article to [mindoverticks.com](http://mindoverticks.com). Authority: Founder editorial-rebuild directive (GO AHEAD 2026-11-18) and the separate live authorization "PUBLISH LIVE, DEPLOY THE REBUILT SITE". These jobs stay disabled until that authorization is recorded in the Work Order "Editorial rebuild 2026-11". Maximum three articles per calendar day in America/New_York, enforced here.

## 0. Read first

The Work Order "Editorial rebuild 2026-11" (live-authorization flag, holds). Content Store (Publish, Revise and Roll back procedures). Blog Post release rules. Site invariants.

## 1. Stop checks

1. Live authorization not recorded, or a Founder hold: stop.
2. Count Posts rows Published with a Publish date today (ET). Three or more: stop.
3. Find the Posts row with Status Ready and Publish date equal to this slot. None: the slot stays unfilled; never pull a later item forward and never backfill a missed slot. Its staged file must exist in mot-content-staging at staged/{slug}.md.
4. Re-check the row's review evidence (two independent PASS results recorded in its Review section). Missing: Held, stop.

## 2. Publish (Content Store procedure, production)

1. Read staged/{slug}.md from mot-content-staging; drop preview_token; set published and modified to the actual publish time in ET with offset.
2. Copy every image the post references from staging assets/ to production mot-content (316851d8299e460cac1ddf8030fa5288) under the same key with its metadata; never overwrite an existing production key.
3. Copy index.json to index.prev.json, write posts/{slug}.md, rebuild index.json from every posts/*.md header.
4. Purge home, /posts/, /index.xml, /sitemap.xml, the category page and the post URL. Wait about 2 minutes and verify the live URL (200, title, cover, table of contents), the home card, RSS and sitemap.
5. Any failure: Roll back per Content Store, Status Held with the reason, report.
6. Mirror into staging: write the same posts/{slug}.md and rebuilt index.json into mot-content-staging and delete staged/{slug}.md there, so staging always equals production plus pending items.

## 3. Connect the library

If the post belongs to a learning path whose hub is live, revise the hub (Revise procedure: history copy first) so the lesson changes from Coming soon to a link, and update the previous lesson's next-lesson navigator. If the post is a path hub, revise The Complete Trading Learning Path so that path links to it. Wording-only link updates do not change modified dates.

## 4. Record and report

Posts row: Published, Live URL. Series row: link the post, Status Running once its hub is live. Activity Log. Short plain report: what went live, checks run and results, anything held. Never claim a check you did not run. Social sharing is not part of this job until the Founder decides it.
