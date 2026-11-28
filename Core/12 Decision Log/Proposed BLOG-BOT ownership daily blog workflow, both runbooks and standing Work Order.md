---
title: "Proposed BLOG-BOT ownership: daily blog workflow, both runbooks and standing Work Order"
type: "12 Decision Log"
Area: "Content"
Date: "2026-11-07"
Last edited: "2026-11-07T11:51"
Rationale: "Propose transferring blog author/publisher responsibility from Claude daily blog tasks to BLOG-BOT, with DATA-BOT factual review and separate release gates. Record exact affected pages and Work Order now; do not edit them or activate replacement schedules."
Proposed by: "Founder"
Status: "Proposed"
notion_id: "4110ab4c572381ce8859df4f532c14c7"
---

# Proposed BLOG-BOT ownership: daily blog workflow, both runbooks and standing Work Order

## Proposal only

Stephen approved creating this Proposed Decision Log entry, not a runtime cutover, publication, deployment, protected-page edit or Work Order reassignment. Decided by remains unset.

## Proposed change

BLOG-BOT becomes the accountable blog author/publisher role replacing the Claude daily blog tasks. DATA-BOT prepares or checks evidence and independently fact-checks BLOG-BOT output. Preserve distinct production and review responsibilities; WEB-BOT supplies separately assigned code/covers/design work. Resolve independent editorial/release review explicitly; do not silently transfer or remove Gauge gates.

## Exact affected targets

- [[Blog Post]]: propose replacing the runtime/ownership references with the approved BLOG-BOT contract while retaining research, fact-check, editing and release gates.
- [Runbook: Daily blog post (develop and stage)](../../Task/Runbook%20Daily%20blog%20post%20(develop%20and%20stage)%204110ab4c57238105afe7fad9bc59f558.md): propose BLOG-BOT ownership and DATA-BOT evidence/fact-check handoffs.
- [Runbook: Daily blog post (deploy)](../../Task/Runbook%20Daily%20blog%20post%20(deploy)%204110ab4c572381589d0aec9c057629e9.md): propose BLOG-BOT release responsibility only through an explicitly authorized deployment path with existing checks and rollback.
- [[Daily blog post develop at 12 00 AM (available for review), deploy at 8 00 AM ET (standing automation)|Daily blog post: develop at 12:00 AM (available for review), deploy at 8:00 AM ET (standing automation)]]: propose Assigned to / owner documentation = BLOG-BOT only after that value and grant are approved. Preserve Notes, Approval ref, evidence, dependencies, history and stop behavior.

## Cutover and safety conditions

The observed workflow uses development/staging at 6 AM and deployment at 8 AM America/New_York. This proposal does not change timing, turn schedules on/off or claim a cutover occurred. A future authorized cutover must coordinate disabling/replacing old tasks to avoid duplicate releases, verify representative staged output and review handoff, and retain a rollback path. A failed or missing evidence gate remains a hold. New roster/field values must exist before any reassignment. These are proposed implementation conditions, not permission to perform them now.
