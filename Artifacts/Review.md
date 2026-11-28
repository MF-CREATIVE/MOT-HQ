---
title: "Review"
notion_id: "4090ab4c572381e5acb3ebb1156ef6b4"
---

# Review

`method Artifacts.review()` — independent QA and release, for every artifact. Prevents the creator from approving their own work and incomplete or noncompliant work from reaching publication, deployment or operational use.

## Roles

- Producer: creates the deliverable and submits it In review.
- Reviewer: a different authorized agent or human; inspects the actual artifact and evidence.
- Release owner: authorizes publication/deployment only when all required gates pass.
- Founder: retains approval for reserved decisions and high-impact exceptions.

One person or agent may not act as both producer and independent reviewer for the same deliverable.

## Review sequence

1. Confirm scope and acceptance criteria from the Work Order.
2. Open the saved deliverable and verify its current version.
3. Inspect source evidence and provenance; do not rely on producer summary.
4. Execute the relevant test checklist independently.
5. Record each check as Pass, Fail, Not tested or Not applicable with a reason.
6. Return specific defects to the producer; preserve the original evidence.
7. Re-review changed sections and regression-sensitive areas.
8. Approve only when all mandatory gates pass and reserved approvals are present.

## Review results and states

A review returns one disposition, the same four words everywhere (defined once in [[Content]], Ship gate): **PASS**, **REVISE**, **HOLD**, **REJECT**. The artifact's own database holds its state; for blog posts that is the Posts Status (Idea, In production, Ready, Published, Held, Needs refresh, Killed). For other artifacts, record the disposition on the Work Order. A release that is reverted gets Held with the reason and an incident record.

Approval is not publication. A successful API call is not proof of a correct release. Verify the live result.

## QA checklist by deliverable

### Research and statistics

- Source supports the exact claim and timeframe.
- Population, instrument, venue, session, sample, denominator, units and exclusions are explicit.
- Transformations and calculations are reproducible.
- Uncertainty and limitations are visible.
- Source matching, data validation and independent reproduction are separately labeled.

### Content

- Answers a real reader question and delivers the main point early.
- Logical explanation, concrete example and practical application.
- No unsupported claims, misleading certainty or unmarked hypothetical data.
- Correct citations, disclosures, licensing and attribution.
- Clear hierarchy, readable paragraphs, useful visuals and mobile legibility.
- No filler, engagement bait or false urgency.

### Visuals and charts

- Accurate data, scales, labels, units, source and timeframe.
- Contrast, legibility, hierarchy and responsive behavior checked.
- Visual adds explanatory value and does not distort meaning.
- Rights and permitted use confirmed.

### Code, website and integrations

- Acceptance tests, edge cases, error paths and regression checks run.
- Permissions, input validation, security and data handling checked.
- Responsive/accessibility basics checked where applicable.
- Deployment authorization, rollback plan and post-release verification present.

### Final content QA

Blog posts use the one checklist in [[Blog Post]], finalQA(), split into lint, run and reviewer checks. X posts use the five checks in [[X Post]]. Any math mismatch fails and is never waived as low severity.

### Compliance

- Current applicable policies and jurisdiction identified.
- Claims, disclosures, data rights, privacy, licensing and platform rules checked.
- Automated gate version and exact checks recorded when deployed.
- Missing or inaccessible requirements cause HOLD, not assumed PASS.

## Evidence format

Every review records: Work Order; artifact/version; reviewer; timestamp; checklist version; check-by-check result; evidence links; defects; residual risk; decision; next owner. No credentials or unnecessary personal data.

## Fail-closed rule

Any mandatory Fail, Not tested, missing evidence, unresolved HOLD, or missing reserved approval blocks release. Exceptions require explicit authorized approval and a recorded rationale. Never silently waive a gate.
