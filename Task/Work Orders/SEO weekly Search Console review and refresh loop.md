---
title: "SEO: weekly Search Console review and refresh loop"
type: "Work Orders"
Approval ref: "Founder 2026-11-08 6:56 PM ET: \"Update our scheduled tasks so that blog posts are getting indexed and SEO audited as soon as they get posted.\""
Assigned to: "Growth & Revenue Lead"
Audited: false
Cold archive: false
Created: "2026-11-07T02:39"
Evidence level: "V3 verified"
Last edited: "2026-11-21T00:10"
Last touched by: "Architect"
Notes: "Search Console property for URL Inspection: Domain property sc-domain:http://mindoverticks.com (Founder order 2026-11-20; the built-in browser's account mailto:mindoverticks.admin@gmail.com has no access to the URL-prefix property https://mindoverticks.com/; runbook step 3.1 updated 2026-11-20). Nov 8: URL Inspection confirms all six Greeks posts indexed; expectancy unknown to Google, indexing requested. Internal-link gaps and missing image sizes fixed Nov 8 (HQ Change Log); every live post now links 3+ posts. Nov 9 deploy SEO audit, gamestop-short-squeeze: open item, title tag 72 characters (over 60; no seo_title override). All other checks PASS. Nov 10 deploy SEO audit, fibonacci-retracements: open item, title tag 71 characters (over 60; no seo_title override). All other checks PASS. Nov 18 index run: market-limit-stop-orders (published Nov 11) and pdt-rule-intraday-margin (Nov 12) still not on Google (Discovered - currently not indexed, sitemap listed); indexing requested. Nov 19 index run blocked (no access to URL-prefix property); fixed Nov 20. Nov 20 catch-up run: footprint-chart-order-flow (Nov 14, URL is unknown to Google, no referring sitemap yet), gamma-exposure-dealer-hedging (Nov 15, Discovered - currently not indexed, sitemap listed; first request rejected by live test 'Server connection error', retry landed) and revenge-trading-chasing-losses (Nov 16, URL is unknown to Google, no referring sitemap yet) still not on Google 4-6 days after publishing; indexing requested. All three are in sitemap.xml. Nov 21 index run: volume-profile (Nov 17) still not on Google 4 days after publishing (URL is unknown to Google, no referring sitemap detected); indexing requested."
Reopened: false
Requested by: "Architect"
Risk tier: "Low"
Status: "In progress"
Type: "QA"
notion_id: "4110ab4c572381208aebf0748aa341b3"
---

# SEO: weekly Search Console review and refresh loop

## Weekly

- Page indexing: every sitemap URL indexed; investigate any 'Crawled, currently not indexed' on live posts.
- Performance (28 days): queries at positions 8 to 20 for live posts. Improve the title and meta for CTR, add the missing subtopic, add internal links.
- After each daily publish (automated 2026-11-08): the 8:00 AM deploy runs a live SEO audit (deploy runbook 4a) and copies open items here; the scheduled task "12:00am index recent blog posts" (daily 12:00 AM ET; formerly "MOT 8:37am index new post") runs URL Inspection and Request indexing (Runbook: Index recent blog posts (12:00 AM), Automations 6.7). Owner: Architect. Stop: disable that task or set this Work Order to anything but In progress.
- Internal links: every post links 3 or more related posts. All live posts met this on Nov 8.
- Images: every body image has width and height (all fixed Nov 8).
- Record the numbers in the Monday report (Revenue, Growth operations, Review cycle); the dashboard and 13 Dashboard Feeds were deleted 2026-11-08.

## Note

The Page indexing report still showed 0 indexed (last updated Oct 22), but URL Inspection confirmed the homepage and 10 posts are indexed. Trust URL Inspection over the lagging report.
