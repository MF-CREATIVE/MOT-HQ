---
title: "Notion plan: SQL and row query allowance"
type: "12 Decision Log"
Area: "Ops"
Last edited: "2026-10-28T14:28"
Rationale: "On the current plan, SQL and row-style queries hit an allowance that resets within about 60 minutes; view queries and page reads still work, and multi-database queries and search filters need Business. Bots that pull queues by filter will meet this once they run. Options: stay on the current plan and have bots rely on view queries and delta pulls; or take the Business trial. No action taken. Founder decides."
Proposed by: "Architect"
Status: "Open"
notion_id: "4070ab4c57238166b435c75e74be7675"
---

# Notion plan: SQL and row query allowance


