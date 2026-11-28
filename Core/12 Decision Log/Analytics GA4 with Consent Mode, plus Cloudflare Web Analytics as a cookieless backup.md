---
title: "Analytics: GA4 with Consent Mode, plus Cloudflare Web Analytics as a cookieless backup?"
type: "12 Decision Log"
Area: "Site"
Last edited: "2026-10-30T07:34"
Rationale: "Site Spec assumes Search Console and GA4 with a consent banner for EU and UK visitors, and Cloudflare Web Analytics as a backup. The 16 Account Registry currently marks Google Analytics 4 as Planned, not confirmed to exist; no active GA4 account is recorded. The public site is live and its footer links to Privacy, Terms, Disclaimer, Affiliate Disclosure and Cookies, but the deployed policy text and actual tag/consent behavior were not retrievable in this scan. Before enabling analytics or affiliate tracking, inspect the deployed scripts, cookies, consent behavior and vendor data flows. Current Virginia Code §59.1-578 (accessed 30 Oct 2026) prohibits selling or offering for sale precise geolocation data and requires a clear privacy notice describing data categories, purposes, consumer rights, third-party sharing and recipient categories. Determine whether the site collects precise geolocation at all; do not assume IP-derived coarse location is precise geolocation. Also confirm whether MOT meets the VCDPA applicability thresholds based on actual consumer counts and revenue, and assess other state and EU/UK cookie rules based on real traffic and data flows. Choose a cookieless-only setup or GA4 with appropriate consent/opt-out controls only after the live implementation is inventoried. Do not enable tracking or affiliate cookies as part of this decision. A Web Developer QA work order will verify the live pages, scripts and consent behavior; legal interpretation of scope remains for counsel if the data flow or thresholds make it material."
Proposed by: "Architect"
Status: "Open"
notion_id: "4070ab4c572381acb776c03a8b05563f"
---

# Analytics: GA4 with Consent Mode, plus Cloudflare Web Analytics as a cookieless backup?


