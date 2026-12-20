# MOT-HQ

This repository is the MindOverTicks knowledge base: information, knowledge and references, kept as Obsidian Markdown notes. It replaced the Notion workspace on 2026-11-28.

On 2026-12-20 the Founder restarted the brand and removed the old rules, runbooks, standards and agent role pages. What remains is reference material. Nothing here is a rulebook; the earlier pages are in git history if they are ever wanted.

Start with [[Company]] for the current direction, [[Mot and Tick]] for the characters and [[Brand]] for the look.

## What is here

| Folder | Holds |
| --- | --- |
| `Company/` | What MindOverTicks is, brand reference, legal reference, revenue and affiliates, accounts |
| `Core/` | The tool stack, plus history: Decision Log, Activity Log, HQ Change Log |
| `Artifacts/Content/Visual/` | Mot and Tick reference art, image reference library, old cover examples |
| `Artifacts/Content/Glossary Term/05 Glossary/` | About 1,190 trading terms with sources |
| `Artifacts/Knowledge/Library Sources/` | About 625 books, papers and sites |
| `Artifacts/Knowledge/Market Behavior & Statistics/` | About 520 sourced market statistics |
| `Artifacts/Content/Monetization/` | Affiliate programs and the partnership tracker |
| `Artifacts/Content/X Post/X Posts/` | Archive of past X posts |
| `Artifacts/Software/Site/` | Notes on how the old site was built and stored |
| `Task/Work Orders/` | History of past jobs |

History folders (Decision Log, Activity Log, HQ Change Log, Work Orders, X Posts) record what was done and decided before the restart. They describe the past and do not bind new work.

## How notes are stored

- One Markdown note per item. A database is a folder with one note per row and an index note of the same name.
- Row fields are YAML frontmatter. `notion_id` is a leftover ID from Notion.
- Links between notes are wikilinks: `[[Note name]]`.

## Tools

See [[Development Stack]].

Passwords, keys and tokens are not kept in this repository. They live in the Founder's password manager and in Cloudflare secrets.
