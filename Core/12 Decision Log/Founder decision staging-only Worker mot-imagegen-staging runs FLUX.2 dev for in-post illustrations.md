---
title: "Founder decision: staging-only Worker mot-imagegen-staging runs FLUX.2 [dev] for in-post illustrations"
type: "12 Decision Log"
Area: "Site"
Date: "2026-11-19"
Decided by: "Founder"
Last edited: "2026-11-19T20:29"
Rationale: "The Cloudflare MCP connector refuses image-generating models, so the documented REST route on Image Provider cannot be used from a session. Asked how to update the Psychology illustration, the Founder chose the option 'Set up a FLUX.2 Worker' (2026-11-19, about 8:25 PM ET). Worker mot-imagegen-staging: bindings AI, KV mot-dashboard (ledger and job) and KV mot-content-staging (output); no binding to production. Same provider and model as the FLUX.2 exception (@cf/black-forest-labs/flux-2-dev, 28 steps), same cost formula as the dashboard Worker. Before each run it reads the shared ledger imagegen/YYYY-MM.json, blocks a duplicate request id or a total over the 10 USD cap, and records the request; it settles the entry afterward. Output can only be written under assets/img/posts/ in mot-content-staging. A job is queued in KV by an account-authorized writer; GET /run on http://workers.dev runs only that queued job and takes no input. The route is enabled only while generating and is disabled otherwise (the account is at its 5 cron-trigger limit, so no cron). No secrets. First use: Psychology illustration draft a1, 1024x576, est 0.0459 USD, ledger total 0.1298 USD."
Proposed by: "MOT"
Status: "Decided"
notion_id: "41e0ab4c572381e986dcf01e39db0d86"
---

# Founder decision: staging-only Worker mot-imagegen-staging runs FLUX.2 [dev] for in-post illustrations


