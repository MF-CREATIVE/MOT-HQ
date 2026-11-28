---
title: "Database"
notion_id: "4070ab4c5723819eb102dfe3ff585f2c"
---

# Database

> **Cutover 2026-11-28.** Every data source below is now a folder of Markdown notes in this repo; the `collection://` and data source IDs, query rules and allowances are historical. Folder map and read/write rules: `AGENTS.md`. Field names, flows, traps and exact values below still apply unchanged; they are the frontmatter keys and values.

`class Database extends Core` — the registry of every instance store: IDs, fields, exact values. A lookup, not a startup read: open only the entry you need.

The live schema is authoritative for writes. If a required name is missing or a write fails, fetch that data source's schema once, then escalate. Protected page: agents propose changes as a Decision Log row naming the exact change; the Architect applies it and logs it in HQ Change Log. Never store credentials, tokens or access keys here.

## Query rules

1. Query the exact `collection://` ID; never a parent page, never filter a full database locally.
2. Request only needed properties. Use server-side filters; sort queues oldest first; follow every cursor.
3. Exact property names and select values. Validation failure: re-fetch once, retry once, escalate.
4. Read the row right before updating. Preserve relation links. Do not search broadly when the row is reachable through a known relation.
5. Query allowance: SQL and row queries reset within about 60 minutes. View queries and page reads still work. Stop querying when exhausted.

## Registry

13 data sources: 12 operating, 1 telemetry. Nothing else is live: GLOBEX, 13 Dashboard Feeds, the finance databases (14, 15, 17, 18), Usage Events, Daily Usage Reviews, Agent Certification Registry, Knowledge Index and the parked accounting databases are deleted. Reconstructed schemas are flagged in Traps.

### Content

Article text and images are not in Notion: each post is one file, `posts/&lt;slug&gt;.md`, in Cloudflare KV namespace mot-content (`316851d8299e460cac1ddf8030fa5288`), with images under `assets/` and a generated `index.json`. Posts rows hold the workflow and records. Layout and procedures: [[Content Store]].

| Database | Data source ID | Title property | Flow | Leaves queue at | Class |
| --- | --- | --- | --- | --- | --- |
| Posts | `f24263a0-8a9b-411c-9865-d03b9ce9a18a` | Title | Idea → In production → Ready → Published. Side: Held, Needs refresh, Killed (simplified 2026-11-08) | Published, Killed | Blog Post |
| Series | `3b4215e6-da26-449a-a438-5cf9bf7cbb61` | Series | Planned → Briefing → In production → Running → Complete | Complete | Blog Post |
| X Posts | `06b6edda-4a8e-424f-a326-5e79af6b1e5c` | Post | Idea → Draft → Approved → Scheduled → Posted. Side: Rejected. Style, Cycle and Book are fields; no queue, every post written on demand | Posted, Rejected | X Post |
| 05 Glossary | `25770408-22f4-4145-91b2-3ae9597294c4` | Term | Draft → Fact-checked → Verified → Published | Published | Glossary Term |
| 06 Resources & Affiliates | `80f32919-7f0e-4d0c-901f-98f20c68247d` | Name | No Status. Software, brokers, data, courses, program records; books live in Library Sources. Affiliate status: Not applied → Applied → Approved → Live; N/A | Live, N/A | Monetization |
| MOT — Affiliate Partnership Tracker | `0b2b7f1e-7e44-44ba-b2b5-ad207d6de187` | Fetch schema | Partner application tracking | Not a queue | Monetization |

### Knowledge

| Database | Data source ID | Title property | Flow | Leaves queue at | Class |
| --- | --- | --- | --- | --- | --- |
| Library Sources | `f7b1be2f-ea7a-47d6-822c-4f6b86e67003` | Source | To acquire → Reading → Notes drafted → Distilled → In agent memory. Side: Superseded. Book checkboxes: No Amazon listing, Approved to link | In agent memory, Superseded | Knowledge |
| Market Behavior & Statistics (short name: Market Statistics) | `712ab3ee-26f2-4e70-b9ec-52ea4872c615` | Statistic | No Status. Verification: Needs replication → Seen in secondary source → Verified at source. Separate fields: Source audit status, Reproduction status | Verified at source | Market Statistic |

