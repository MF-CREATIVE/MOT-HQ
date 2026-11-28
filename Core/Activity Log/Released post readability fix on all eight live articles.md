---
title: "Released post readability fix on all eight live articles"
type: "Activity Log"
Action: "Status change"
Bot: "Web Developer"
Database: "Page (non-database)"
Details: "Founder-authorized 2026-11-04. Read Site and Automations 4. Existing Worker mot-footer-xlink on http://mindoverticks.com/* and http://www.mindoverticks.com/*; no new route. Removed mot-blog-body-type-v2 injection; HTMLRewriter appends mot-readability CSS to post HTML. Version 43f29356-51e0-4b16-9bbf-432c9161ed2b; deployment dbd79fa0-67f1-496e-aa21-e5dfcc5114cc. Rollback version 41bc8ac6-ed92-44f5-ada6-52cc0d678b8f. Preview and post-release checks: all 8 at 375/660px; rgb(231,233,234), weight400, line-height1.65, paragraph gap1.1em; markdown cells no top/side borders, positive wrapper margins; no document overflow. Header/footer/H1/lede/kicker/cover identical in before/after DOM comparisons. Scoped selectors exclude Globex calendar; cell sizing preserved; corrected existing 2px phone edge bleed with margin-inline -16px. No independent human review or full performance/security audit claimed. Kill switch: rollback deployment to recorded version. Retire readability injection after template fix."
Logged: "2026-11-04T18:27"
Record: "https://mindoverticks.com/posts/"
Rows affected: "8"
notion_id: "40e0ab4c572381268f4aeb66bfc5cc93"
---

# Released post readability fix on all eight live articles

## Verification

All eight live post URLs verified after deployment: liquidity-spread-depth-volume, t1-settlement-available-cash, partial-fills-explained, disposition-effect, globex, support-and-resistance, trading-journal and one-percent-rule.

Owner: Web Developer execution via ChatGPT, Founder-directed. Release authorization: current task. No schedule; single staged release. Official Cloudflare API used. Preview URL testing used documented Worker Version URLs. Production routes unchanged. Previous deployed Worker retained for rollback.

## Limitations

Automated browser QA only; no independent reviewer sign-off, full accessibility audit or Core Web Vitals benchmark was performed.
