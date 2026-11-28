---
title: "Image Provider: FLUX.2 [klein] 9B on the Workers AI free allocation is the default generator; OpenAI GPT Image wired but inactive"
type: "12 Decision Log"
Area: "Content"
Date: "2026-11-21"
Decided by: "Founder"
Last edited: "2026-11-21T13:54"
Rationale: "Founder, 2026-11-21: asked for scheduled article production to generate covers with ChatGPT, then on learning the API is billed separately from ChatGPT Plus: \"No I need a free solution that I can rely on.\" Default generator is now FLUX.2 [klein] 9B (@cf/black-forest-labs/flux-2-klein-9b) on Workers AI, inside the free 10,000 neurons per UTC day (about 1,500 neurons per 1344x1296 image; the account is on Workers Free, so it cannot bill). klein 4B (about 230 neurons) for concept drafts; FLUX.2 [dev] (about 4,200+ neurons) only by explicit request. OpenAI gpt-image-2.6-sunburst is wired into mot-imagegen-staging with OPENAI_API_KEY as a Worker secret, but has no API credits and is used only on an explicit provider=openai job; no automatic switch. Browser automation of http://chatgpt.com stays prohibited (OpenAI terms). Charts, data, text and the logo stay deterministic (F1, F2)."
Proposed by: "Architect"
Status: "Decided"
notion_id: "41f0ab4c572381958e05cfea732b714b"
---

# Image Provider: FLUX.2 [klein] 9B on the Workers AI free allocation is the default generator; OpenAI GPT Image wired but inactive


