# AGENTS.md: how every bot works in this vault

This repository is **MOT-HQ**, the MindOverTicks operating system. It replaced the Notion workspace on 2026-11-28 (full cutover, Founder decision). **This repo is the single source of truth.** Notion is retired: do not read from it or write to it.

This file overrides any page in the vault that conflicts with it. Pages still mention Notion, `collection://` IDs, data source IDs, query allowances and Notion tools; those are historical. Translate them with the tables below.

## Start here

1. Read [[MOT-HQ]] (the class map), then [[Development Stack]].
2. A scheduled job goes straight to its runbook in `Task/`. Anything else: read the class page and its ancestors up to [[Core]], nothing else.
3. Use [[Database]] only for an exact field name or value.

## Runtimes

No page names a bot platform. An agent (MOT, a lead, a Crew role) is a role, not a product: any AI tool that meets the [[Agent]] interface can fill it, Claude and ChatGPT included. Pick the runtime per job; the rules here and in the class pages apply the same way to all of them.

"Vault" means two things: **this vault** (the repo of notes) and the **credential vault** (the Founder's password manager or a secret store such as Cloudflare secrets), which is the only home of passwords and keys.

## The stack (Founder, 2026-11-28)

| Job | Tool | Rule |
| --- | --- | --- |
| Source of truth, version history | **GitHub**, this repo | Every change is a commit |
| Hosting, Workers, KV, DNS | **Cloudflare** | Unchanged |
| Reasoning, writing, review | **Claude** (primary), **ChatGPT** (alternative) | Either may run any agent role |
| **All** image and video generation | **Fal** | No other generator, ever. See [[Image Provider]] |
| **All** coding | **OpenCode** | No other coding agent. See [[Development Stack]] |
| Social scheduling | **Buffer** | Unchanged |

Retired: Notion, Canva, Scenario, Cursor, Gemini/Nano Banana, Cloudflare Workers AI FLUX image generation, and any other image generator or coding agent.

## Notion → vault translation

| Notion did | Vault does |
| --- | --- |
| Page | A Markdown note. The folder tree mirrors the old page tree; a page with children is a folder note (`Core/Core.md`) |
| Database | A folder with one note per row plus an index note of the same name |
| Row property | YAML frontmatter key, exact same name and value (case-sensitive) |
| Row body | The note body below the H1 |
| `type` | Every row has `type: "<database name>"`. Filter on it |
| Relation | Wikilink or list of wikilinks in frontmatter: `Series: ["[[Execution Craft]]"]` |
| Page mention or Notion URL | `[[Note name]]` |
| Query by `collection://` ID | Read the database's folder (table below) and filter frontmatter |
| Query allowance, rate limits, cursors | Gone. Read files directly |
| Create a row | Create a new note in the folder with the database's frontmatter fields |
| Update a row | Edit its frontmatter or body. Read the file right before writing |
| `notion_id` | Historical ID from Notion. Never write it on new notes; never change it on old ones |

## Databases

| Database | Folder | Rows at cutover |
| --- | --- | --- |
| [[Posts]] | `Artifacts/Content/Blog Post/Posts/` | 312 |
| [[Series]] | `Artifacts/Content/Blog Post/Series/` | 93 |
| [[X Posts]] | `Artifacts/Content/X Post/X Posts/` | 211 |
| [[05 Glossary]] | `Artifacts/Content/Glossary Term/05 Glossary/` | 1194 |
| [[06 Resources & Affiliates]] | `Artifacts/Content/Monetization/06 Resources & Affiliates/` | 1 |
| [[MOT — Affiliate Partnership Tracker]] | `Artifacts/Content/Monetization/MOT — Affiliate Partnership Tracker/` | 100 |
| [[Image Reference Library]] | `Artifacts/Content/Visual/Image Reference Library/` | 14 |
| [[Library Sources]] | `Artifacts/Knowledge/Library Sources/` | 625 |
| [[Market Behavior & Statistics]] | `Artifacts/Knowledge/Market Behavior & Statistics/` | 520 |
| [[Work Orders]] | `Task/Work Orders/` | 55 |
| [[12 Decision Log]] | `Core/12 Decision Log/` | 75 |
| [[Activity Log]] | `Core/Activity Log/` | 288 |
| [[Agent Roster]] | `Agent/Agent Roster/` | 18 |
| [[Usage Events]] (dormant) | `Dormant/Usage Accounting/Usage Events/` | 1 |

Rows can sit in subfolders (a row with attachments or child pages is a folder note). Always search a database folder recursively.

### Finding rows

```bash
# every Work Order still queued
grep -rl '^Status: "Queued"' "Task/Work Orders/"
# one post by slug
grep -rl '^Slug: "liquidity-spread-depth-volume"' "Artifacts/Content/Blog Post/Posts/"
```

Exact dates are ISO: `2026-11-04` or `2026-11-04T17:50` (Eastern). Yes/No fields are `true`/`false`.

## Writing rules

1. **Filenames:** the note title, with `\ / : * ? " < > | # ^ [ ]` removed. The full title goes in the `title:` key and the H1. Titles are unique across the vault so wikilinks resolve.
2. **New row template:**

   ```markdown
   ---
   title: "Exact title"
   type: "Work Orders"
   Status: "Queued"
   ...other fields from the database index note...
   ---

   # Exact title

   Body.
   ```

3. **Append-only stays append-only.** Activity Log: one new note per entry, title = the entry, with `Bot`, `Action`, `Database`, `Details`, `Record`, `Rows affected`, `Logged` (ISO time). Never edit or delete old entries. Decision Log: agents create `Proposed` or `Open` only; the Founder or MOT decides.
4. **HQ Change Log** ([[HQ Change Log]]) records every change to a class page, newest first, in its existing format.
5. **Protected pages** (classes, [[Database]], this file) change only through a Decision Log row or a Founder instruction.
6. **Never commit secrets.** No keys, tokens, passwords or credentials in any file, commit message or branch. Fal, Buffer and Cloudflare keys live in Cloudflare secrets or the Founder's password manager.

## Git workflow

- Pull before work; commit small; one logical change per commit.
- Commit message: `<area>: <what changed>`, for example `posts: publish liquidity-spread-depth-volume`.
- Scheduled jobs commit straight to `main`. Changes to class pages or this file go through a pull request the Founder or MOT merges.
- If a push is rejected, pull, re-read the files you touched, reapply, push. Never force-push `main`.

## Obsidian

Open the repo folder as a vault. Recommended community plugins: Dataview (database index notes use it), Obsidian Git (sync), Folder Notes. Settings in `.obsidian/` are committed except workspace state.
