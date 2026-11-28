---
title: "Implement Google image-generation expense tracking and reconciliation"
type: "Work Orders"
Assigned to: "MOT"
Audited: false
Cold archive: false
Created: "2026-10-30T19:09"
Depends on:
  - "[[Implement Google AI Studio image-generation gateway]]"
Last edited: "2026-11-03T21:05"
Notes: "Do not start until the gateway integration Work Order is Done. Follow the Google AI Studio — Visual Production & Cost Control SOP and existing MOT Finance workflow. Implement request-level cost ledger/reporting and reconcile Google AI Studio usage/billing with the Transactions — 14 Ledger. Do not create duplicate accounting records or mark estimates as actual expenses. Founder controls budget increases."
Reopened: false
Requested by: "Founder"
Status: "Queued"
Type: "Data / Notion"
notion_id: "4090ab4c5723815885b6ffa198c8287e"
---

# Implement Google image-generation expense tracking and reconciliation

## Routing reconciliation — 2026-11-03

Former assigned role: Ops Lead. Current accountable triage: MOT. Functional route: MOT triages; Anvil implements. Status, original scope, deliverables and evidence are preserved. MOT must assign a bounded authorized executor and independent reviewer before further work; this change does not certify or activate an agent or expand any grant.

## Outcome

A verified expense-control and reconciliation workflow reports the full cost of MOT image generation and prevents spending beyond the Founder-approved cap.

## Steps

1. Inspect the gateway's request log and Google AI Studio usage/billing export capabilities.
2. Define the request-level usage ledger fields required by the SOP: timestamp, Work Order/content ID, bot, model, resolution, operation, attempts, estimated/actual cost, status, asset path, and evidence.
3. Implement monthly totals by model, resolution, asset type, Work Order, and bot; include failed/rejected/revision attempts and cost per accepted asset.
4. Implement 80% warning and 100% hard-stop monitoring using the gateway-enforced cap. Alert Founder/Ops Lead; no bot can raise the cap.
5. Reconcile request-level totals against Google AI Studio usage/billing records weekly during launch and monthly thereafter.
6. Record actual business expenses once in the existing [14 Ledger](https://app.notion.com/p/01fc7f26d1a14ad19a124d2ef40269b3?pvs=21), following [Finance](https://app.notion.com/p/Finance-4070ab4c572381e7b56fc5b83dea3306?pvs=21). Keep estimates separate from reconciled amounts.
7. Produce a sample monthly report and document exception handling for unknown or mismatched charges.

## Acceptance criteria

- Every gateway request and retry has a unique, auditable cost record.
- Dashboard totals reconcile to Google's usage/billing evidence within documented rounding/timing differences.
- Failed generations and revisions are included in total spend.
- 80% warning and 100% stop behavior are tested.
- Canonical accounting ledger receives one real expense entry per transaction, with evidence.
- No unsupported zero balance, estimated actual, or duplicate expense is reported.

## Reviewer

Independent QA verifies calculations and budget enforcement. Founder approves production activation and any spending cap change.

## Additional mandatory scope — prepaid credit-balance monitoring

Implement the monitoring requirements in Section 10 of the [[Image Provider|Google AI Studio — Visual Production & Cost Control SOP]]. Verify whether the actual remaining prepaid credit is available through a supported Google billing source for this account. Do not assume a budget API or usage export equals the actual prepaid balance. Prefer a read-only supported source with daily refresh and timestamp. If unavailable, create a clearly labelled usage-based estimate and weekly Founder manual verification; stale/unknown data must be flagged. Provide 50%, 25%, and 10% balance alerts plus 14-, 7-, and 3-day depletion forecasts; pause nonessential generation at critical levels and stop paid requests at zero credit/payment failure. Never enable bots to top up or change payment methods. Add source verification, alert tests, sample daily report, and Founder sign-off to acceptance criteria.

## Additional mandatory scope — prepaid credit-balance monitoring

Implement the monitoring requirements in Section 10 of the [[Image Provider|Google AI Studio — Visual Production & Cost Control SOP]]. Verify whether the actual remaining prepaid credit is available through a supported Google billing source for this account. Do not assume a budget API or usage export equals the actual prepaid balance. Prefer a read-only supported source with daily refresh and timestamp. If unavailable, create a clearly labelled usage-based estimate and weekly Founder manual verification; stale/unknown data must be flagged. Provide 50%, 25%, and 10% balance alerts plus 14-, 7-, and 3-day depletion forecasts; pause nonessential generation at critical levels and stop paid requests at zero credit/payment failure. Never enable bots to top up or change payment methods. Add source verification, alert tests, sample daily report, and Founder sign-off to acceptance criteria.
