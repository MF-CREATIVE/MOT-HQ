---
title: "V2-MIG-00 Phase 0 baseline (rebuilt 2026-10-31)"
notion_id: "40a0ab4c572381b99c4cc828817564be"
---

# V2-MIG-00 Phase 0 baseline (rebuilt 2026-10-31)

Rebuilt by MOT on 2026-10-31 at about 6:30 PM ET from live Notion and connector reads only. Replaces the lost box snapshot at /workspace/org/v2/. Evidence level: V1 unverified until Gauge reviews.

## Agent Roster

- MOT: Status Active, Manual certified yes, Certified on 2026-10-31, Reports to Founder. [[MOT]]
- Crew (Forge, Anvil, Pixel, Ledger, Runner, Gauge): all Status Active, Team Crew, Reports to MOT, Manual certified no, Certified on blank.
- Discrepancy: the Crew are Active on the Roster without certification. The Blueprint says no bot becomes Active merely because its prompt was pasted, and the Agent Certification Registry still shows Crew certification pending.
- Ledger row cites a write path /workspace/org/v2/ledger/ that does not exist on the shared box.
- The other 10 specialist-lead rows were not re-read in this pass (not needed for Phase 0 MOT scope).

## Open MOT Work Orders (Status not Done or Cancelled)

- V2-MIG-00 Phase 0 inventory baseline: In review. [[V2-MIG-00 Phase 0 inventory and preservation baseline|V2-MIG-00: Phase 0 inventory and preservation baseline]]
- V2-MIG-02 Control plane rewrite: In review. [[V2-MIG-02 Control plane rewrite (Manual, Router, Database Index v1.1.0 pointer) as proposed diffs|V2-MIG-02: Control plane rewrite (Manual, Router, Database Index v1.1.0 pointer) as proposed diffs]]
- V2-MIG-03 SOP and data preservation: In progress. [[V2-MIG-03 Phase 3 asset migration (SOP pass, content finance data preservation)|V2-MIG-03: Phase 3 asset migration (SOP pass, content/finance data preservation)]]
- V2-MIG-05 Workforce readiness and Crew: In progress. [[V2-MIG-05 Workforce readiness, reconcile 17 Roster rows and create six Crew bots|V2-MIG-05: Workforce readiness, reconcile 17 Roster rows and create six Crew bots]]
- No V2-MIG-01 or V2-MIG-04 is assigned to MOT; not checked whether they exist under another assignee.

## Founder decisions recorded 2026-10-31 (12 Decision Log, Decided by Founder)

- Account-use authorization for existing vault accounts: [[Founder authorization MOT may log into and use existing MOT accounts|Founder authorization: MOT may log into and use existing MOT accounts]]
- Cloudflare and domain access (recovery checks still Founder-only): [[Founder access confirm sign-in and recovery for Cloudflare and the domain registrar, then run the vault checklist|Founder access: confirm sign-in and recovery for Cloudflare and the domain registrar, then run the vault checklist]]
- Credential isolation, hybrid vault plus scoped tokens: [[Credential isolation GrokBot bots share one vault and computer, so keep critical credentials out of it|Credential isolation: GrokBot bots share one vault and computer, so keep critical credentials out of it]]
- Founder declined for now (2026-10-31): Email Routing destination changes, a scoped Cloudflare token, and registrar lookup.
- 13 other Decision Log items remain Proposed or Open.

## Cloudflare and domain (read-only API, 2026-10-31)

- Account 2e20daef9e755e01542c710478b88f73.
- Zone [mindoverticks.com](http://mindoverticks.com), id eadb03aca484b0c8459ae22fd8cddd94, active, Free plan, nameservers carol and [grant.ns.cloudflare.com](http://grant.ns.cloudflare.com).
- Apex and www CNAME to [mindoverticks.pages.dev](http://mindoverticks.pages.dev) (proxied). Cloudflare Email Routing MX, SPF and DKIM present. Routing rules not inspected.
- Registrar and renewal date: unknown.

## Mail operations

- Agent inbox [mindoverticks@mail.grokbot.com](mailto:mindoverticks@mail.grokbot.com) is live. No native forward; MOT polls and relays to [mindoverticks.admin@gmail.com](mailto:mindoverticks.admin@gmail.com) as needed.
- Bot browser session signed in as [mindoverticks.admin@gmail.com](mailto:mindoverticks.admin@gmail.com) for verification links.
- Brand note: the Blueprint lists X as @MindOverTicks; the Founder named the existing account @MOT_HQ. Needs reconciliation.

## Database Index pointers

- Work Orders 3a635e9e-e87c-4968-ba86-b95a8059ef2d; 12 Decision Log 838cf203-f11d-4feb-9d22-80ea8b0c8f46; Agent Roster 02300f5e-4bde-455a-9c3a-ba3df50aa8c0; Bot Activity Log [[Activity Log]]; 16 Account Registry 2974eb63-1bf3-494a-9501-31962cb3b2b8; Knowledge Index 9e7a1ca8-7dc6-49d7-a8fe-fb911e6a250c. Index documents 24 entries plus Knowledge Index; live schema reconciliation is the Gauge order [[Verify the rebuilt HQ against Database Index Read First]].
- Possible duplicate: Crew Protocol contains a database titled Work Orders ([[Work Orders]]). Not checked whether it is a linked view of the canonical Work Orders or a separate database.

## Not recoverable or not verified

- GitHub repo baseline: not checked this pass; previously the connector could not reach the repo.
- Original snapshot contents, patch diffs and Runner and Ledger audit files are lost; only their Work Order summaries survive.
- GrokBot usage counters: no measurable source, so no Usage Events rows were logged.
