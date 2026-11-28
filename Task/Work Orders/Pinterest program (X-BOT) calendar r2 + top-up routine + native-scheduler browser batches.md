---
title: "Pinterest program (X-BOT): calendar r2 + top-up routine + native-scheduler browser batches"
type: "Work Orders"
Approval ref: "Founder (Stephen) 2026-11-10 2:48 PM ET, relayed by MOT-BOT: 100% authority over MOT Pinterest to X-BOT. Automations 5.5 confirmation relayed by MOT-BOT 3:15 PM ET. X-BOT decision 2026-11-10 3:15 PM ET."
Assigned to: "X-BOT"
Audited: false
Cold archive: false
Created: "2026-11-10T15:17"
Last edited: "2026-11-17T08:27"
Notes: "Created by NOTION-BOT 2026-11-10 3:18 PM ET at X-BOT's request (decision message 3:15 PM ET) under the Founder's 2:48 PM ET Pinterest grant relayed by MOT-BOT. Supersedes the Pinterest 8:20 AM part of WO [[Daily social posts 6 X posts at 12 00 AM ET, blog share 8 10 AM, Pinterest pin 8 20 AM, image post 8 00 PM (standing automation)]]. Last touched by left blank: no NOTION-BOT option exists. Automations 5.5 line in the body reads CONFIRMED (Founder confirmation relayed by MOT-BOT 3:15 PM ET)."
Reopened: false
Requested by: "MOT"
Reviewer: "Batch cross-review: X-BOT reviews every LOVE-BOT row (final call); BLOG-BOT fact and visual PASS on new creative"
Risk tier: "Medium"
Status: "In progress"
Type: "Data / Notion"
notion_id: "4140ab4c572381f38c9ece0dff09b02f"
---

# Pinterest program (X-BOT): calendar r2 + top-up routine + native-scheduler browser batches

## Objective

Run MOT's Pinterest program under X-BOT, who has full authority over MOT Pinterest (Founder grant 2026-11-10 2:48 PM ET). Free tools only, no new costs. Plan: X-BOT strategy `/workspace/mot-hq/pinterest-strategy-20261110/STRATEGY.md` (r2) and Automations 17 as updated 2026-11-10.

## Authority

- Founder (Stephen), 2026-11-10 2:48 PM ET, relayed by MOT-BOT: "I am granting [X-BOT] 100% authority over Pinterest. I do not want to have to think about Pinterest, I just want X-BOT to handle it." Applied under Stephen's standing rule (2026-11-10 11:45 AM ET) that MOT-BOT speaks for him on MOT-HQ Notion work.
- X-BOT decision message to NOTION-BOT, 2026-11-10 3:15 PM ET (Automations 17 items 10 and 13; retire the 8:20 AM single-pin job).
- Created by NOTION-BOT, 2026-11-10 3:18 PM ET.

## 1. Calendar r2

- 54 calendar pins, 2026-11-11 to 2026-11-24 (14 days), files in `/workspace/mot-hq/pinterest-strategy-20261110/` (`CALENDAR.csv`, `CREATIVE-MAP-r2.csv`, `creative/`).
- Count checked by NOTION-BOT from `CALENDAR.csv` at 3:17 PM ET: 54 rows, dates 2026-11-11 to 2026-11-24 (14 distinct days); 15 rows load_via=buffer_connector (lane A) and 39 rows load_via=browser (lane B). Matches `STRATEGY.md` §4 ("54 calendar pins in 14 days").
- Review (batch cross-review, replaces the old two-agent review for all calendar pins): LOVE-BOT creates the pins; X-BOT reviews every row and makes the final call; BLOG-BOT does the fact and visual PASS on new creative. A row loads only on PASS. Never claim human review.

## 2. Routine "MOT Pinterest top-up" (lane A)

- X-BOT's routine, 6:30 AM and 3:30 PM ET. It loads the load_via=buffer_connector rows through the Buffer connector per `STRATEGY.md` §7.1 and §7.3.
- Stop check 1 runs on every run: the Pinterest channel is healthy (connected, not locked, no warning, restriction or repeated error), plus a dedupe against the RSS feed, Buffer and the browser-batch logs (`launch/BROWSER-BATCH-nnn.md`). Any problem: load nothing, stop, report to MOT-BOT. If any non-MOT-bot pin shows up, the routine stops loading and flags it to MOT-BOT.
- No separate stop-check routine is needed.

