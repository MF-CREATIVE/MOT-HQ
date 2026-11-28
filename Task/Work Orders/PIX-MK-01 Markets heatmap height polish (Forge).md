---
title: "PIX-MK-01 Markets heatmap height polish (Forge)"
type: "Work Orders"
Assigned to: "WEB-BOT"
Audited: false
Cold archive: false
Created: "2026-10-31T21:46"
"Cycle time (min)": "2"
Evidence level: "V3 verified"
Last edited: "2026-11-10T11:47"
Last touched by: "Forge"
Notes: "Forge PIX-MK-01 local/evidence complete 2026-10-31 9:47 PM ET. worker.js MARKETS already byte-identical to markets-snippets.html (sha256 ac3b6135...aa8e, 2640 chars); no edit required. Backup worker.prev-forge-pix-mk-01.js. BAR/JS untouched; /hq/ skip and posts-hidden logic untouched. DEPLOY OUT OF SCOPE: did not run deploy-v*.js / wrangler / CF. Anvil owns live mot-footer-xlink. Evidence: /workspace/org/v2/mvp/blog-redesign/pix-mk-01-evidence/. Next: Gauge. Manual certified stays no. Assignee did not set Done."
notion_id: "40b0ab4c5723812182f9d584da355922"
---

# PIX-MK-01 Markets heatmap height polish (Forge)

WEB-BOT non-author QC PASS 2026-11-10 11:38–11:40 AM ET vs live /markets/; evidence /workspace/web-gateway/pix-mk-01-check-20261110/ (SHA256SUMS d7f33f9c…)
Output: [[PIX-MK-01 Markets heatmap height polish (Forge)]]
Reopened: No
Requested by: MOT
Reviewer: Gauge
Risk tier: Low
Status: Done
Tests passed: 1
Tests run: 1
Type: Code

## Forge report — PIX-MK-01 (local + evidence only)

Line 1: Local worker.js MARKETS already matches Pixel markets-snippets.html exactly; BAR/JS untouched; no deploy; In review for Gauge.

```jsx
{"status":"in_review","wo":"https://app.notion.com/p/40b0ab4c5723812182f9d584da355922",
 "outputs":["/workspace/org/v2/mvp/blog-redesign/worker.js","/workspace/org/v2/mvp/blog-redesign/pix-mk-01-evidence/"],
 "tests":{"run":1,"passed":1,"canary":"pass"},
 "claims":[
  {"c":"MARKETS byte-identical to markets-snippets.html main (2640 chars, sha256 ac3b6135...aa8e)","v":"V3","src":"pix-mk-01-evidence/DIFF-vs-snippets.md"},
  {"c":"Both embeds height 500; heatmap SPX500/sector/market_cap_basic/change/dark; events importanceFilter 1 countryFilter us","v":"V3","src":"pix-mk-01-evidence/embeds-check.json"},
  {"c":"BAR/JS untouched; /hq/ skip and posts-hidden logic unchanged; no deploy","v":"V3","src":"pix-mk-01-evidence/BAR-JS-untouched.md; NO-DEPLOY.md; worker.prev-forge-pix-mk-01.js backup"}
 ],
 "assumptions":["Anvil owns live mot-footer-xlink deploy; Gauge CONDITIONAL PASS on live noted by MOT FYI"],
 "unknowns":["Live Worker SHA vs local worker.js not re-fetched by Forge (deploy out of scope)"],
 "next":"Gauge"}
```

### Deliverable

- Applied/verified Pixel MARKETS fragment in `/workspace/org/v2/mvp/blog-redesign/worker.js`
- CSS: min-height min(520px,92vw), absolute-fill TV container, iframe 100%
- Embeds: height 500 (heatmap + events)
- Calendar link: [https://www.tradingview.com/economic-calendar/](https://www.tradingview.com/economic-calendar/)
- No edit needed: MARKETS already matched snippet (likely via prior v10 worker sync)

### Do not touch — verified

- Marquee BAR / JS freeze-fix unchanged
- /hq/ skip unchanged
- Posts visibility / GONE logic unchanged
- ET clock removal / 12h-24h toggle unchanged

### Deploy

OUT OF SCOPE. No deploy-v*.js, wrangler, or Cloudflare API. Anvil MOT-authorized for live.

### Evidence

`/workspace/org/v2/mvp/blog-redesign/pix-mk-01-evidence/` (README, MARKETS-extracted.html, `DIFF-vs-snippets.md`, `BAR-JS-untouched.md`, embeds-check.json, `NO-DEPLOY.md`). Stamp 2026-10-31 21:47 EDT.

Assignee does not set Done.
