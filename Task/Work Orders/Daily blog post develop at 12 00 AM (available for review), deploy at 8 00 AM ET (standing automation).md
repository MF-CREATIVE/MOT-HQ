---
title: "Daily blog post: develop at 12:00 AM (available for review), deploy at 8:00 AM ET (standing automation)"
type: "Work Orders"
Approval ref: "Founder direct instruction, 2026-11-08 1:17 PM ET: \"5:45am: Today's blog post gets created and is available for review. 8am: Today's blog post gets deployed to the site, whether it is reviewed or not.\" Earlier: 2026-11-04 7:49 PM ET \"At 7am, every day, create and post a new blog post.\"; 2026-11-05 \"This should always automatically deploy and does not require my verification.\"; 2026-11-06 6:37 AM ET \"develop at 6am and deploy at 8am\" (superseded by the 5:45 AM time)."
Assigned to: "BLOG-BOT"
Audited: false
Cold archive: false
Created: "2026-11-04T19:58"
Last edited: "2026-11-17T08:27"
Last touched by: "Architect"
Notes: "Standing order. Set Status to Blocked or Cancelled to stop new posts: every run reads this row first and does nothing unless it is In progress."
Reopened: false
Requested by: "Founder"
Reviewer: "Fresh independent agent each run; never the writer"
Risk tier: "Medium"
Status: "In progress"
Type: "Code"
notion_id: "40f0ab4c5723815d894acefabc7f360f"
---

# Daily blog post: develop at 12:00 AM (available for review), deploy at 8:00 AM ET (standing automation)

## Objective

One new article published on [mindoverticks.com](http://mindoverticks.com) each morning, without Founder involvement, under Blog Post, Content, Monetization, Visual, Review and Legal.

## Automation record (Automations 1.1, 1.6)

- **Owner:** MOT. **Runtime:** two Claude scheduled tasks created 2026-11-08 (Founder: "5:45am: Today's blog post gets created and is available for review. 8am: Today's blog post gets deployed to the site, whether it is reviewed or not."): "MOT 12:00am blog post: develop and stage" (trig_01XBznxEfGw1TVjEND1dudor; moved from 5:45 AM to 12:00 AM ET by Founder instruction 2026-11-16) and "MOT 8:00am blog post: deploy" (trig_012Z6ksaHrHCm3EegHMcFepp). Retired the same day: trig_01F9fVqJR2znBRXpSbypgprv (develop 5:44 AM) and trig_01HvHkCL2yms2n5Z9RhPDkau (deploy 8 AM). Steps: Runbook: Daily blog post (develop and stage) and Runbook: Daily blog post (deploy).
- **Schedule:** daily, America/New_York. Develop task at 12:00 AM: research, draft, two independent reviews, cover, the staged post file and staged record (YYYY-MM-DD.json) in KV mot-content, Posts row Ready, then a push notification to the Founder with the preview link so he can review it. Deploy task at 8:00 AM: publishes the staged post whether or not the Founder reviewed it (a Founder hold on the row still stops it), verifies live, sets Published. The same 8:00 AM run then shares the just-published article on X and pins it once on Pinterest (Founder, 2026-11-17: "Change this scheduled task to deploy and post to X at 8am" and "Update this to also post to pinterest"; steps: Runbook: Daily blog post (deploy) section 5). The separate 8:10 AM next-day X share ran for the last time on 2026-11-17 and is retired. Since 2026-11-10 the 8:00 PM X image post is not about the article: it is the daily book post, which any AI agent may make and post. Nothing staged by 8:00 AM means no deploy that day. Volume: at most one post per day.
- **Platforms:** Notion; Cloudflare official API (Worker mot-footer-xlink, Browser Rendering, KV mot-hq under the blog-tmp/ prefix only). Credentials: the connected Notion and Cloudflare connectors; no secret is stored here.
- **Log:** Posts row, a release record under the row, and one Activity Log entry per run.
- **Stop:** set this row to Blocked or Cancelled (both tasks read it first), or turn off the scheduled task(s). Turning off only the deploy task leaves posts staged and unpublished.
- **Rollback:** copy index.prev.json back to index.json and delete or restore the post file, as the deploy runbook describes.

## Done when, each run

Exactly one new post is live with a working Live URL; home, /posts/, RSS and sitemap list it; its card has the Pillar as kicker and 3 to 5 accurate data-tags, so /categories/ and /tags/ list it and the post shows its Filed under line; independent fact-check and editing passed; or the slot was skipped and the reason recorded.

## Stop conditions

Failed review after 2 revision rounds, Tier 3 content, material uncertainty, missing evidence, broken Worker anchors, or a failed live check. Cadence never beats quality: a failed post skips its slot. The run never overrides a quality block.

## Don't touch

Existing articles, DNS, routes, legal pages, protected HQ pages, X, Pinterest and Buffer (except the 8:00 AM deploy run's one X share and one pin of the article it just published).

## Known limits at setup, 2026-11-04

- The compliance gate (Legal 14) is NOT ACTIVE, so it runs as a manual checklist and no clearance is claimed.
- Reviewers are separate AI agents. No human review happens or is claimed.
- Worker version 104 (b0c58169-d24f-4165-b765-31f147ebf89b) is an undeployed write-path check, byte-identical to version 103. It took no traffic.
