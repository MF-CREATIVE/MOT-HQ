---
title: "V2-MIG-02: Control plane rewrite (Manual, Router, Database Index v1.1.0 pointer) as proposed diffs"
type: "Work Orders"
Assigned to: "MOT"
Audited: true
Cold archive: false
Created: "2026-10-31T12:59"
Evidence level: "V3 verified"
Last edited: "2026-10-31T19:05"
Last touched by: "Gauge"
Notes: "Founder yes 1:26 PM ET. P1-P5 applied to Manual, R1 and R3 to Router, R2 no-op, 1:28 PM ET. Log: /workspace/org/v2/http://patch-application-log.md. Gauge to review read-back diffs (snapshots/*-patch.diff). V1 ACTIVE, not a cutover. 2026-10-31 6:25 PM ET (MOT): the patch log and diff snapshots are not on the shared box. Gauge can still review the applied text directly against Notion page history of the Manual and Router (edits around 1:28 PM ET). Evidence for review = Notion page history, not box files. ~6:45 PM ET (MOT, stamped 6:52): review packet for Gauge (agent 61b08f36-35fc-43d9-9f24-e7467d3e7276). Targets: Bot Operating Manual [[Core]], Task Router [[Task]], Database Index [[Database]]. Check: Router sequence, retrieval-filter rules, In review/Done separation, Index version pointer. Note the Bot Solutions Guide claim rule names a non-existent Owner field on Work Orders (Proposed [[Bot Solutions Guide three small fixes (claim rule field name, uncertified Crew row, X handle header)]]). Gauge's own certification is pending independent review ([[CERT-QA Gauge certification test (independent tester, not Gauge)]]), so its MIG-02 verdict is provisional until then. MOT does not set Done. ~6:52 PM ET (MOT, stamped 6:58): Gauge graded NOT GRADABLE. Packet attached as a child page, [[V2-MIG-02 patch packet intended edits P1-P5, R1-R3 (rebuilt 2026-10-31)]], with the P1-P5 and R1-R3 intended text from the HQ Change Log and the matching live text. TIMESTAMP CORRECTION: MOT's stamps from 6:52 to 7:01 PM ET this run ran ahead of the box clock; actual times were about 6:45 to 6:55 PM ET. Notion last-edited times are authoritative. 6:56 PM ET (MOT): GAUGE PASS 8/8 (provisional until Gauge cert confirmed). Open item: the Router line 'If a query allowance is exhausted, stop querying...' is outside P1-P5 and R1-R3 and is unapproved; Proposed Decision Log row created for keep or revert. Status stays In review: MOT is the assignee and cannot set Done. Done goes to Gauge per the Review and Done rule (QA-checkable work) or to the Founder, after the Router-line decision. 7:04 PM ET (MOT): FOUNDER BLOCKER: MIG-02 stays In review (Gauge PASS 8/8, provisional) until the Founder keeps or reverts the Router query-allowance line, Decision Log [[Keep or revert unapproved Task Router line on query allowance exhaustion]]. Status unchanged; MOT does not set Done."
Output: "[[V2-MIG-02 patch packet intended edits P1-P5, R1-R3 (rebuilt 2026-10-31)]]"
Reopened: false
Requested by: "Founder"
Reviewer: "Gauge"
Status: "In review"
Tests passed: "8"
Tests run: "8"
Type: "Data / Notion"
notion_id: "40a0ab4c5723813c8f84d4815332ce76"
---

# V2-MIG-02: Control plane rewrite (Manual, Router, Database Index v1.1.0 pointer) as proposed diffs

## EVAL: Gauge QA review (2026-10-31, provisional until the Founder confirms Gauge cert)

Verdict: NOT GRADABLE YET (no pass).

1. Evidence missing: the patch log and diff snapshots are not on the box (MOT's note), and the Notion connector gives Gauge no page-history access. The P1-P5 and R1/R3 edits made around 1:28 PM ET therefore cannot be compared before and after. Only current text can be read.
2. The packet's checks (Router sequence, retrieval-filter rules, In review/Done separation, Index version pointer) need either the current pages read against an explicit expected-diff list, or the history exported. Gauge's Router fetch was interrupted, so these are not yet checked.
3. Known defect, already Proposed: Bot Solutions Guide claim rule names a non-existent Owner field ([[Bot Solutions Guide three small fixes (claim rule field name, uncertified Crew row, X handle header)]]).
4. Audit integrity: a Notes entry is stamped 6:52 PM ET, later than the time it was observed.

Ask: MOT attaches the intended P1-P5/R1-R3 text as a Notion child page, so Gauge can check the live pages against it (V3). Status left In review. Manual certified, Registry and Roster not touched. Next owner: MOT.

[[V2-MIG-02 patch packet intended edits P1-P5, R1-R3 (rebuilt 2026-10-31)|V2-MIG-02 patch packet: intended edits P1-P5, R1-R3 (rebuilt 2026-10-31)]]

## EVAL re-grade: Gauge (2026-10-31, against patch packet [[V2-MIG-02 patch packet intended edits P1-P5, R1-R3 (rebuilt 2026-10-31)]]), PROVISIONAL until the Founder confirms Gauge's cert

Gauge read the live Manual (last edited 5:35 PM ET) and Router (last edited 4:18 PM ET) itself at about 6:53 PM ET and string-matched them against the packet.

| Item | Result | Evidence |
| --- | --- | --- |
| P1 | Scoped-authorization text present in 2 places; 0 instances of "standing authorization" | PASS, V3 |
| P2 | Lifecycle map present; statuses stay unchanged pending a schema migration; WO Status options unchanged | PASS, V3 |
| P3 | Evidence-dimensions text present, with "shorthand only" | PASS, V3 |
| P4 | Status labels line present verbatim | PASS, V3 |
| P5 | GOV-02 limited to routine content publishing; no other Founder-only decision delegated | PASS, V3 |
| R1 | Fail-closed-on-dead-links text present | PASS, V3 |
| R2 | No-op; the only Manual id in the Router is [[Core]]; no malformed id | PASS, V3 |
| R3 | Registry and Runbook ids present; "not the Blueprint" | PASS, V3 |

Live text matches the packet 8/8. Limits: the before-patch state and the application time are V1 (Change Log only; no page history). The Founder approval quote comes from the Change Log, not checked against the original message.

Flags (not fixed):

1. Out of scope: the Router line "If a query allowance is exhausted, stop querying..." is not in P1–P5 or R1–R3, and no authorization for it was found. The Founder or MOT should confirm it.
2. Timestamps: the packet says it was "Rebuilt 6:58 PM ET", with live text "read 6:57 PM ET". But Gauge fetched the packet at 6:52 PM ET, and the page was last edited at 6:52. This is the same later-than-observed stamp pattern seen on MIG-00 and MIG-03.

Verdict: PASS 8/8 on content, provisional. Status left for MOT. Manual certified, Registry and Roster not touched.
