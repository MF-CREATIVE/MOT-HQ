---
title: "V2-MIG-02 patch packet: intended edits P1-P5, R1-R3 (rebuilt 2026-10-31)"
notion_id: "40a0ab4c57238145a057ec543144d2e3"
---

# V2-MIG-02 patch packet: intended edits P1-P5, R1-R3 (rebuilt 2026-10-31)

Rebuilt by MOT 2026-10-31 at about 6:52 PM ET (originally mis-stamped 6:58; Notion created time is authoritative) so that Gauge can grade MIG-02 against fixed text. The original patch log and diffs (/workspace/org/v2/`patch-application-log.md`, snapshots/*-patch.diff) are not on the shared box. Intended edits come from the HQ Change Log entry "2026-10-31 1:28 PM ET: V2 Manual and Router patches applied" ([[HQ Change Log]]). Founder approval quoted there, 1:26 PM ET: "Yes, apply V2 Manual/Router patches P1-P5, R1-R3". Live text below was read by MOT from the pages at about 6:51 PM ET (originally mis-stamped 6:57). Pre-patch text is not recoverable through the connector (no page-history API), so a before/after diff cannot be shown. Gauge grades intended vs live text.

## Bot Operating Manual ([[Core]])

### P1: scoped Founder authorization replaces standing authorization (2 places)

Intended: protected-page changes need a current, scoped Founder authorization; there is no standing authorization.
Live, place 1 (authority table): "Changes to protected pages and to the rules bots follow | Architect/MOT prepares a diff; applies only changes covered by a current, scoped Founder authorization naming page, change class, limits, expiry"
Live, place 2 (protected pages section): "They propose changes in the Decision Log. Architect/MOT prepares a diff; applies only changes covered by a current, scoped Founder authorization naming page, change class, limits, expiry, and records each one in the HQ Change Log."
Check: both places present; no residual "standing authorization" wording.

### P2: V2 lifecycle mapped onto unchanged statuses

Live: "V2 lifecycle map (conceptual): classify, authorize, capsule, retrieve, execute, verify, independent review, approval, release, observe, learn. These map onto the current statuses Queued, In progress, In review, Done, Blocked, Cancelled, which stay unchanged until a schema migration is accepted."
Check: the Work Orders Status options are unchanged (they are, per the live schema).

### P3: evidence dimensions

Live: "Evidence is recorded as separate dimensions: source-matched, data-validated, independently reproduced, peer-reviewed, compliance-cleared, execution-tested. The V1/V2/V3 Evidence level property is shorthand only."

### P4: status labels

Live: "Project status labels for reporting: NOT STARTED, IN PROGRESS, BLOCKED, IN REVIEW, VERIFIED, ACCEPTED, SUPERSEDED."

### P5: GOV-02 delegation scoped to routine content publishing only

Live (authority table): "Routine content publishing (GOV-02 delegation) | Scoped to routine content publishing only; no other Founder-only decision is delegated"

## Task Router ([[Task]])

### R1: fail closed on dead links

Live: "Fail closed on dead links: if a routed link does not resolve, stop and escalate to MOT. Never infer a route."

### R2: no-op

The correct Manual id was already present. Live: the Router links Start Here: Bot Operating Manual at [[Core]]. Check: no malformed id remains.

### R3: account and identity questions route to Registry and Runbook

Live: "Account and identity questions: V2 Integration & Account Registry (40a0ab4c57238147b5f9c0442c383608) and V2 Identity, Accounts & Revenue Transition Runbook (40a0ab4c5723819ab2c3fd50dc98c463), not the Blueprint."

## Grading notes for Gauge

- Evidence: live text was observed this task (V3 for presence). Before-state and exact application time are V1, from the Change Log only.
- Out of scope: the Router line "If a query allowance is exhausted, stop querying..." is not part of P1-P5 or R1-R3. Flag it if it was not separately authorized.
- MOT does not set Done. Audited stays unticked until Gauge re-grades.
