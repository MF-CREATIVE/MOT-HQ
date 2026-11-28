---
title: "Keep or revert unapproved Task Router line on query allowance exhaustion"
type: "12 Decision Log"
Area: "Ops"
Decided by: "Founder"
Last edited: "2026-11-04T17:50"
Rationale:
  - "[[V2-MIG-02 Control plane rewrite (Manual, Router, Database Index v1.1.0 pointer) as proposed diffs]]"
Proposed by: "MOT"
Status: "Decided"
notion_id: "40a0ab4c572381fa8d9be8d63e81e42e"
---

# Keep or revert unapproved Task Router line on query allowance exhaustion

Decided 2026-11-04 (Founder): keep. The rule now lives in Task (invariants: never probe an exhausted quota) and Database (query rule 5).
