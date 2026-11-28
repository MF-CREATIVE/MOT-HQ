---
title: "Implement Google AI Studio image-generation gateway"
type: "Work Orders"
Assigned to: "MOT"
Audited: false
Blocks:
  - "[[Implement Google image-generation expense tracking and reconciliation]]"
Cold archive: false
Created: "2026-10-30T19:09"
Last edited: "2026-11-03T21:05"
Notes: "Cancelled 2026-11-28 (Founder): Fal replaces Google AI Studio for all image generation; see Image Provider. Do not start until the Founder account setup and secure handoff Work Order is Done. Follow the Google AI Studio — Visual Production & Cost Control SOP. Build an authenticated server-side gateway; keep the Google API credential out of bot-visible context, Notion, GitHub, and frontend code. Integrate gemini-nano-banana-2.1, implement 2K cover default and asset processing, request IDs/idempotency, per-request cost estimates/logging, monthly cap enforcement, 80% alert and 100% hard stop, retries/failure handling, and a kill switch. Do not activate paid production generation until the Founder approves after independent QA."
Reopened: false
Requested by: "Founder"
Status: "Cancelled"
Type: "Code"
notion_id: "4090ab4c572381dfbc9ed25e197307b5"
---

# Implement Google AI Studio image-generation gateway

## Routing reconciliation — 2026-11-03

Former assigned role: Web Developer. Current accountable triage: MOT. Functional route: Forge (implementation); Gauge (independent QA). Status, original scope, deliverables and evidence are preserved. MOT must assign a bounded authorized executor and independent reviewer before further work; this change does not certify or activate an agent or expand any grant.

## Outcome

A secure, tested server-side image-generation gateway allows authorized bots to request MOT visuals through Google AI Studio without receiving the Google API key.

## Inputs

- [[Image Provider]]
- Completed Founder handoff Work Order (dependency)
- Existing MOT Cloudflare/GitHub architecture and current bot platform capabilities

## Steps

1. Inspect the bot's supported API calling, secret-management, authentication, and network controls. Document any limitation before choosing an architecture.
2. Implement the gateway using a server-side secret binding. Do not expose the Google key to browser clients, bot prompts, shared files, or the repository.
3. Integrate the supported Gemini API/SDK using model ID `gemini-nano-banana-2.1`.
4. Enforce request validation, allowed models/resolutions, payload size, per-bot request authentication, rate limits, idempotency, timeouts, bounded retries, and a kill switch.
5. Default cover jobs to 2K. Preserve safe margins for crop to 1200 × 630; add exact approved logo/wordmark/title through deterministic compositing.
6. Estimate cost before execution; log every attempt and actual usage/cost when returned. Enforce the Founder-approved monthly hard cap in the gateway, not only in a prompt.
7. Add tests for successful generation, bad credentials, unauthorized caller, over-budget call, duplicate request, timeout, failed output, unknown cost, and disabled kill switch.
8. Provide a documented bot-facing request contract, response format, secret rotation procedure, rollback, and evidence.

## Acceptance criteria

- No Google credential appears in Git history, frontend bundle, bot-visible prompt/context, or Notion.
- Gateway only accepts authorized requests and allowed model/resolution values.
- Every call and retry is logged and deduplicated correctly.
- 80% budget warning and 100% hard stop pass tests.
- A test cover is generated, composited with the exact brand assets, and delivered at 1200 × 630.
- Usage/cost is reconciled with Google AI Studio dashboard for the test period.
- Independent QA passes; Founder explicitly authorizes production activation.

## Stop conditions

If the bot runtime cannot securely call the gateway or the platform's shared environment would expose credentials, stop and propose a safer architecture. Do not paste the API key into a bot to work around this limitation.
