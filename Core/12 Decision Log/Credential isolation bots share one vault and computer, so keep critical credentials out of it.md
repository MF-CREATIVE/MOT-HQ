---
title: "Credential isolation: bots share one vault and computer, so keep critical credentials out of it"
type: "12 Decision Log"
Area: "Ops"
Date: "2026-10-31"
Decided by: "Founder"
Last edited: "2026-10-31T18:15"
Rationale: "Vendor documentation reported on 2026-10-28 says every Bot on one account shares one computer, its browser sessions, files and vault, with no per-bot permission scopes, and that stored vault values are write-only. The Account Standard and Agent Roster assume per-bot least privilege and a Founder who can recover without bots; neither holds for the vault. Proposed: (1) keep passwords for critical accounts (Cloudflare, domain, GitHub, Gmail, X, payments) in the Founder's own password manager, not only in the bot platform; (2) give bots scoped tokens instead of logins, for example a Cloudflare API token limited to DNS edit on this zone and a fine-grained GitHub token, added through the secure secret card; (3) if a job needs isolation, use a separate the bot runtime account. Sources are secondary and unverified; confirm with the bot runtime support. Risk: more setup now, far smaller blast radius if any bot handles hostile input."
Proposed by: "Architect"
Status: "Superseded"
notion_id: "4070ab4c57238133baa6e35bdb2f21cd"
---

# Credential isolation: bots share one vault and computer, so keep critical credentials out of it

> **Superseded 2026-11-28 (Founder).** The bot platform, its shared vault and its agent inbox are retired. Any agent account access is re-granted per runtime through a new Decision Log row; see [[Retire the former bot platform; agent guidance is runtime-generic]].

## Founder decision 2026-10-31

Decided by Founder (Stephen Forsburg). Hybrid model:

1. Existing full logins already in the credential vault (Google, Gmail mindoverticks.admin, GitHub, Notion, Netlify, Cloudflare, X @MOT_HQ) stay in the vault and MOT may use them, per [[Founder authorization MOT may log into and use existing MOT accounts|Founder authorization: MOT may log into and use existing MOT accounts]].
2. The Founder keeps an independent copy of every critical credential (Cloudflare, registrar, GitHub, Gmail, X, payments) in his own password manager so recovery never depends on a bot.
3. New or recurring bot automation uses scoped tokens instead of full logins wherever the service supports it: for example a Cloudflare API token limited to the [mindoverticks.com](http://mindoverticks.com) zone (DNS edit, Pages) and fine-grained GitHub tokens limited to named repos. Tokens are added through the vault or secure secret card only, never Notion, chat, GitHub or files.
4. Any job needing isolation from other bots runs under a separate bot platform account, raised as a new Decision Log item.
5. Spending, new sign-ups, plan changes and other Founder-only actions are unchanged by this decision.

Open follow-ups: Founder to confirm item 2 is done; MOT to create scoped tokens only after confirming the creation step needs no Founder UI action, otherwise the Founder creates them in the dashboard.
