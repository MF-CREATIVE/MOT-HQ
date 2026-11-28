---
title: "Database Index corrections from V2 migration run (2026-10-31)"
type: "12 Decision Log"
Area: "Ops"
Last edited: "2026-11-04T17:50"
Rationale: "The Index is protected, so the changes are proposed here for Architect apply after approval. (1) Agent Roster: add an 'Agent id' text field, or document that GrokBot agent ids live in V2-MIG-05 Notes. Six Crew ids now exist and the Roster has nowhere to put them. (2) Registry count line: state 25 live data sources, 24 registered plus Knowledge Index. (3) Field exceptions: confirm Work Orders has no Owner field. The Bot Solutions Guide claim rule refers to Owner on Work Orders (see Proposed [[Bot Solutions Guide three small fixes (claim rule field name, uncertified Crew row, X handle header)]]); align it on Assigned to. (4) Add a pointer: site hosting is Cloudflare Pages direct upload (project mindoverticks), not Git-connected. No schema changes made by MOT."
Proposed by: "MOT"
Status: "Proposed"
notion_id: "40a0ab4c572381f5a090d8aa53d31baf"
---

# Database Index corrections from V2 migration run (2026-10-31)

Progress 2026-11-04 (Architect): items 2 and 3 are done in Database (registry recounted to 22; Field exceptions confirm Work Orders has no Owner) and Exceptions (claim rule on Assigned to). Still open for the Founder: item 1, whether the Roster gets an Agent id field; item 4, recording that site hosting is Cloudflare Pages direct upload.
