---
title: "Usage Events"
type: "database"
notion_id: "e3d8fab93f724637a8998c08ba773883"
fields:
  - "Event"
  - "Actual Usage"
  - "Bot"
  - "Cached Tokens"
  - "Calls"
  - "Completed"
  - "Daily Review Date"
  - "Estimated Usage"
  - "Input Tokens"
  - "Limit"
  - "Measurement Period ID"
  - "Measurement Quality"
  - "Model / Tier"
  - "Notes"
  - "Output Tokens"
  - "Provider"
  - "Quota Pool"
  - "Remaining"
  - "Source Evidence URL"
  - "Started"
  - "Task ID"
  - "Task Outcome"
  - "Task Type"
  - "Usage After"
  - "Usage Before"
  - "Usage Unit"
  - "Work Order"
rows: 1
---

# Usage Events

Database: one note per row in this folder. Fields live in each note's frontmatter (`type: Usage Events`).
Title field: `Event`. Rows in export: 2; notes written: 1.

## Fields

`Event`, `Actual Usage`, `Bot`, `Cached Tokens`, `Calls`, `Completed`, `Daily Review Date`, `Estimated Usage`, `Input Tokens`, `Limit`, `Measurement Period ID`, `Measurement Quality`, `Model / Tier`, `Notes`, `Output Tokens`, `Provider`, `Quota Pool`, `Remaining`, `Source Evidence URL`, `Started`, `Task ID`, `Task Outcome`, `Task Type`, `Usage After`, `Usage Before`, `Usage Unit`, `Work Order`

## Live view (Dataview)

```dataview
TABLE WITHOUT ID file.link AS "Event", Bot
FROM "MOT-HQ/Dormant/Usage Accounting/Usage Events"
WHERE type = "Usage Events"
```

## All rows

- [[CERT-RUN Ledger L1-L3 usage (Unavailable)]]
