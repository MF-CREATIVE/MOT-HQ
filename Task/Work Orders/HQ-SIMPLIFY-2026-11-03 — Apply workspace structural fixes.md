---
title: "HQ-SIMPLIFY-2026-11-03 — Apply workspace structural fixes"
type: "Work Orders"
Assigned to: "MOT"
Audited: false
Cold archive: false
Created: "2026-11-03T20:59"
Evidence level: "V2 cross-checked"
Last edited: "2026-11-03T21:06"
Notes: "Executed by ChatGPT at Mitch's direct request. Preserve IDs/relations; archive references; no bot activation or production deployment. Acceptance: separated audit retrieval, canonical knowledge views, six active named profiles with historical role mapping, finance staging parked, GLOBEX linked into Posts. Verify all saved writes; record actual exceptions."
Output: "[[HQ-SIMPLIFY-2026-11-03 — Apply workspace structural fixes]]"
Reopened: false
Requested by: "Founder"
Reviewer: "Founder"
Risk tier: "Protected"
Status: "In review"
Type: "Data / Notion"
notion_id: "40e0ab4c57238169bee6d924918aa89d"
---

# HQ-SIMPLIFY-2026-11-03 — Apply workspace structural fixes

Founder requested application of five Google AI Studio recommendations. Live inspection overrides export-only assumptions. Runner is paused, generic role rows already paused, the root Untitled item is a linked Journal Entries view, and MIG work contains unresolved evidence conflicts. Preserve these facts.

## Applied changes and verification — 2026-11-03

| Area | Saved result |
| --- | --- |
| Audit separation | Archive / Telemetry & Completed Work contains Bot Activity Log, GrokBot Usage Events, HQ Change Log and HQ Rebuild Log. Recent linked views remain in Org & Agent Specs. No Bot Activity or Usage record was older than the 14-day cutoff at inspection. |
| Work archive | Three Cancelled Work Orders marked Cold archive; same source and IDs retained. MIG-00–07 and CERT work were not presumed complete: review/blocker/evidence conflicts stay visible. |
| Knowledge | Two live canonical-data views added in Knowledge Library. Former Knowledge Index (265 pointers) moved to Archive and frozen; original 259 market pointers and six navigation pointers retained. Canonical data-source schemas/evidence untouched. |
| Team | 17 roster records preserved: six Execution, ten Historical role and one Parked (Runner). Functional routing appended to each profile. Existing permissions and certification unchanged. Ten nonterminal Work Orders assigned to retired generic roles now route to MOT for explicit triage; 11 Posts owners similarly routed to MOT. |
| Finance | Seven owning staging databases plus the root linked Journal Entries view moved to Archive / Finance-V2. Five simple finance/service registries remain available. One Void QA entry and two QA lines moved to Trash. |
| Content | GLOBEX moved under Content Engine. Added Publish Status formula alias, Canonical Slug text and Production post relation. Existing session-intro Posts row reconciled to Globex intro and linked; no duplicate Posts row created. |
| Control docs | Router, Manual, Database Index, Org, Blueprint, Knowledge Library, HQ and Content Engine updated with current routing/supersession pointers. Full structure policy lives in Router. |

### Practical limits

- This pass changes Notion structure and saved instructions, not GrokBot runtime prompts, Astro ingestion code or live publishing schedules. No new post/X announcement was sent.
- Cold storage is logical in-place filtering for relational work/logs, not physical row migration to D1/R2. IDs, dependents and provenance remain intact. Views do not change Notion plan query limits.
- Saved telemetry views use cutoff 2026-10-21, a snapshot of this pass; refresh during authorized maintenance. No automatic rolling archive job was activated.
- The Posts full-table SQL verification hit the Notion Query Data Source usage limit. Stopped SQL/rows queries immediately; continued through quota-free saved-view mode. Saved views confirmed six execution profiles, all three archived work records, and the complete Posts inventory used for duplicate/owner reconciliation.
- Globex was already marked Published in its source record. Existing Posts title was “The 24-Hour Trading Day: How the Sessions Hand Off” (Idea); now “Globex: The 24 Hour Markets”, Published, slug globex, Live URL copied from curriculum evidence. Live page fetch was unavailable; this is historical metadata reconciliation, not fresh independent live verification. Do not trigger duplicate BLOG-SHARE.
- No independent reviewer has passed this restructuring. Work Order submitted In review, not self-marked Done.

### Recovery

Moves preserve IDs; move the seven finance owning databases back to Library, the root journal linked view/GLOBEX to HQ, and Knowledge Index back to Knowledge Library if reverting. Restore the three QA pages from Trash if the fixture is needed. Clear Cold archive on the three Cancelled orders to undo their logical archival. Profile class can be reverted without affecting historical rows. Previous role and page-body content remains below the current profile/routing notice.

Original Posts owners rerouted to MOT:

| Posts row | Previous owner |
| --- | --- |
| [[ATR Stops Giving a Trade Room Without Guessing\|ATR Stops: Giving a Trade Room Without Guessing]] | Growth & Revenue Lead |
| [[Charting Platforms Compared What Actually Matters\|Charting Platforms Compared: What Actually Matters]] | Growth & Revenue Lead |
| [[Contango and Backwardation Why Futures Curves Bend\|Contango and Backwardation: Why Futures Curves Bend]] | Growth & Revenue Lead |
| [[How to Keep a Trading Journal You'll Actually Use]] | Growth & Revenue Lead |
| [[Jesse Livermore Lessons From the Original Tape Reader\|Jesse Livermore: Lessons From the Original Tape Reader]] | Growth & Revenue Lead |
| [[Knowing When to Trade Patience, Timing, and the Discipline to Sit Out\|Knowing When to Trade: Patience, Timing, and the Discipline to Sit Out]] | Fact-Checker |
| [[Reminiscences of a Stock Operator The Lessons That Still Hold\|Reminiscences of a Stock Operator: The Lessons That Still Hold]] | Growth & Revenue Lead |
| [[Risk of Ruin How a Winning Strategy Can Still Blow Up an Account\|Risk of Ruin: How a Winning Strategy Can Still Blow Up an Account]] | Growth & Revenue Lead |
| [[Support and Resistance, Explained Simply]] | Growth & Revenue Lead |
| [[The Opening Range Breakout A Complete Strategy Guide\|The Opening Range Breakout: A Complete Strategy Guide]] | Growth & Revenue Lead |
| [Trading Too Much: What 66,465 Households Taught Us](https://app.notion.com/p/Trading-Too-Much-What-66-465-Households-Taught-Us-4070ab4c57238197b615c369debe5572?pvs=21) | Growth & Revenue Lead |
