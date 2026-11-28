---
title: "Image Provider"
notion_id: "4090ab4c5723819f97d1e4cf77934959"
---

# Image Provider

`class ImageProvider extends Visual` — the image and video generation provider and its cost controls.

**Provider (Founder decision 2026-11-28): Fal (fal.ai), for 100% of image and video generation.** No other generator is used for any MOT asset. This supersedes the earlier Google AI Studio / Nano Banana default, the FLUX.2 Workers AI exception, the `mot-imagegen-staging` staging path and FREE-GEN v1; those are retired (history in [[HQ Change Log]] and [[12 Decision Log]]). See [[Development Stack]].

**Models.** Fal hosts many models, billed per image, per megapixel or per second of video. The approved model for each job is recorded here with its price before first use; no silent substitution. A model change needs a Decision Log row and an update to this table.

| Job | Model on Fal | Price basis | Status |
| --- | --- | --- | --- |
| Cover artwork (right side of the cover template) | To be chosen by the Founder | Per image or megapixel | Not yet set |
| In-post illustration | To be chosen by the Founder | Per image or megapixel | Not yet set |
| X and Pinterest art | To be chosen by the Founder | Per image or megapixel | Not yet set |
| Video | To be chosen by the Founder | Per second | Not yet set |

Same content rules as before: illustration only, never charts, data, text or the logo (F1, F2); every request recorded in the cost record below. Deterministic parts of every visual are drawn in code (OpenCode).

**Calling Fal.** Requests go through a small server-side gateway (a Cloudflare Worker) that holds the Fal key as a Worker secret, enforces the budget and writes the cost record. Agents never hold the key. Until the gateway is accepted, a session may call Fal directly only with a Founder-supplied key in a secret store, never pasted into a file, chat or commit.

## Attributes: output

- **Covers:** 2K by default, with margin for a clean crop to 1200×630.
- **Other illustrations:** 1K; 2K when legibility or display size justifies it. 4K needs a specific reason in the Work Order.
- Optimized WebP or AVIF, keeping a source master when useful. Every generation and edit is billable; count failures, rejects and revisions.
- Reference prices, not guarantees (recheck official pricing): about $0.0504 per 2K image, $0.0336 per 1K, $0.113 per 4K.
- Use approved reference images and prompt templates. Upload private, licensed or third-party assets only with rights and permission. No fabricated prices, statistics, probabilities, levels or outcomes in images.

## Methods: setup() (Founder)