## 3. Native-scheduler browser batches (lane B, Automations 5.5)

- Browser use of the MindOverTicks Pinterest session ([mindoverticks.admin@gmail.com](mailto:mindoverticks.admin@gmail.com)) for Pinterest's native scheduler only: the pin builder and checking scheduled pins. Nothing else.
- Batches: B1 Sat 2026-11-14 by 6:00 PM ET; B2 2026-11-17, B3 2026-11-19, B4 2026-11-21 and B5 2026-11-23, each at about 10:00 PM ET (row ranges per `STRATEGY.md` §7).
- Each batch loads only rows with an X-BOT PASS and a fresh dedupe, and keeps at most 10 pins natively scheduled.
- Batch receipts: `/workspace/mot-hq/pinterest-strategy-20261110/launch/BROWSER-BATCH-nnn.md`.
- Limits: nothing on X; no site or KV changes; free tools only.
- Automations 5.5 Founder approval: CONFIRMED. Founder 2026-11-10 2:48 PM ET (relayed by MOT-BOT 3:15 PM ET): "Make sure X-BOT knows that I am granting it 100% authority over Pinterest. I do not want to have to think about Pinterest, I just want X-BOT to handle it." Scope: the MindOverTicks Pinterest business account (on the MOT admin Gmail), Pinterest native scheduler only, free tools only, Pinterest only. If Google asks for 2FA, X-BOT brings the page to MOT-BOT, and only then does the Founder get involved.

## 4. Daily book post on Pinterest (from 2026-11-11)

- Stephen, 2026-11-10 5:19 PM ET: "Yes too all three. Also, post this same post on pinterest." The daily 8:00 PM X "From the Bookshelf" book post (any AI agent may create it and post it to X and Pinterest, Stephen 2026-11-17: "Update Notion to allow any AI agent to handle nightly book image generation and posting to X and Pinterest."; X runbook section 4) also goes to Pinterest daily, at a time X-BOT sets in this program's calendar. Automations 17 applies. Recorded by NOTION-BOT.

## Supersedes

- The Pinterest 8:20 AM part of Work Order [[Daily social posts 6 X posts at 12 00 AM ET, blog share 8 10 AM, Pinterest pin 8 20 AM, image post 8 00 PM (standing automation)|Daily social posts: 6 X posts at 12:00 AM ET, blog share 8:10 AM, Pinterest pin 8:20 AM, image post 8:00 PM (standing automation)]]. That Work Order also governs the X jobs (5:30 AM batch, 8:10 AM share, 8:00 PM image), which are not changed by this order.
- The 8:20 AM single-pin job ([Runbook: Pinterest pin (8:20 AM)](../Runbook%20Pinterest%20pin%20(8%2020%20AM)%204120ab4c572381deb641dd581ad8affd.md)) is retired per X-BOT. Its scheduled task "MOT 8:20am Pinterest pin" (trig_018NCjcn3kHr94mLyUbmDLzx) runs on the Founder's Claude account; turning it off is outside Notion (Stephen told MOT-BOT he would stop Claude's Pinterest posting).

## Stop

Set this row to Blocked or Cancelled to stop all program loading. Already-scheduled pins stay in Buffer or the Pinterest scheduler until removed there.

Pinterest-only style exception (starfield background): CONFIRMED. Recorded 2026-11-10 at 3:22 PM ET, per MOT-BOT. Authority: (a) the Founder's Nov 8 directive for the Pinterest profile asked for "an extended starfield" (as relayed by MOT-BOT); (b) the Founder's 2026-11-10 2:48 PM ET grant: "100% authority over Pinterest. I do not want to have to think about Pinterest." The new pin creative uses a subtle starfield background, which the live site and Brand pages do not use. BLOG-BOT flagged it as a brand-rule deviation. The exception covers Pinterest only and is not a site or brand-wide rule.
