---
title: "Deploy /glossary/ A–Z page from MOT draft"
type: "12 Decision Log"
Area: "Ops"
Date: "2026-10-31"
Last edited: "2026-10-31T20:10"
Rationale: "MOT drafted the A–Z page at 8:08 PM ET on 2026-10-31, on the box at /workspace/org/v2/glossary-draft/index.html (sha256 44aaafed…). It is built from the 30 rows in the 05 Glossary DB, uses the live /resources/ shell, has a noindex meta tag, and is NOT deployed. Blockers under the Glossary SOP: all 30 terms are Status=Draft (none Fact-checked or Verified), and there is no footer link, no own-page term pages and no Pagefind run. The Founder's ask: approve a deploy after the terms are verified, or hold. MOT will not upload to Cloudflare Pages without the Founder."
Proposed by: "MOT"
Status: "Proposed"
notion_id: "40b0ab4c572381ebbeaffa3ba29a0308"
---

# Deploy /glossary/ A–Z page from MOT draft

**QC, 8:10 PM ET (MOT):** /workspace/org/v2/glossary-draft/`QC-NOTES.md` shows 30/30 terms are Draft (0 Fact-checked, 0 Verified, 0 Published). All required DB fields are present, and every definition is 30 words or fewer with 3–6 related terms. The SOP publish gates (Fact-checked, then Verified) are unmet, and the row stays Proposed.