Official entry: [fal.ai](https://fal.ai), [docs](https://fal.ai/docs), [pricing](https://fal.ai/pricing).

1. Sign in with a Founder-controlled account; recovery stays independent of agents.
2. Create an API key dedicated to MindOverTicks; label it (for example `mot-prod`).
3. Add billing or credits only when ready; confirm the live screen.
4. Set a spend limit or alert in the Fal dashboard if offered. Alerts notify; they may not block.
5. Store the key as a Cloudflare Worker secret on the gateway Worker. Never in this vault, chat, a Work Order, GitHub, code, browser JavaScript or a prompt.
6. Record non-secret metadata only: account label, key label, billing status, approved budget, gateway location, date tested, verifier.
7. Billing ownership, recovery, payment methods and spend increases stay with the Founder.

## Methods: generate()

1. **Brief:** why a visual is needed, its purpose, claims, type.
2. **Direction:** design role writes composition, aspect, resolution, constraints, references, overlay text, alt-text intent.
3. **Source check:** fact-check confirms factual claims and data, or remove or label hypothetical.
4. **Budget check:** gateway checks remaining budget; if cost is unknown or the cap would be exceeded, block and escalate.
5. **Generate:** approved model and resolution; record the request before or atomically with execution.
6. **Compose:** add logo, wordmark, titles and labels programmatically.
7. **QA:** independent check of brand, facts, spelling, crop, artifacts, legibility, contrast, mobile, logo, relevance, rights, alt text.
8. **Store:** masters and delivery assets under `assets/` in KV namespace mot-content (Content Store) with descriptive names; never credentials or private source material.
9. **Handoff:** asset paths, preview, alt text, model, resolution, cost, log record, reviewer result on the Work Order. Code publishes only approved assets.
10. **Reconcile:** operations role matches the cost records to Google usage and billing.

## Attributes: cost record

Per request: timestamps (ET and ISO 8601); Work Order and content ID; requester and owner; purpose and type; project ID; model and operation; resolution and aspect; Standard or Batch; outputs or attempts; estimated and actual cost; currency and cost source; accepted, rejected or failed, and reviewer; final path and evidence.

Monthly: estimated and reconciled spend; successful, rejected, failed and revision counts; spend by model, resolution, type, Work Order and agent; cost per accepted asset and per post; budget, remaining, variance; unreconciled charges.

## Invariants: spend

- Planning target: $10 a month. Not an active cap until the Founder sets and records it and the gateway enforces it. No paid production requests before that.
- No agent raises the budget, adds a payment method, changes tier, buys credits or approves an overage.
- Warn at 80% of the cap. At 100%, reject new paid requests and queue them for the Founder.
- Block any request whose cost is unknown, duplicate, unexpectedly high or unloggable. Use idempotency keys.
- Batch pricing only for non-urgent work after checking data terms; Standard by default.
- Reconcile weekly at first, monthly once proven. Real expenses go to the Founder's books once per transaction, with evidence; estimates stay distinct.

## Methods: monitorCredit()

Prepaid balance is the funding pool; the monthly cap is authorized spend; both controls run independently. Read-only, least-privilege access; no agent can top up or change billing. Prefer documented exports and APIs over scraping a billing UI.

Determine whether exact balance is exposed for this account; a budget is not a balance. If available, refresh daily and after top-ups, with source, time and currency. If not, track accrued usage, estimate only when the opening balance and adjustments are known, label it, and have the Founder verify in the billing UI weekly and after top-ups. Older than 24 hours means STALE / UNKNOWN; notify. Keep a history for burn rate and forecasts.

| Trigger | Action |
| --- | --- |
| 50% of the last Founder-confirmed opening balance, or 14 days left | Warn Founder and operations role |
| 25%, or 7 days | Critical notice |
| 10%, or 3 days | Notify immediately; pause nonessential generation; queue for the Founder |
| Zero, payment failure, exhausted | Stop paid requests. No risky retries, no provider switch. Notify |

The Founder may tighten thresholds. Daily report: balance and source, or estimate, or UNKNOWN; freshness; spend since last report and month to date; remaining budget; 7 and 30-day burn; days to depletion with assumptions; anomalies; alert state and action needed. Record alerts and decisions in Work Orders.

## Methods: activate()

Active only when: Founder account and project verified; tier, payment and cap approved; credential server-side only; gateway auth, validation, rate limits, logging, idempotency and kill switch tested; model and 2K default checked against docs; test cover produced at 1200×630 with exact lockup; 1K and 2K costs reconciled against Google; warning and stop tests pass; failure, retry, timeout, duplicate and unknown-cost cases tested; credit monitor tested and its sample report confirmed by the Founder; independent QA signed off; evidence, gateway location, secret reference, owner and rollback recorded; Founder approves. If a critical control fails, disable paid generation and escalate.

Maintenance: operations role checks pricing and model lifecycle monthly; code tests API health, rotation, logging and kill switch quarterly; design refreshes templates. Changes to provider, model, data handling, budget or credential architecture go in the Decision Log first.

## State (2026-11-28)

Fal is the sole provider. Account, key, gateway, model table and budget are not yet recorded as set up, so generation stays DOCUMENTED / NOT ACTIVE until the Founder completes setup() and approves the model table. Until then, ship posts with code-drawn visuals and hold generated art.