### Operations

| Database | Data source ID | Title property | Flow | Leaves queue at | Class |
| --- | --- | --- | --- | --- | --- |
| Work Orders | `3a635e9e-e87c-4968-ba86-b95a8059ef2d` | Work order | Queued → In progress → In review → Done. Side: Blocked, Cancelled | Done, Cancelled, or Cold archive | Task |
| 12 Decision Log | `838cf203-f11d-4feb-9d22-80ea8b0c8f46` | Decision | Open or Proposed → Decided. Side: Superseded. Agents create Proposed or Open only; Founder or MOT decides | Decided, Superseded | Core |
| Agent Roster | `02300f5e-4bde-455a-9c3a-ba3df50aa8c0` | Bot | Spec drafted → Approved → Deployed → Active. Side: Paused. Profile class: Execution, Parked, Historical role | Not a queue; read your own row | Agent |

### Accounts

| Database | Data source ID | Title property | Flow | Leaves queue at | Class |
| --- | --- | --- | --- | --- | --- |
| 16 Account Registry | `2974eb63-1bf3-494a-9501-31962cb3b2b8` | Service | Planned → Active → Needs attention → Retired. Provisioning checks: Not started → Partly checked → Complete | Retired | Account |

### Telemetry

| Database | Data source ID | Title property | Rule |
| --- | --- | --- | --- |
| Activity Log | `f1767dc9-1e0c-4da6-9614-e16fb04e59ec` | Entry | Append only; never edit or delete. Every agent writes |

## Field exceptions

Everything not listed has Owner, Last touched by, Handoff note, Last edited.

| Database | What differs | Do this instead |
| --- | --- | --- |
| Posts, X Posts | No Owner or Last touched by (removed 2026-11-08). Handoff note kept | Scheduled tasks do this work; the Activity Log records who acted |
| Work Orders | No Owner, no Handoff note. Has Assigned to, Requested by, Reviewer, Risk tier (Low, Medium, High, Protected), Approval ref, Capsule version, Cold archive, Last touched by, Due, Output, Notes, Depends on, Related post, Tests run, Tests passed, Cycle time (min), Reopened, Audited, Evidence level | Your queue is Assigned to = you. Put the handoff line in Notes |
| 12 Decision Log | No Owner, Last touched by or Handoff note. Has Proposed by, Decided by, Area, Date, Rationale | Proposed by = you on create. Only Proposed or Open. Log it |
| Agent Roster | No Owner, Last touched by or Handoff note. Has Reports to, Manual certified, Certified on, Queue pull, May write, Status moves, Never, Reads, Plugins & access | Read your own row only. MOT writes it. Log changes |
| Activity Log | No Owner, Last touched by or Handoff note. Has Bot, Action, Database, Details, Record, Rows affected | Bot = your exact name. Logged is automatic |

## Relations

Dual relations update both sides; one-way relations do not create a back-link.

| From | Property | To | Back-link |
| --- | --- | --- | --- |
| Posts | Series | Series | Posts |
| Posts | Sources | Library Sources | Cited in posts |
| Posts | Statistics used | Market Statistics | Used in posts |
| Posts | Glossary terms | 05 Glossary | Used in posts |
| Posts | Work orders | Work Orders | Related post |
| Work Orders | Depends on | Work Orders | Blocks |
| X Posts | Source post | Posts | None |

## Traps

