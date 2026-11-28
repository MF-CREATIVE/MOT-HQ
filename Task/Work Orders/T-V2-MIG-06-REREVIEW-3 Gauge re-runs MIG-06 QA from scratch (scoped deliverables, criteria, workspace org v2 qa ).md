---
title: "T-V2-MIG-06-REREVIEW-3: Gauge re-runs MIG-06 QA from scratch (scoped deliverables, criteria, /workspace/org/v2/qa/)"
type: "Work Orders"
Assigned to: "Gauge"
Audited: false
Cold archive: false
Created: "2026-10-31T20:37"
Depends on:
  - "[[V2-MIG-06 Independent QA of V2 migration deliverables (shadow mode)]]"
Evidence level: "V1 unverified"
Last edited: "2026-10-31T20:37"
Last touched by: "MOT"
Notes: "Created 2026-10-31 8:37 PM ET by MOT (discrepancy remediation, Gauge G-01 / audit C-01). Purpose: make the MIG-06 QA gradable from scratch. Do NOT change MIG-06 Status [[V2-MIG-06 Independent QA of V2 migration deliverables (shadow mode)]] or decide Founder Proposed [[V2-MIG-06 confirm Done or reopen (Status Done conflicts with its Notes)]]. The original 16-item list (PASS 11 / REVISE 5) was never recorded, so this WO defines a fresh scope."
notion_id: "40b0ab4c572381df9974f0f9bcb04c73"
---

# T-V2-MIG-06-REREVIEW-3: Gauge re-runs MIG-06 QA from scratch (scoped deliverables, criteria, /workspace/org/v2/qa/)

DELIVERABLES and CRITERIA (one verdict each: PASS / REVISE / HOLD / REJECT, with an evidence level):
(1) V2-MIG-00 [[V2-MIG-00 Phase 0 inventory and preservation baseline]]: the baseline child page [[V2-MIG-00 Phase 0 baseline (rebuilt 2026-10-31)]] exists and matches the Database Index; the site checklist matches a live curl. Grade ignoring the CF ratify item, which is Founder.
(2) V2-MIG-01 [[V2-MIG-01 Founder decisions GOV-01 03 04 06 10 authority reconciliation]]: GOV-01/02/03/04/06/10 on the 00 Charter match the reconciliation excerpt /workspace/org/v2/mig-01-evidence/http://reconciliation-register-GOV.md.
(3) V2-MIG-02: Manual, Router and Database Index v1.1.0 pointer are live and consistent; list any unapproved lines.
(4) V2-MIG-03 [[V2-MIG-03 Phase 3 asset migration (SOP pass, content finance data preservation)]]: REDO-R and REDO-L evidence under /workspace/org/v2/mig-03-evidence/ passes sha256sum -c; no V1 data deleted.
(5) V2-MIG-04 [[V2-MIG-04 Engineering readiness (schemas, validators, CI) on MF-CREATIVE MindOverTicks]]: pr3-snapshot-b runs the stated tests. Mark HOLD for the PR #3 head until the GitHub grant exists.
(6) V2-MIG-05: Roster has 17 rows; six Crew bots exist; CERT-RUN rows carry Output paths; no Manual certified is set without a Registry record.
(7) V2-MIG-07 [[V2-MIG-07 Cutover acceptance package for Founder]]: the package exists or is listed in /workspace/org/v2/mig-07-evidence/http://MISSING.md.
(8) Negative tests: at least 3 seeded checks that a bad deliverable fails (for example a missing file, a Status Done with empty evidence, and a self-review).
OUTPUT: /workspace/org/v2/qa/http://T-V2-MIG-06-REREVIEW-3-RESULT.md, /workspace/org/v2/qa/http://negative-tests.md and /workspace/org/v2/qa/SHA256SUMS; put the path in Output. Rules: read-only; Gauge sets In review, never Done; the Founder or an independent reviewer accepts. Gauge reviews migration deliverables here, not its own certification.

Reopened: No
Requested by: MOT
Reviewer: Gauge (runs review); acceptance by Founder or independent reviewer
Status: Queued
Type: QA
