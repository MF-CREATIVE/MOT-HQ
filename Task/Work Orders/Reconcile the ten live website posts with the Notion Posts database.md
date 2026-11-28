---
title: "Reconcile the ten live website posts with the Notion Posts database"
type: "Work Orders"
Assigned to: "MOT"
Audited: false
Cold archive: false
Created: "2026-10-30T07:37"
Evidence level: "V1 unverified"
Last edited: "2026-11-03T21:05"
Last touched by: "MOT"
Notes: "Public homepage lists ten live posts, but matching Notion records include Idea/Drafting statuses and blank Live URL fields. Do not assume the draft is the live version. Reconcile exact content and URLs before changing status or metadata."
Related post:
  - "[[How to Keep a Trading Journal You'll Actually Use]]"
  - "[[Knowing When to Trade Patience, Timing, and the Discipline to Sit Out]]"
Reopened: false
Requested by: "MOT"
Status: "Queued"
Type: "Web fetch"
notion_id: "4090ab4c572381eaa48de4031d13a2cc"
---

# Reconcile the ten live website posts with the Notion Posts database

## Routing reconciliation — 2026-11-03

Former assigned role: Web Developer. Current accountable triage: MOT. Functional route: Forge (implementation); Gauge (independent QA). Status, original scope, deliverables and evidence are preserved. MOT must assign a bounded authorized executor and independent reviewer before further work; this change does not certify or activate an agent or expand any grant.

## Objective

Establish a lossless mapping between the current public website and the canonical Notion Posts database.

## Scope

1. Crawl the live homepage and all ten post URLs currently linked from it. Capture exact title, canonical URL, published/modified date, full article body, source links, chart/image sources, AI disclosure, educational disclaimer, affiliate links and any sponsorship/compensation language.
2. Compare each live page with the corresponding Notion Posts record, including body text, slug, status, Live URL, publish date, Affiliate links property, sources and related Work Orders.
3. Specifically reconcile: the live Market Orders article versus its Notion record currently marked Idea; the live trading-journal article versus its Notion record currently marked Idea; and the live Patience Pays article versus the Notion record Knowing When to Trade currently marked Drafting with no Live URL.
4. Identify any live content not represented in Notion, any draft content that appears live, any stale or false affiliate disclosures, internal placeholders, unsupported claims, missing source passages, or mismatched AI/financial disclaimers.

## Write rules

- Do not publish, unpublish, edit public site files, add affiliate links, accept terms, or change any article body during this audit.
- Do not mark a Notion record Published solely because a similarly titled page exists. First compare the complete live body and canonical source.
- Where exact content matches and all disclosures/evidence are complete, update only deterministic metadata (Status, Live URL, publish date, Affiliate links) if the existing SOP authorizes it. Log each change in Bot Activity Log.
- Where content differs, no canonical source exists, or a disclosure/source issue is found, leave the record unchanged and produce a precise reconciliation table with live URL, Notion record, mismatch, severity and recommended correction.
- Preserve all existing relations and source links. Do not invent article IDs or sources.

## Done when

All ten public pages have a canonical mapping or an explicit unmatched status; every discrepancy is logged; all metadata updates are verified; no unapproved public change has been made.
