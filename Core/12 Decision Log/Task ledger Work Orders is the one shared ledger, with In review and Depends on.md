---
title: "Task ledger: Work Orders is the one shared ledger, with In review and Depends on"
type: "12 Decision Log"
Area: "Org"
Decided by: "Founder"
Last edited: "2026-11-04T17:50"
Rationale: "Before the rebuild, Done meant submitted, not accepted, and dependencies lived only in Notes. The rebuild adds Status In review (a different role sets Done) and a Depends on relation. Already applied; ratify or revert. Risk: dashboard code that lists Work Order statuses must tolerate In review."
Proposed by: "Architect"
Status: "Decided"
notion_id: "4070ab4c5723810e89f8d15eb68562fa"
---

# Task ledger: Work Orders is the one shared ledger, with In review and Depends on

Decided 2026-11-04 (Founder): ratified. Task makes Work Orders the system of record, with In review set by the assignee, Done set by a different role, and Depends on gating every start.
