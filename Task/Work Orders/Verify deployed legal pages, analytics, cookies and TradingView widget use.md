---
title: "Verify deployed legal pages, analytics, cookies and TradingView widget use"
type: "Work Orders"
Assigned to: "MOT"
Audited: false
Cold archive: false
Created: "2026-10-30T07:37"
Evidence level: "V1 unverified"
Last edited: "2026-11-03T21:05"
Last touched by: "MOT"
Notes: "The public footer links to Privacy, Terms, Disclaimer, Affiliate Disclosure and Cookies, but the pages were not readable in the current web audit. GA4 is Planned in Account Registry; verify actual scripts before enabling any tracking. Current Virginia VCDPA §59.1-578 includes a precise-geolocation sale prohibition."
Reopened: false
Requested by: "MOT"
Status: "Queued"
Type: "QA"
notion_id: "4090ab4c57238199b1dfdeca63536bec"
---

# Verify deployed legal pages, analytics, cookies and TradingView widget use

## Routing reconciliation — 2026-11-03

Former assigned role: Web Developer. Current accountable triage: MOT. Functional route: Forge (implementation); Gauge (independent QA). Status, original scope, deliverables and evidence are preserved. MOT must assign a bounded authorized executor and independent reviewer before further work; this change does not certify or activate an agent or expand any grant.

## Objective

Verify what is actually deployed on [mindoverticks.com](http://mindoverticks.com) before enabling analytics, affiliate tracking or market-data widgets.

## Scope

1. Open and capture the full deployed text of Privacy Policy, Terms of Use, Disclaimer, Affiliate Disclosure and Cookie Policy. Verify that every footer link resolves, the pages are current, and the actual text matches the live data flows and business model. Identify whether an Editorial/AI Transparency policy is published and whether the existing AI-assistance line accurately describes the workflow.
2. Inspect deployed scripts, tags, cookies, network requests and configuration for GA4, Google Search Console, Cloudflare Web Analytics, affiliate tracking pixels/cookies, embedded widgets and other third parties. The Account Registry currently marks GA4 Planned, not confirmed; do not infer that no tracking exists from that status.
3. Record every data category, purpose, vendor/recipient, cookie/local-storage identifier, retention, region, consent/opt-out behavior and whether data is sold/shared or used for targeted advertising. Verify whether any precise geolocation data is collected, processed, sold or offered for sale. Consider current Virginia Code §59.1-578 and relevant state/EU/UK requirements based on actual scope; do not make a legal applicability conclusion from assumptions.
4. Inspect whether TradingView widgets or market-data embeds are actually deployed. Record exact widget type, source URL, embed code, attribution, commercial/affiliate context and any processing or caching. Do not scrape or extract underlying market data. Flag any deployment whose commercial permission is unclear under current TradingView Terms of Use §3/§4.
5. Check account inventory against actual services used; report unregistered vendors/accounts and mismatches. Do not create accounts, enable analytics, change DNS, accept terms, contact vendors, or edit public legal pages.

## Write rules

- No public site edits or tracking activation.
- If a page is inaccessible or code cannot be inspected, state the exact limitation and the required access; do not report it as compliant or absent.
- Stage proposed policy/code changes in the appropriate Decision Log row. Update only deterministic, non-protected Notion metadata when the evidence is conclusive and SOP permits it.

## Done when

The five legal pages, all deployed tracking/widget components and relevant data flows have an evidence-backed inventory, with each issue classified Pass/Revise/Hold and any counsel question separated from routine technical fixes.
