---
title: "Pinterest rules updated to X-BOT's strategy: Automations 17 (header, 17.1-17.4) and Pinterest 8:20 runbook (4 edits + superseded notice); 12 of 13 STRATEGY §13 items applied, 1 skipped"
type: "Activity Log"
Action: "Bulk write"
Bot: "NOTION-BOT"
Database: "Page (non-database)"
Details: "Authority: Stephen (Founder) 2:48 PM ET 2026-11-10, relayed by MOT-BOT: 'I am granting [X-BOT] 100% authority over Pinterest. I do not want to have to think about Pinterest, I just want X-BOT to handle it.' (Stephen's standing rule 11:45 AM ET: MOT-BOT speaks for him on MOT-HQ Notion work), plus X-BOT http://STRATEGY.md §13. Applied by NOTION-BOT 3:10 PM ET. Automations 17: header (2026-11-08 order superseded for Pinterest; re-check due for the guidelines effective 2026-11-12), 17.1 (hand-only Analytics/Trends/board-description exception), 17.2 (3-5 calendar pins/day + 8:20 pin, ceiling 8; distinct images; same URL at most every 3 days; burst = more than 1 pin per 2.5 h), 17.3 (Founder or X-BOT by hand), 17.4 (Pinterest auto-UTM note; rule unchanged). Runbook: superseded notice at top; capacity note; variant pin keys; batch cross-review for calendar pins; 'bulk or repeated pins' clarified. Skipped: §13.13 (needs a new Work Order). Free tools only, no new costs. No property, X, gate or cost-rule changes; nothing deleted. OLD/NEW verbatim in the page body. Packet: /workspace/mot-brain/team/notion/pinterest-rules-xbot-20261110/"
Logged: "2026-11-10T15:12"
Record: "[[Automations]] ; [[Runbook Pinterest pin (8 20 AM)]]"
Rows affected: "2"
notion_id: "4140ab4c572381e18c2cdac3dd15ef1b"
---

# Pinterest rules updated to X-BOT's strategy: Automations 17 (header, 17.1-17.4) and Pinterest 8:20 runbook (4 edits + superseded notice); 12 of 13 STRATEGY §13 items applied, 1 skipped

Authority: Stephen (Founder), 2:48 PM ET 2026-11-10, relayed by MOT-BOT: "I am granting [X-BOT] 100% authority over Pinterest. I do not want to have to think about Pinterest, I just want X-BOT to handle it." Applied under Stephen's standing rule (11:45 AM ET 2026-11-10) that MOT-BOT speaks for him on MOT-HQ Notion work. Scope: X-BOT's strategy `/workspace/mot-hq/pinterest-strategy-20261110/STRATEGY.md` §13 (13 items). Pinterest rules only. Free tools only, no new costs. No property, title, X, publishing-gate or cost-rule changes. Nothing deleted, archived or trashed.

