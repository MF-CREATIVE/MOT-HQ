---
title: "MOT-HQ"
notion_id: "4070ab4c572381f1b39dd3765c13a820"
---

# MOT-HQ

The MindOverTicks operating system. The single source of truth for how the company runs: this GitHub repository (Notion retired 2026-11-28). If memory conflicts with this vault, this vault wins. Every bot reads `AGENTS.md` first, then [[Development Stack]].

## How it works

The page tree is a class tree. A child page extends its parent and adds only what differs, so each rule lives once. A database row is an instance.

1. Start at [[Task]]. A scheduled job goes straight to its runbook there; anything else is dispatched to a class.
2. Read that class and its ancestors, up to [[Core]]. Nothing else.
3. Use [[Database]] only for an exact ID, field or value.

Any runtime can do the work, provided it meets the [[Agent]] interface.

## Class map

```markdown
Core                      base class of everything
├─ Task                   lifecycle and dispatch
│  ├─ Exceptions          what to do when something goes wrong
│  ├─ Runbooks            one page per scheduled job: steps only, standards by link
│  └─ Lint                post and X checks run by the jobs
├─ Database               every data source, field and value
├─ Company                mission, audience, non-negotiables
│  ├─ Brand
│  ├─ Legal               + Source Register, Outside Counsel Brief
│  ├─ Revenue
│  └─ Account
├─ Agent                  interface, roles, Orchestrator, Worker
│  └─ Memory Card
├─ Artifacts              formats, metadata, evidence states
│  ├─ Review              independent QA and release
│  ├─ Content             the quality bar, ship gate, every rule ID A to H
│  │  ├─ Blog Post        topic, depth, pipeline, finalQA
│  │  ├─ X Post           cadence, styles, checks
│  │  ├─ Glossary Term
│  │  ├─ Visual           covers and images; + Image Provider, Cover Design Examples
│  │  └─ Monetization     mixin
│  ├─ Knowledge
│  │  └─ Market Statistic + Source Directory
│  └─ Software            protection, release, security audit
│     └─ Site
└─ Automations            base rules, then one section per platform
```

## Instances

| Class | Database |
| --- | --- |
| Task | Work Orders |
| Core | 12 Decision Log, Activity Log |
| Agent | Agent Roster |
| Blog Post | Posts, Series |
| X Post | X Posts |
| Glossary Term | 05 Glossary |
| Monetization | 06 Resources & Affiliates, MOT — Affiliate Partnership Tracker |
| Knowledge | Library Sources, Market Behavior & Statistics |
| Account | 16 Account Registry |

Every change: [[HQ Change Log]].

## Classes

[[Core]]

[[Task]]

[[Database]]

[[Company]]

[[Agent]]

[[Artifacts]]

[[Automations]]
