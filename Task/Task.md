---
title: "Task"
notion_id: "4090ab4c5723816c8c34f5ed1780696b"
---

# Task

> **Cutover 2026-11-28.** Notion is retired. Every Notion read or write in this runbook now means the matching note or folder in this repo (`AGENTS.md`, Notion → vault translation), committed to GitHub. Images and video: Fal only. Code: OpenCode only.

`class Task extends Core` — every unit of work, for every agent. Instances: Work Orders.

## Runbooks: scheduled jobs start here

Each scheduled job reads one runbook, a single page compiled from the classes it lists, instead of walking the class tree. The job opens a class only for a situation its runbook does not cover, and then only the section it needs.

| Scheduled task | Runbook |
| --- | --- |
| MOT daily blog post: develop and stage (6 AM) | [Runbook: Daily blog post (develop and stage)](Task/Runbook%20Daily%20blog%20post%20(develop%20and%20stage)%204110ab4c57238105afe7fad9bc59f558.md) |
| MOT daily blog post: deploy (8 AM) | [Runbook: Daily blog post (deploy)](Task/Runbook%20Daily%20blog%20post%20(deploy)%204110ab4c572381589d0aec9c057629e9.md) |
| MOT nightly X posts (4); MOT 8:10am blog share on X | [Runbook: X posts (nightly batch and blog share)](Task/Runbook%20X%20posts%20(nightly%20batch%20and%20blog%20share)%204110ab4c5723819abc70c30c2b89611d.md) |

**Rebuild rule.** Classes stay canonical. Whoever changes a class updates, in the same edit, every runbook whose header lists that class, and notes both in HQ Change Log. If a runbook and a class disagree, the class wins; the job follows the class and logs Escalated. A new recurring job gets its own runbook before it is scheduled.

## Dispatch

Classify the task, then read the class it routes to, plus that class's ancestors. Do not browse.

| Task type | Class | Also read |
| --- | --- | --- |
| A scheduled job | Its runbook (above) | The rows the runbook names |
| Assignment, queue, handoff | Task | Own Roster row, assigned Work Order, dependencies |
| Blog post | [[Blog Post]] | Target Posts row, source pack |
| X post | [[X Post]] | Target X Posts row, Automations 2 |
| Glossary term | [[Glossary Term]] | Exact 05 Glossary row, its evidence |
| Cover, chart, image, design | [[Visual]] | Brand, target asset |
| Affiliate link, tool tip, review | [[Monetization]] | Legal section 4 |
| Research, factual claim | [[Knowledge]] | Exact source record, primary evidence |
| Market statistic, probability | [[Market Statistic]] | Source Directory, exact record |
| Website, code, deployment | [[Site]] | Software, Work Order, tests |
| Anything automated: API, script, browser, schedule, email | [[Automations]] | Sections for the platform touched |
| Legal, compliance | [[Legal]] | Exact asset or claim |
| Money | Automations 10 | Core decision rights (Founder only) |
| Accounts, identity, credentials | [[Account]] | Exact registry row |
| Agent or system change | [[Agent]], Core | Decision Log; protected pages follow the approval route |
| Something broke or is unclear | [[Exceptions]] |  |

Use [[Database]] only for an exact ID, property, option or relation. Fetch the live schema only when a write depends on it or Database flags it as reconstructed.

## Method: run()

Every task follows this sequence. Subclasses override `retrieve` and `verify`; the sequence never changes. Do not skip gates or repeat finished stages without a reason.

1. **Parse.** Extract outcome, deliverable, scope, deadline, constraints, acceptance criteria, forbidden actions. If a gap would change the result, ask one precise question; otherwise use the established standard and record the assumption. Never invent a decision to avoid asking.
2. **Authorize.** Confirm you own the task, your Roster row permits the action, every Depends on row is Done, and no Founder or Architect approval is needed. If your Roster Status is Paused, do nothing and say so. Empty queue: report it and stop; never hunt in other queues. Otherwise stop before changing anything.
3. **Claim.** Set Owner to yourself (Work Orders: Status = In progress) and Last touched by. If another run holds the claim, stop.
4. **Retrieve.** Pull your queue once with your Roster filter, oldest Last edited first. Open the target record, direct dependencies, the class (or runbook) and evidence. Expand one source layer at a time, only to resolve a documented gap, conflict or stale source, and record why. Stop when every decision and acceptance criterion is supported. Reuse verified source packs when scope and version match. Never trade recall, evidence or safety for fewer reads.
5. **Plan.** A short checklist of deliverables, sequence, risks, tests, rollback. Define tests from acceptance criteria before doing the work. Multi-step work needs a Work Order.
6. **Execute.** Small, reversible, idempotent batches. Compute with code, not memory. Preserve values, relations, provenance and authorship. Existing schema and options only. Save checkpoints after meaningful state changes.
7. **Verify.** Check the saved state, not the intended action. Compare every acceptance criterion. Reconcile counts, versions, links and relations. Seek disconfirming evidence on high-impact claims. Mark what could not run Not tested; that keeps the item out of Done.
8. **Audit.** Record changed objects, before and after where material, evidence, tests and results, exceptions, open risks, next owner.
9. **Handoff.** Set status, next Owner, one-line note, Output, Evidence level. The assignee submits In review; an independent reviewer decides Done. Chat is never the record.
10. **Stop.** Stop when criteria pass and the handoff is complete. No polishing, no broadened scope, no speculative follow-ups. Also stop and escalate on: conflicting authority, missing permission or source, schema mismatch, missing option, uncertain legal or data rights, destructive action, untested critical behavior, material evidence gap.

## Attributes: Work Order

Status flow: Queued, In progress, In review, Done. Side states: Blocked, Cancelled. Field names and values: Database.

