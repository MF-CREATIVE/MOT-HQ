---
title: "16 Account Registry"
type: "database"
notion_id: "253941173a10477c804b20ad7fc4e1de"
fields:
  - "Service"
  - "Account ID"
  - "Account holder"
  - "Billing interval"
  - "Cancel by"
  - "Category"
  - "Cost"
  - "Criticality"
  - "Export status"
  - "Handoff note"
  - "Last edited"
  - "Last security review"
  - "Last touched by"
  - "MFA"
  - "Open issues"
  - "Owner"
  - "Owner access last verified"
  - "Owner recovery"
  - "Provisioning checks"
  - "Renewal date"
  - "Responsible bot"
  - "Spend authorization"
  - "Status"
  - "Trial ends"
  - "Vault access"
  - "Vault entry name"
rows: 0
---

# 16 Account Registry

Database: one note per row in this folder. Fields live in each note's frontmatter (`type: 16 Account Registry`).
Title field: `Service`. Rows in export: 0; notes written: 0.

## Fields

`Service`, `Account ID`, `Account holder`, `Billing interval`, `Cancel by`, `Category`, `Cost`, `Criticality`, `Export status`, `Handoff note`, `Last edited`, `Last security review`, `Last touched by`, `MFA`, `Open issues`, `Owner`, `Owner access last verified`, `Owner recovery`, `Provisioning checks`, `Renewal date`, `Responsible bot`, `Spend authorization`, `Status`, `Trial ends`, `Vault access`, `Vault entry name`

## Live view (Dataview)

```dataview
TABLE WITHOUT ID file.link AS "Service"
FROM "MOT-HQ/Company/Account/16 Account Registry"
WHERE type = "16 Account Registry"
```

## All rows

