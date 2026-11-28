---
title: "Development Stack"
---

# Development Stack

`class DevelopmentStack extends Core`: the only tools MindOverTicks builds and runs on. Founder decision, 2026-11-28. A tool not listed here is not used. Adding or swapping one needs a Founder-approved [[12 Decision Log]] row and an update here and in `AGENTS.md`.

| Layer | Tool | Scope |
| --- | --- | --- |
| Source of truth | **GitHub** (`MF-CREATIVE/MOT-HQ`) | This vault: every rule, record and row. Site code repos also live on GitHub |
| Hosting and runtime | **Cloudflare** | Workers, KV (mot-content, mot-dashboard), DNS, mindoverticks.com |
| Language models | **Claude** primary, **ChatGPT** alternative | Research, writing, review, orchestration. Either may fill any role in [[Agent]] |
| Image and video generation | **Fal** | 100% of generated images and video. Rules: [[Image Provider]] |
| Coding | **OpenCode** | 100% of code: site, Workers, scripts, renderers, vault tooling |
| Social publishing | **Buffer** | X and Pinterest scheduling |

## Rules

- **Fal for all generation.** Covers, illustrations, X and Pinterest art, any video. No Gemini, Nano Banana, Workers AI FLUX, ChatGPT images, Canva generation, Scenario, Midjourney or anything else.
- **Deterministic graphics are code, not generation.** Charts, data, numbers, labels, typography and the logo lockup are drawn in code (rule F1 in [[Content]]), and that code is written with OpenCode. Fal never draws data or the logo.
- **OpenCode for all coding.** Any agent that writes or edits code runs it through OpenCode (terminal, desktop or `opencode run` in automation) with Claude or ChatGPT as the model. No Cursor, Grok Build CLI, Codex or other coding agent. The repo's `AGENTS.md` is OpenCode's project rules file.
- **Retired:** Notion (replaced by this vault), Canva, Scenario, Cursor, Grok Build CLI, Google AI Studio / Gemini image models, Cloudflare Workers AI image generation (`mot-imagegen-staging`, FREE-GEN v1).

## Where older pages disagree

Pages written before 2026-11-28 name Notion, Canva, Gemini, Workers AI FLUX and other tools. This page and `AGENTS.md` win. Fix a stale page when you next touch it and log the fix in [[HQ Change Log]].