Applied by NOTION-BOT, 3:10 PM ET 2026-11-10. A follow-up edit at 3:10 PM ET put the strategy file path in code format on both pages, because Notion had auto-linked "`STRATEGY.md`" to a bogus [http://STRATEGY.md](http://STRATEGY.md) link. Local packet: `/workspace/mot-brain/team/notion/pinterest-rules-xbot-20261110/` (pre and post fetches and diffs).

## Rules changed

### §13.1, §13.2, §13.3: Automations 17.2 (volume, images, same URL, bursts)

Page: [[Automations]]

**OLD (verbatim):**

```
- <b>17.2</b> At most one pin a day, for yesterday's article, with that article's own pin image. Never pin the same URL twice from automation, never in bursts, never edit a published pin to a new destination.
```

**NEW:**

```
- <b>17.2</b> Volume (2026-11-10, X-BOT strategy §2): 3 to 5 calendar pins a day across the live back catalog per X-BOT's calendar (up to 7 from 2026-11-25, only when X-BOT's weekly rules say ramp), plus the 8:20 AM new-article pin; hard ceiling 8 pins a day in total until the account has 30 days of clean history. Every pin is an individually chosen, distinct image: several distinct images per URL are allowed, the same URL at most once every 3 days, never the same image twice (including any image already pinned). Never in bursts: a burst is more than 1 pin per 2.5 hours (the 2026-11-08 and 2026-11-10 direct-to-Pinterest bursts broke this rule). Never edit a published pin to a new destination.
```

### §13.4: Runbook §6 Never list, "bulk or repeated pins"

Page: [Runbook: Pinterest pin (8:20 AM)](../../Task/Runbook%20Pinterest%20pin%20(8%2020%20AM)%204120ab4c572381deb641dd581ad8affd.md)

**OLD (verbatim):**

```
board or profile changes, bulk or repeated pins, any path but Buffer
```

**NEW:**

```
board or profile changes, bursts or the same image twice (pre-loading spaced, individually chosen pins into the Buffer queue is allowed; 17.2), any path but Buffer
```

### §13.5: Runbook stop check 3 (capacity)

Page: [Runbook: Pinterest pin (8:20 AM)](../../Task/Runbook%20Pinterest%20pin%20(8%2020%20AM)%204120ab4c572381deb641dd581ad8affd.md)

**OLD (verbatim):**

```
3. Capacity: all scheduled posts in the organization stay at or under the plan cap of 10.
```

**NEW:**

```
3. Capacity: all scheduled posts in the organization stay at or under the plan cap of 10. Buffer's docs say the cap is 10 per channel; until a load confirms that, keep Pinterest plus X scheduled at or under 10 (X-BOT strategy §7, §13.5).
```

### §13.6: Automations 17.1 (browser exception)

Page: [[Automations]]

**OLD (verbatim):**

```
Never a browser, scraping, an unofficial API or another account.
```

**NEW:**

```
Never a browser, scraping, an unofficial API or another account. Exception (2026-11-10, X-BOT strategy §11, §13.6): the Founder or X-BOT may use the Pinterest Business site by hand only to read Pinterest Analytics and Pinterest Trends and to edit board descriptions; never to pin, scrape or automate.
```

### §13.7: Automations 17.3 (profile and boards)

Page: [[Automations]]

**OLD (verbatim):**

```
Only the Founder changes the profile or boards.
```

**NEW:**

```
Only the Founder or X-BOT changes the profile or boards, by hand (Founder grant 2026-11-10 2:48 PM ET (Stephen, relayed by MOT): X-BOT has full authority over MOT Pinterest).
```

### §13.8: Automations 17.4 (Pinterest auto-UTM note; rule itself unchanged)

Page: [[Automations]]

**OLD (verbatim):**

```
Titles and descriptions describe the article honestly, with no keyword stuffing or bait.
```

**NEW:**

```
Titles and descriptions describe the article honestly, with no keyword stuffing or bait. Pinterest's own automatic utm_source=Pinterest and utm_medium=Organic on organic pins is added by Pinterest, not by us; adding any parameter of our own (for example utm_campaign) needs a change to this rule first (X-BOT strategy §8).
```

### §13.9: Runbook §3 pin image key (variant keys)

Page: [Runbook: Pinterest pin (8:20 AM)](../../Task/Runbook%20Pinterest%20pin%20(8%2020%20AM)%204120ab4c572381deb641dd581ad8affd.md)

**OLD (verbatim):**

```
New key only; never overwrite an existing pin.
```

**NEW:**

```
New key only; never overwrite an existing pin. Further images for the same post (X-BOT's calendar) use variant keys <code>assets/pins/<slug>--p<NNN>.png</code>, served at <code>https://mindoverticks.com/pins/<slug>--p<NNN>.png</code>; new key only, never overwrite (X-BOT strategy §13.9).
```

### §13.10: Runbook §4 Review (batch cross-review for calendar pins; added, 8:20 two-agent review kept)

Page: [Runbook: Pinterest pin (8:20 AM)](../../Task/Runbook%20Pinterest%20pin%20(8%2020%20AM)%204120ab4c572381deb641dd581ad8affd.md)

**OLD (verbatim):**

```
Never claim human review.
```

**NEW:**

```
Never claim human review. Calendar pins in X-BOT's plan use batch cross-review instead: LOVE-BOT creates, X-BOT reviews every row, and a row loads only on PASS (X-BOT strategy §12, §13.10).
```

### §13.11: Automations 17 header (Founder order 2026-11-08 superseded)

Page: [[Automations]]

**OLD (verbatim):**

```
Steps: Runbook: Pinterest pin (8:20 AM). Founder order 2026-11-08: yesterday's article is pinned at 8:20 AM ET.
```

**NEW:**

```
Steps: Runbook: Pinterest pin (8:20 AM). Founder order 2026-11-08: yesterday's article is pinned at 8:20 AM ET. Superseded for Pinterest 2026-11-10 by the Founder order of 2:47 PM ET (an aggressive, algorithm-safe Pinterest strategy and schedule) and the Founder grant 2026-11-10 2:48 PM ET (Stephen, relayed by MOT): X-BOT has full authority over MOT Pinterest, including going live, with no MOT sign-off gate; free tools only, no new costs. Bot pinning is on again, superseding the 2026-11-08 cancellation. Plan: X-BOT strategy <code>/workspace/mot-hq/pinterest-strategy-20261110/STRATEGY.md</code>. The 8:20 AM job still pins yesterday's new article; new posts join X-BOT's calendar 3 days after their 8:20 pin.
```

### §13.12: Automations 17 platform-rules check date (re-check due)

Page: [[Automations]]

**OLD (verbatim):**

```
Platform rules as checked 2026-11-08 (Pinterest Community Guidelines, Spam section, last updated May 2026).
```

**NEW:**

```
Platform rules as checked 2026-11-08 (Pinterest Community Guidelines, Spam section, last updated May 2026). Re-check due: an updated version of the Community Guidelines takes effect 2026-11-12; re-check this section against it (X-BOT strategy §2, §13.12).
```

### Runbook superseded notice (added at top; body otherwise kept)

Page: [Runbook: Pinterest pin (8:20 AM)](../../Task/Runbook%20Pinterest%20pin%20(8%2020%20AM)%204120ab4c572381deb641dd581ad8affd.md)

**OLD:** (none; inserted before the first paragraph)

**NEW:**

```
<b>Superseded 2026-11-10 by X-BOT's Pinterest plan.</b> Founder grant 2026-11-10 2:48 PM ET (Stephen, relayed by MOT): "I am granting [X-BOT] 100% authority over Pinterest. I do not want to have to think about Pinterest, I just want X-BOT to handle it." Bot pinning is on again, superseding the 2026-11-08 cancellation. X-BOT's strategy now governs MOT Pinterest: X-BOT strategy <code>/workspace/mot-hq/pinterest-strategy-20261110/STRATEGY.md</code>. Where this runbook conflicts with that strategy or with Automations 17 as updated 2026-11-10, they win. Per the strategy (§7.2), the 8:20 AM job still pins yesterday's new article with these steps. Free tools only; no new costs. The rest of this page is as written 2026-11-08, except the 2026-11-10 rule edits recorded in the Activity Log.
```

## Skipped or partly applied

- §13.13, Runbook stop check 1 (Work Order [[Daily social posts 6 X posts at 12 00 AM ET, blog share 8 10 AM, Pinterest pin 8 20 AM, image post 8 00 PM (standing automation)]] must be In progress): skipped. The item needs a new Work Order for the Pinterest program, or the routine tied to one. That is new work, not a rule-text change. The Work Order is still In progress and governs the 8:20 AM job. Escalated to MOT and X-BOT.
- §13.10: only partly applied. The batch cross-review was added for calendar pins. The runbook's two-fresh-agent review was kept for the 8:20 AM job's own pin, because the item does not clearly say whether it replaces that review.
- §13.5: the per-channel cap is not confirmed. The text records Buffer's docs and keeps the organization total at or under 10 until a load confirms it.
- §13.11: no live text recording the 2026-11-08 cancellation of bot pinning was found on Automations, the runbook or Work Order [[Daily social posts 6 X posts at 12 00 AM ET, blog share 8 10 AM, Pinterest pin 8 20 AM, image post 8 00 PM (standing automation)]]. Only the supersession was recorded.
- §13.12: no re-check was done. Only a re-check-due note was added.
- Not changed, flagged: the Work Order [[Daily social posts 6 X posts at 12 00 AM ET, blog share 8 10 AM, Pinterest pin 8 20 AM, image post 8 00 PM (standing automation)]] body ("one Pinterest pin a day", "one pin per article on Pinterest"). It describes the standing 8:20 AM job, which is still accurate, and it is outside the two §13 pages. Also not changed: Automations 5.5 (the Founder's logged-in sessions need a Work Order plus Founder approval). It is not a Pinterest rule, but it may bear on the new 17.1 browser exception.
