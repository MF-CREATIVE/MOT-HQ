---
title: "Glossary Term"
notion_id: "4070ab4c5723814ca431ca204f87cae6"
---

# Glossary Term

`class GlossaryTerm extends Content` — every term. Instances: 05 Glossary. A reference-library workflow, not a publishing channel.

## Attributes: entry

- **Term**, plus abbreviation if common (VWAP)
- **Short definition:** 30 words or fewer, plain English, no undefined jargon
- **Explanation** (page body): 80 to 200 words on how it works and why traders care
- **Example:** one concrete example, labeled hypothetical if it has numbers
- **Related terms:** 3 to 6
- **Category, Level, Source link** (one authoritative source per entry)

## Invariants

- A term gets its own page (/glossary/slug/) only with a full explanation, an example and related terms (Page type = Own page). Minor terms stay Hub only. This keeps us clear of thin pages.
- Never generate terms in bulk without the same source, originality and verification checks (E5).
- No minimum count for launch and no weekly quota. Produce terms when they improve comprehension, search, internal linking or a topic cluster. A new article may identify missing terms.
- Entries never count toward blog targets, X events or ad-network requirements. Report coverage and quality separately.
- No glossary-card posts on X; a term may appear when it strengthens a post.

## Methods

**produce().** Research drafts in batches of 25. Fact-check verifies (Status: Fact-checked). Editing approves (Status: Verified). Code publishes in batches of 25 to 50 (Status: Published).

**display().** Site search (Pagefind) is the main way in; every term is indexed. The Market Terminology A to Z page at /glossary/ is linked in the footer only, with letter jump links and category and level filters; each entry shows its short definition. Structured data: DefinedTermSet on the hub, DefinedTerm on term pages. The first mention of a term in any post links to its entry.

## Overrides

The Founder ordered the A to Z page built on 2026-11-07; /glossary/ is live (Worker v190). The live site is rendered from the GLOSS array in the Worker (hub, term pages, DefinedTermSet and DefinedTerm schema, sitemap entries); a term goes live only when its Status is Published and it is added to GLOSS. Posts may now link entries on first mention (not yet wired).

## Instances

[[05 Glossary]]