- **Posts has no review statuses.** Since 2026-11-08 one run does brief through review under In production; review results go in the row's Review H2. 05 Glossary keeps its own `Fact-checked` status.
- **X Posts has no queue.** Every post is written on demand; QUEUE: text in old Handoff notes is history.
- **GLOBEX is deleted** (2026-11-08). The Globex series is not continuing; the one Globex guide covers it.
- **"Source" means four things.** Library Sources: the title. Market Statistics: Source (text) and Source link (URL). 05 Glossary: Source (URL). Posts: Sources (plural), relation to Library Sources.
- **"Series" means two things.** The Series title property, and the Posts relation.
- **No Status** on Market Statistics or 06 Resources & Affiliates. Use Verification and Affiliate status.
- **Books have one record:** a Library Sources row. 06 holds no book rows.
- **Dates differ.** Posts: Publish date. X Posts: Scheduled for. Work Orders: Due. Decision Log: Date. Market Statistics: Checked. Library Sources: Last checked. Agent Roster: Certified on. 16: Owner access last verified, Last security review, Renewal date, Trial ends, Cancel by.
- **Never write automatic fields:** Last edited, Created (Work Orders), Logged (Activity Log).
- **No dashboard.** The Founder dashboard app and 13 Dashboard Feeds were deleted 2026-11-08.
- **Requested by** has no Crew agents but includes Architect. **Last touched by, Proposed by, Bot** include Architect. **Owner, Assigned to** never do.
- **Retired options.** The Activity Log Database field keeps options for deleted databases (13 Dashboard Feeds, 14, 15, 17, 18, the MOT | set) for old rows. Do not use them.
- **Unverified is a value, not a blank,** on Account holder, MFA, Owner recovery and Export status (16). Write it when a fact is unchecked.
- **Select options cannot contain commas.** Forsburg Holdings, LLC is written Forsburg Holdings LLC.
- **Reconstructed schemas: verify before writes.** Library Sources, Market Statistics, 06 and 16.
- **Historical names remain** on old records and in Owner, Assigned to and Bot options: retired role names and Runner. Do not assign new work to them.
- **Glossary card** (X Posts Format) is retained only for historical records.

## Exact values

Case-sensitive. For any select not listed (Glossary Category, Library Sources Topic, Domain, Type, Market Statistics Category, Source type, Use, Resources Type, Category, Program, Placement, Roster Team, Start phase), fetch the schema.

