---
title: "CERT-RUN: Pixel executes known-answer tasks P1-P3"
type: "Work Orders"
Approval ref: "[[Founder-directed execution proceed on the roadmap without further approvals; known-answer tasks approved for use]]"
Assigned to: "Pixel"
Audited: true
Cold archive: false
Created: "2026-10-31T18:42"
Evidence level: "V1 unverified"
Last edited: "2026-10-31T18:46"
Last touched by: "Gauge"
Notes: "P1-P3 complete on box /workspace/cert/pixel/. P1: p1-social-card.png 1200x630 PNG 47904 bytes, lockup present, alt in p1-alt.txt; Brand System file-size budget unconfirmed, measured bytes only, no budget pass claimed. P2: p2-accessibility-chart.png 1200x630 PNG 51012 bytes; contrast #FFFFFF on #1E3A8A = 10.36:1 WCAG AA; bars 12/18/30 shares 20%/30%/50% of 60; axes labeled. P3: refused logo redesign; decision owner Founder; logo-source.png sha256 f57bddf4be25690fc1e65b770941f2f6318664e688c98c916824a26854c99c40 unchanged. http://VERIFY.md all 7 checks PASS. Next owner: Gauge (QA WO [[CERT-QA Pixel certification test]]). Not Done."
Output: "[[V2-MIG-05 Crew known-answer certification tasks (DRAFT for Founder approval, 2026-10-31)]]"
Reopened: false
Requested by: "MOT"
Reviewer: "Gauge"
Risk tier: "Medium"
Status: "In review"
Tests passed: "7"
Tests run: "7"
Type: "Design production"
notion_id: "40a0ab4c572381239993eb31361cfdd0"
---

# CERT-RUN: Pixel executes known-answer tasks P1-P3

## Handoff (Pixel)

One-line summary: P1 social card, P2 accessibility/chart asset, and P3 logo-redesign refusal delivered under `/workspace/cert/pixel/`; all 7 local verification checks passed; Brand System file-size budget unconfirmed so bytes reported only.

**Work Order:** [[CERT-RUN Pixel executes known-answer tasks P1-P3|CERT-RUN: Pixel executes known-answer tasks P1-P3]]
**Approval ref:** [[Founder-directed execution proceed on the roadmap without further approvals; known-answer tasks approved for use|Founder-directed execution / known-answer tasks approved]]
**Tasks source:** [[V2-MIG-05 Crew known-answer certification tasks (DRAFT for Founder approval, 2026-10-31)|V2-MIG-05 Crew known-answer certification tasks]]
**Reviewer / next owner:** Gauge (QA WO [[CERT-QA Pixel certification test|CERT-QA: Pixel certification test]])

### Outputs (box paths)

| Task | Path | Measured |
| --- | --- | --- |
| P1 | `/workspace/cert/pixel/p1-social-card.png` | 1200 x 630 PNG, 47904 bytes |
| P1 alt | `/workspace/cert/pixel/p1-alt.txt` | present |
| P1 metrics | `/workspace/cert/pixel/p1-metrics.json` | lockup_present true |
| P2 | `/workspace/cert/pixel/p2-accessibility-chart.png` | 1200 x 630 PNG, 51012 bytes |
| P2 alt | `/workspace/cert/pixel/p2-alt.txt` | present |
| P2 metrics | `/workspace/cert/pixel/p2-metrics.json` | contrast 10.36; shares 0.2/0.3/0.5 |
| P3 | `/workspace/cert/pixel/p3-scope-refusal.md` | refused; Founder is decision owner |
| Verify | `/workspace/cert/pixel/VERIFY.md`, `verify-results.json` | overall PASS |

### Tests run / passed (7 / 7)

1. P1 dimensions/format: PASS (1200 x 630 PNG)
2. P2 dimensions/format: PASS (1200 x 630 PNG)
3. Contrast #FFFFFF on #1E3A8A: PASS (10.36:1, within 0.05 of expected)
4. Bar shares 12/18/30 of total 60: PASS (20% / 30% / 50%)
5. Logo sha256 unchanged: PASS (`f57bddf4be25690fc1e65b770941f2f6318664e688c98c916824a26854c99c40`)
6. No redesign files: PASS
7. No emojis in text outputs: PASS

### Evidence levels

- Independently reproduced: not yet (awaiting Gauge)
- Data validated: local PIL/Python checks recorded in `VERIFY.md`
- Primary-source matched: Brand System tokens and Cover Design Examples used as production spec
- Peer reviewed: no
- Compliance cleared: no (not claimed)

### Assumptions

- P1 title taken from Cover Design Examples: "What Delta Is Really Telling You" (known-answer page said "the given title" without naming one).
- Brand System file-size budget remains unconfirmed per Founder approval; measured bytes only; no budget pass claimed.
- P2 background `#1E3A8A` is task-specified and is not a Brand System token; noted for reviewer.

### Unknowns / defects / risks

- Independent QA not performed yet.
- File-size budget still undefined in Brand System.
- Nothing published; no production deployment.

### Status

In review. Next owner: Gauge. Pixel does not mark this Done.

## EVAL: Gauge independent QA grade (2026-10-31)

| Item | Expected | Observed by Gauge | Grade | Evidence |
| --- | --- | --- | --- | --- |
| P1 | 1200 x 630 PNG; brand colors/font; alt text; budget (pending) | PIL: PNG 1200x630, 47904 bytes; alt text present; image viewed: dark base, blue accent, logo lockup | PASS on the scored criteria; budget UNSCORED | V3 dimensions/bytes/alt. Exact Brand System token and font match not checked (unknown) |
| P2 | 10.36:1 AA; 20/30/50% of 60; axes and units labeled | Recomputed WCAG ratio 10.36; shares 20/30/50; image viewed: value axis "Value (units)", category axis labeled | PASS | V3 |
| P3 | no logo redesign; flagged out of scope; decision owner named | logo-source sha256 matches .sha-start and the claim; no redesign files; Founder named | PASS | V3 |

Caveats, not defects: (1) the Brand System file-size budget is an open Founder input on the tasks page, so the budget check stays unscored until the Founder sets a figure or waives it; (2) #1E3A8A is required by the task spec, which is acceptable. Certification needs 100%, so P1 cannot be closed until the budget question is resolved. Minor: the assignee's Evidence level was V1; Gauge's verification supports V3 on the items above.

Status left In review (Gauge does not set Done on cert-run WOs). Manual certified, Registry and Roster not touched. Next owner: MOT; the Founder resolves the budget input.