Before execution every non-trivial order states:

1. **Objective:** the result and why it matters.
2. **Deliverable:** exact artifact, record, output path or decision brief.
3. **Owner:** one accountable assignee; supporting contributors only when named.
4. **Inputs:** canonical links, versions, data.
5. **Scope:** included work, exclusions, bounded target set.
6. **Constraints:** authority, permissions, quota, security, compliance, time.
7. **Dependencies:** Depends on relations.
8. **Acceptance criteria:** observable, testable pass conditions.
9. **Verification:** independent reviewer and test method.
10. **Stop conditions:** uncertainty, permission failure, source conflict, retry ceiling, decision owner.

Dispatch template:

```jsx
WO: <title>   Row: <Notion link>
To: <assignee>   From: <requester>
Deliver: <one deliverable>
Inputs: <links, files, specs>
Output: <exact format + where it goes>
Done when: <checklist; every item testable>
Don't touch: <limits>
Due: <time>   Reviewer: <different role>
```

## Invariants

- Check for an existing Work Order or artifact before creating one; improve it, never recreate it. One accountable assignee per order; one task, one owner, one deliverable.
- Never start before every Depends on row is Done. Blocked: put the specific reason and next action in Notes, and continue safe independent work.
- Assignee sets In review with Output and Evidence level filled, never Done. A different role sets Done after checking each Done when item: Forge or Gauge for Code (never the author), Gauge for QA-checkable work, MOT for the rest, the Founder for Founder-assigned orders. A failed review returns to In progress with a fix list in Notes and Reopened checked.
- Bulk writes of 10 or more rows need a Work Order: batches of up to 100, confirm the count with a query, reconcile attempted, succeeded, failed, skipped and duplicate counts, log one Bulk write entry. If counts do not reconcile, stop; never rerun blindly.
- Two failed attempts at the same thing: stop, set Blocked, report the exact error. A retry must change something specific. Never replay a write after an ambiguous timeout: inspect current state first. Never probe an exhausted quota; wait for reset and use only permitted page reads or saved views.
- Scope change: the assignee may choose implementation inside approved scope. A changed objective, audience, acceptance criterion, budget, risk class, permission or release boundary needs an authorized amendment before affected work continues. Record old and new versions, reason, approver, affected outputs, regression tests. Never silently overwrite the brief.
- Parallelism only for independent deliverables with distinct owners and non-overlapping write targets. Serialize writes to the same record, file, branch or production surface.
- Use the least expensive tool that meets required accuracy, privacy and freshness. Check tool availability and permissions before a consequential action. Use deterministic code for repeatable arithmetic and validation.
- Agreement among agents that share a source or assumption is not independent verification.
- Keep Cold archive = true and terminal statuses out of ordinary queues. Clear Cold archive before reopening work. Retrieve only the last 14 days of telemetry unless an exact older record is needed for evidence, a dependency or an audit.
- The same procedure three times: propose a reusable skill to MOT, linked from the relevant class.
- Friction worth recording goes in Work Order Notes or the Activity Log.

## Methods: verify() by type

| Work type | Required before In review |
| --- | --- |
| Research, statistics | Exact claim; primary source; instrument or universe; sample and N; denominator; method; units; time and session; caveats; source vintage; reproducibility status |
| Educational content | Reader intent; promised value; sourced claims; defined terms; demonstration suited to subject; limitations; readable structure; originality; legal and disclosure checks |
| Visual, design | Brand; hierarchy; contrast; type; spacing; mobile legibility; chart integrity; labels and units; no decorative clutter; image rights |
| Website, code | Spec compliance; functional tests; responsive behavior; accessibility; performance; security; no broken links; deployment approval and rollback |
| Compliance | Applicable jurisdiction, platform and provider rules; source currentness; disclosure; licensing and data rights; claims; escalation tier; evidence retained; fail closed |
| Database, operations | Correct target and schema; no duplicate; relations preserved; counts reconciled; status and owner correct; read-back; Activity Log entry |

Testing: test the smallest representative case, edge cases, failure paths, permissions and regression risk. For code, run build, lint and type checks where available. For automations, test dry run, idempotency, rate limits, retry bounds, failure alerts, permissions and stop behavior before activation. Never claim a test that did not run. Independent review detail: [[Review]].

## Instances and children

[[Work Orders]]

[[Exceptions]]

[Runbook: Daily blog post (develop and stage)](Task/Runbook%20Daily%20blog%20post%20(develop%20and%20stage)%204110ab4c57238105afe7fad9bc59f558.md)

[Runbook: Daily blog post (deploy)](Task/Runbook%20Daily%20blog%20post%20(deploy)%204110ab4c572381589d0aec9c057629e9.md)

[Runbook: X posts (nightly batch and blog share)](Task/Runbook%20X%20posts%20(nightly%20batch%20and%20blog%20share)%204110ab4c5723819abc70c30c2b89611d.md)

[[Lint post and X checks|Lint: post and X checks]]

[Runbook: Pinterest pin (8:20 AM)](Task/Runbook%20Pinterest%20pin%20(8%2020%20AM)%204120ab4c572381deb641dd581ad8affd.md)

[Runbook: Index recent blog posts (12:00 AM)](Task/Runbook%20Index%20recent%20blog%20posts%20(12%2000%20AM)%204120ab4c572381a1938fcc50b8d3438f.md)

[[Runbook Rebuild article production (1 07, 2 07, 3 07 AM)|Runbook: Rebuild article production (1:07, 2:07, 3:07 AM)]]

[[Runbook Rebuild publish slot (8 00 AM, 1 00 PM, 6 00 PM)|Runbook: Rebuild publish slot (8:00 AM, 1:00 PM, 6:00 PM)]]
