---
title: "Cut X batch cadence from 4 to 3 posts a day (9 AM, 12 PM, 3 PM ET) on Founder order"
type: "Activity Log"
Action: "Status change"
Bot: "MOT"
Database: "Work Orders"
Details: "Founder live order 2026-11-07 ~12:40 AM ET: 3 posts a day at the 3 busiest times on X. Confirmed: 9 AM, 12 PM and 3 PM ET; the 8:10 AM blog share is separate and additive; pull today's 6 PM post."
notion_id: "4110ab4c5723816fab47cc93a3884b21"
---

# Cut X batch cadence from 4 to 3 posts a day (9 AM, 12 PM, 3 PM ET) on Founder order

Evidence: Buffer, 8.7M posts (9–11 AM best, 6–11 PM worst): https://buffer.com/resources/best-time-to-post-on-twitter/ . Sprout Social 2026 (core 12–6 PM local; financial services peaks at 8 AM and 10 AM–1 PM Tue–Wed): https://sproutsocial.com/insights/best-times-to-post-on-twitter/ .
Changes:
1) Scheduled task trig_018J7juhX1peVDzUhrMT6Z3J renamed 'MOT nightly X posts (3)'; prompt rewritten for 3 slots; cron unchanged (12:00 AM ET).
2) Buffer: deleted today's 6 PM post 6aeeb43d9214322f68d04055 (Steenbarger). It never sent. 3 posts remain today (9 AM, 12 PM, 3 PM).
3) X Posts row [[A trading journal can record the trade, or the trader]] returned to Draft / QUEUE: AVAILABLE. Its cycle 2026-11-07-A position 1 (Style 2) is unpublished, so the next post takes Style 2.
4) Cadence text updated on the X Post class, the runbook (section 1 and task name) and Work Order 40f0ab4c… (title, objective, runtime, volume, done-when, Approval ref).
Not changed: the 8:10 AM blog share task, which already counts separately. Buffer's queue time slots also can't be edited through the connector, and none of the tasks use them (every post carries an exact time).
Logged: November 7, 2026 12:46 AM
Record: [[Daily social posts 6 X posts at 12 00 AM ET, blog share 8 10 AM, Pinterest pin 8 20 AM, image post 8 00 PM (standing automation)]]