| Field | Used on | Values |
| --- | --- | --- |
| Agent names | Owner, Assigned to | MOT · Research Lead · Staff Writer · Fact-Checker · Managing Editor · Glossary Editor · Designer · Web Developer · Social Lead · Growth & Revenue Lead · Ops Lead · Forge · Anvil · Pixel · Ledger · Runner · Gauge · Founder |
| Agent names plus Architect | Last touched by, Proposed by, Bot | The above, then Architect |
| New bot values (added 2026-11-07) | Work Orders: Assigned to only | All agent names above are retained, plus WEB-BOT · BLOG-BOT · X-BOT. No other property has these values yet; DATA-BOT and ADMIN-BOT are not options. Legacy names stay for history |
| Requested by | Work Orders | Founder · MOT · Research Lead · Staff Writer · Fact-Checker · Managing Editor · Glossary Editor · Designer · Web Developer · Social Lead · Growth & Revenue Lead · Ops Lead · Architect |
| Decided by | 12 Decision Log | Founder · MOT |
| Pillar | Posts, Series | Markets & Instruments · Market Structure · Price Action & TA · Economics & Data · Theory & Quant · Risk & Execution · Trading Psychology · History & People · Tools |
| Level | Posts, 05 Glossary | Basics · Core · Advanced |
| Priority | Posts, Series | Launch · Next · Later |
| Format | Posts | Explainer · Deep dive · Strategy guide · Series part · History · Trader profile · Book breakdown · Research breakdown · Data release guide · Myth vs evidence · Software review |
| Search intent | Posts | Learn · How-to · Compare · Reference |
| Format | X Posts | Insight post · Practical post · Thread · Glossary card · Numbers nobody posts · Market history · Test yourself · Reply |
| Link placement | X Posts | In post · Last post or reply · None |
| Status | Posts | Idea · In production · Ready · Published · Held · Needs refresh · Killed |
| Style | X Posts | 1 · 2 · 4 · 5 · 3 (retired) |
| Type | Work Orders | Code · Design production · Data / Notion · Web fetch · QA |
| Evidence level | Work Orders | V1 unverified · V2 cross-checked · V3 verified |
| Risk tier | Work Orders | Low · Medium · High · Protected |
| Area | 12 Decision Log | Brand · Content · Site · Social · Revenue · Legal · Ops · Org |
| Action | Activity Log | Created · Status change · Handoff · Bulk write · Blocked · Escalated · Error · Drill |
| Database | Activity Log | Posts · Series · X Posts · 05 Glossary · 06 Resources & Affiliates · Library Sources · Market Statistics · Work Orders · 12 Decision Log · Agent Roster · 16 Account Registry · Page (non-database). Other options are retired |
| Status | 16 | Planned · Active · Needs attention · Retired |
| Provisioning checks | 16 | Not started · Partly checked · Complete (Founder only) |
| MFA | 16 | Unverified · Off · App · SMS · Passkey or key |
| Owner recovery | 16 | Unverified · Owner-controlled and tested · Owner-controlled untested · Not owner-controlled |
| Account holder | 16 | Unverified · Founder personally · Forsburg Holdings LLC · New LLC (when formed) |
| Category | 16 | Domain and DNS · Hosting and build · Email · Social · Analytics and SEO · Affiliate and monetization · Payments and banking · Dev and repo · AI and bots · Productivity |
| Billing interval | 16 | Monthly · Yearly · Usage-based · One-time · Free |
| Spend authorization | 16 | None · Founder approves each · Standing limit set by Founder |
| Criticality | 16 | Critical · Important · Minor |
| Export status | 16 | Unverified · Exported and restore-tested · Not possible |
| Responsible bot | 16 | The agent names above, without Founder |

## Common queries

| Need | Data source | Filter | Sort |
| --- | --- | --- | --- |
| My queue | The database your role works in | Owner = you (Work Orders: Assigned to; Posts and X Posts have no Owner), Status not in Leaves queue at, Cold archive unchecked | Last edited, oldest first |
| What changed since my last run | Any | Last edited after your last run | Last edited, newest first |
| What waits on the Founder | 12 Decision Log; Work Orders | Decision Log: Proposed or Open. Work Orders: Blocked, or In review with Assigned to = Founder. Nothing in X Posts or Posts waits for the Founder | Last edited, oldest first |
| What waits for review | Work Orders | Status = In review | Last edited, oldest first |
| Problems, last 24 hours | Activity Log | Action is Blocked, Escalated or Error | Logged, newest first |
| One post's full context | Posts | The row, its body, then each page in Series, Sources, Statistics used, Glossary terms, Work orders |  |
| Is this number verified | Market Statistics | Statistic contains the keyword. Read Verification, Value, Sample / period, Source link, Caveats |  |
| Find a row by name | That data source | Its title property equals the name |  |
| Accounts needing attention | 16 | Needs attention, or Owner recovery = Unverified on a Critical row | Last edited, oldest first |
| Renewals, next 30 days | 16 | Renewal date, Trial ends or Cancel by within 30 days | Renewal date |

## Market Statistics fields and views

Fields: Research class, Reproduction status, Use guidance, Session / timezone, Timeframe, Outcome / denominator, Sample start, Sample end, Dataset / raw data source, Reproduction artifact, Authoritative source family, Source audit status, Source audit date. Keep them distinct; leave unknowns blank.

Saved views: [[Market Behavior & Statistics|Probability & Behavior Research]] · [[Market Behavior & Statistics|ES / NQ Index Futures]] · [[Market Behavior & Statistics|Hold — Needs Research Review]] · [[Market Behavior & Statistics|Market Context & Structural Facts]] · [[Market Behavior & Statistics|Citable Source-Checked Records]]
