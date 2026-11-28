---
title: "FORMAT-STD v1: reading flow and anchors"
notion_id: "41d0ab4c57238171a477e4be564fec84"
---

# FORMAT-STD v1: reading flow and anchors

Founder request 2026-11-19: format so the page is intuitive, entertaining and impactful, never cluttered, with a healthy reading flow and key informational anchors. Applies to every post. Works with the golden paragraph rhythm, TABLE-STD, EPIGRAPH-STD and Blog Post "Attributes: writing style" (no take lines, pull quotes or display-size sentences). Counts are checked by `editorial/tools/format_check.py` in KV mot-hq.

## The idea

Formatting is navigation. Two readers use every page:

- **The skimmer** reads only the anchors (headings, figure titles, list lead-ins) and should come away with the article's skeleton and its main claims.
- **The reader** goes straight through and should never be interrupted by formatting that has no job.

Every formatting choice answers one question: does it help one of these readers without hurting the other? If not, it is clutter. Anchors work by scarcity: the fewer there are, the harder each one lands.

## 1. Anchor ladder

From strongest to quietest, each rarer than the one above it:

| Anchor | Job | Budget |
| --- | --- | --- |
| H2 | The section's subject, 1 to 3 words | 6 to 9 per full guide |
| H3 | One idea inside a section | 0 to 4 per H2, only where a section holds two or more ideas |
| Figure or table | Shows what prose cannot | Where it answers a reader question (Visual) |
| List | Parallel items read or compared one by one | 3 to 7 items |
| Bold list label | Names the item a list entry is about | Only at the start of a list item (BOLD-PLAIN v1); never in a paragraph |
| Link | A source or a next step | Quiet, on a natural phrase |

## 2. Shape of a section

1. **Open with the hook line.** The section's first sentence is short (under about 20 words), concrete and makes the next sentence necessary. It is the section's promise.
2. **Golden rhythm inside each run.** Paragraphs grow toward a long final paragraph (Brand, Voice). The run between two anchors is the unit.
3. **Long runs mean two ideas.** When a prose run passes about 250 words (its final paragraph would then pass about 150), the run holds more than one idea. Give the second idea its own H3 (preferred), or carry it in a list or figure. Never fix it by breaking the rhythm. This is the fractal step: section, subsection, paragraph.
4. **Land something every ~350 words.** In continuous prose the eye should meet an H3, figure, list or table about every two phone screens. Never put two figures, tables or lists back to back without at least one sentence between them.
5. **End on the payoff.** The last sentence of a section states what the reader now knows or can do. No summary paragraphs.

## 3. Bold

BOLD-PLAIN v1 (Founder 2026-11-26, on the reference post: "change any bold body text to standard ... Bold body text used in lists can stay", then "Apply this as the standard across all existing posts"). Replaces the earlier defined-term rule.

- No bold in paragraph text. A defined term is introduced in plain type, in the sentence that defines it.
- A list item may open with a bold label when the items are named things (order types, stages, questions). This is the only bold in body text.
- Bold inside tables, figures and chart components belongs to the component (Visual) and is not covered here.
- Never bold for emphasis, never a whole sentence, never bold and link on the same words.

## 4. Emphasis, color and numbers

- Italics: titles of works, and at most one contrast word per section when the meaning turns on it.
- Color in text only through house classes: links (post.css), gain and red spans for results, never inline colors.
- A key number appears in the sentence that makes the point, not in a separate display.

## 5. Lists

- Use a list for 3 to 7 parallel items a reader will compare or follow in order. Numbered only when order matters.
- Not for an argument: reasoning that runs "because" and "so" stays in prose.
- Items are parallel in grammar and length. No nested lists. A sentence introduces the list.

## 6. Links

- On a natural phrase, never "here", never a bare URL.
- Prefer one link per sentence. The same source is linked once per section; later mentions in that section stay plain.
- Internal links to live pages only; unpublished lessons are Coming soon text.

## 7. Headings

- H2: 1 to 3 words, a plain noun phrase the skimmer can trust.
- H3: 1 to 4 words, names the idea that follows. No questions, no puns, no colons.
- Headings never repeat the words of the heading above them.

## 8. Entertaining without noise

Delight comes from rhythm and surprise in the writing, not from decoration: a short line after a long paragraph, a concrete scene before an abstraction, a number that overturns an expectation. Formatting serves that by giving the strong lines room (whitespace, the hook line, the payoff sentence), never by styling them.

## Check before staging

- Skim test: read only the anchors. Do they tell the article's story in order?
- Flow test: read one section aloud. Does any formatting interrupt the sentence it sits in?
- Counts: run `format_check.py`; it must report 0 flags, or each flag is justified in the Review H2. Limits: no bold in paragraph text (BOLD-PLAIN v1; `format_check.py` still allows 2 per paragraph until it is updated, so check this by eye); no final paragraph over about 150 words; no prose run over about 250 words without an anchor; no duplicate source link in a section.
