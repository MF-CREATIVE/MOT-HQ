---
title: "Runbook: Rebuild article production (1:07, 2:07, 3:07 AM)"
notion_id: "41d0ab4c572381a38454dfcd4ccf0171"
---

# Runbook: Rebuild article production (1:07, 2:07, 3:07 AM)

> **Cutover 2026-11-28.** Notion is retired. Every Notion read or write in this runbook now means the matching note or folder in this repo (`AGENTS.md`, Notion → vault translation), committed to GitHub. Images and video: Fal only. Code: OpenCode only.

Scheduled jobs "MOT rebuild: produce slot 1 / slot 2 / slot 3". Each run produces ONE article: the queue item for today's 8:00 AM (slot 1), 1:00 PM (slot 2) or 6:00 PM (slot 3) ET publication. Authority: Founder editorial-rebuild directive, GO AHEAD 2026-11-18 10:57 PM ET (recorded in HQ Change Log and the Work Order "Editorial rebuild 2026-11"). It supersedes the one-post-daily develop/deploy runbooks for blog articles; those jobs stay disabled. Production never touches the live site: it writes only to the staging store.

## 0. Read first, live, every run

The Work Order "Editorial rebuild 2026-11" (queue, architecture, status flags). Content. Blog Post. MOT Universal Article Writing Standard (50 principles) and RSA/IRS v1.0. MOT Editorial Standard. Visual. MOT-BRAIN Accuracy Standard. Content Store. Monetization. Founder preferences recorded on those pages win over anything here.

## 1. Stop checks

1. A Founder hold on the rebuild or on today's item: stop, report.
2. Find today's item for this run's slot in the queue (date in America/New_York). None, or its Posts row is already Ready, Published or Held: stop, report.
3. Every prerequisite listed for the item must be Published or Ready with an earlier slot. Otherwise do not produce it: take the next queue item whose prerequisites are met and whose slot is later (never more than 3 per day), record the swap in the Work Order, or leave the slot unfilled.
4. Re-read the Posts row right before writing (Core invariant 7).

## 2. Claim

Create or update the Posts row: Title, Slug, Site category (exactly one of the 25), Level, Format, Series relation and Part when the item belongs to a learning path, Publish date = the slot time in ET, Status In production, Handoff note "PRODUCING slot N {date}".

## 3. Produce

Follow the Writing Standard workflow A to F: learning blueprint and RSA ledger, evidence dossier with claim-to-source ledger, complete draft, finished visuals (cover from templates/cover.html with the logo lockup and a pop of green; cover artwork generated with Fal on the approved model and budget in Image Provider, composited into the template; while Fal is not active, code-drawn artwork only, never another provider; in-body visuals simple, mobile-first, accurate, and at the UI-STD v1 quality bar on the Visual page: comparison and reference tables as the CMP component, never a pipe table; checked in desktop and 375px renders), self-edit, 1 to 3 revenue methods per Monetization. House formatting (Brand, Content Store): the golden paragraph rhythm per Brand voice (paragraphs grow within each prose run, the last holding about 0.618 of its words, recursively; apply golden_`paragraphs.py` from KV mot-hq editorial/tools/ to the finished draft, which changes only paragraph breaks), tables to TABLE-STD, links take the link-text color from post.css (never inline colors). Format to FORMAT-STD v1 (page "FORMAT-STD v1: reading flow and anchors" under Blog Post, Founder 2026-11-19): anchor ladder, H3s where a section holds more than one idea (a prose run over about 250 words), bold only for defined terms, lists only for parallel items, one link per source per section. Order of work: structure with headings and lists first, then golden_`paragraphs.py`, then editorial/tools/format_`check.py` from KV mot-hq (0 flags, or each flag justified in the Review H2). Series lessons carry the compact navigator (hub, previous and next published lesson); unpublished lessons show as Coming soon and are never linked.

Opening quote (EPIGRAPH-STD v1, Founder standard 2026-11-19, every post): the first element of the body, before the first paragraph, is one book quote in exactly this markup, filled in and nothing else changed: `:::html` / `<blockquote class="epi"><p><span class="q">“</span>QUOTE<span class="q qc">”</span></p><p class="epi-src"><span class="a">AUTHOR</span> <span class="sep">/</span> <cite>BOOK TITLE</cite></p></blockquote>` / `:::`. Styling comes only from post.css (never inline styles). Rules: (1) a real line from a published book, word for word, that speaks to the article's core idea; never a paraphrase in quote marks and never an internet-attributed line that cannot be traced to the book; (2) short: one sentence, ideally under 15 words; (3) the QUOTE text carries no quotation marks of its own (the spans supply them); (4) the Sources section ends with an "Opening quote" subsection giving author, year, title, publisher and where the line appears in the book; (5) variety: never reuse a quote, never use a book quoted in any of the 10 most recent posts (check the epi-src lines in staged/ and posts/ in the staging store first), and Mark Douglas, Trading in the Zone at most once in any 30 posts (Founder: the site quotes it too often). Link only to URLs that exist on the live site or are Ready earlier in the queue.

## 4. Independent review (never self-certify)

Run two separate review agents that did not write the article: (a) fact, calculation, visual-accuracy and readability check against the source ledger, including the opening quote word for word against the book or a reliable citation of it (unverifiable: replace the quote, never soften it); (b) reader-experience review under RSA/IRS from beginner, practitioner and expert lenses, including the FORMAT-STD skim test (the anchors alone tell the article's story) and flow test, and every visual against the UI-STD v1 bar (below it is a High finding). At most two revision rounds. Any Critical or High finding left open, or any MOT-BRAIN critical error: Status Held with the reason, slot stays unfilled. Never publish a weaker substitute.

## 5. Stage

Staging store only: KV namespace mot-content-staging (f974e4448cab4ecd8b188ae2f9c7c3db), account 2e20daef9e755e01542c710478b88f73. Upload images to assets/img/... (new file names, content type in metadata). Write staged/{slug}.md in the Content Store format with a random preview_token and published = the slot time. Check the preview at [https://mot-staging.mforsburg621.workers.dev/posts/{slug}/?preview={token}](https://mot-staging.mforsburg621.workers.dev/posts/%7Bslug%7D/?preview=%7Btoken%7D) (cover, table of contents, visuals, links, 390px and 1280px when a browser is available), and run editorial/tools/vis_check.js from KV mot-hq at 1280px and 375px: both must print VIS-SPACE OK (Visual, UI-STD rule 9); record the output in the Release H2. Never write to mot-content, the mot-footer-xlink Worker, Pages, routes or DNS in this job.

## 6. Record and report

Posts row: Status Ready only on a clean PASS from both reviewers, Meta description, Takeaway, Monetization decision, rationale and Revenue methods, Quality score, Handoff note "STAGED slot N {date}; reviews PASS". Row body H2s: Brief, Sources & claims, Review (both reviewers' findings verbatim), Release (staging keys, preview check evidence). Activity Log entry. Report in a few plain lines: item, status, reviews, staging keys, open issues. Never mark anything done that you did not observe.

**KV-PREVIEW (Founder 2026-11-19: "In the future, can you always try to use this method to reduce KV load?").** Design iterations are previewed in the browser on the open staging page, with no KV writes. KV is written only once the Founder approves, in one batched pass (article, post.css and one history copy of each). After the pass, verify at 1280px and 375px and run vis_check.js at both widths.

**FIT-CHECK (Founder 2026-11-19, always).** After every generation or change to a visual, component, style block or article, run the fit and finish check on the rendered preview at 1280px and 375px before presenting it: Visual, UI-STD rule 15 (edges, rhythm, wrapping, alignment, text roles, interaction, overflow). Report the result with the work. Fix failures first; list anything left open.

## REFERENCE-POST v1: the standard reference for all blog posts (Founder 2026-11-19, always)

Founder: "Make this entire page THE STANDARD REFERENCE for all blog posts. The post provides a good template, style, quality, methods, and experience to reference from and use a guideline. All future posts MUST MEET the same quality level as this post."

**The reference:** The Complete Trading Learning Path, `/posts/complete-trading-learning-path/` (staging until go-live). Every future post is built from it and judged against it. Borrow the system; change the content, forms and examples.

- **Template.** Breadcrumb, H1, one-sentence dek, date and read time; cover; epigraph; an opening that sets the common belief against what the post shows; collapsed contents box; sections under short H2s; visuals placed with the text they explain; a closing section on what to do next; Sources grouped by topic with the date opened.
- **Style.** FORMAT-STD v1 in full. One worked example carried through the post. Plain definitions at first use. Our judgments labeled as ours.
- **Quality.** Every factual claim linked to a primary or official source; made-up examples say so. Every visual meets Visual UI-STD rules 1 to 15. Reference components to reuse or match: CMP table, BK quote panel, OB order-book squares, OT order-types panel, EQ running-total chart, RC recovery curve, SK stages list, framed illustration figure. Cover passes Cover Studio.
- **Methods.** UI-STD rule 11 build methods; styles once in post.css as named, versioned blocks; KV-PREVIEW; sha-checked KV writes with a history copy; staging only until the publish instruction; Change Log and Decision Log kept current.
- **Experience.** Readable at 375px with no sideways scroll; external links in a new tab (EXT-LINK); hover only on clickable things (HOVER-HONEST); tap targets 40px or more (TOUCH-TARGET); contents links land below the sticky header; accessible semantics, alt text and focus.

**Gate before Ready.** Run FORMAT-STD checks, VIS-SPACE and FIT-CHECK at 1280px and 375px. Then open the reference and the new post side by side at both widths and record, for each of the five dimensions, pass or the specific shortfall. Any shortfall is a High finding: fix before Ready. Report the comparison with the post.

**State of the reference, 2026-11-19.** Staging article sha 02441495, cover v9, post.css sha fb03d0d1. Awaiting approval as previews: MOBILE-READ v1, CMP-DD v1, CMP-ONECOLOR v1, CMP-NAME v1, color refinement. Open on the reference itself: two Cover Studio reviews of cover v9, and two unrecorded cover color exceptions (red rocket, green flag). Update this line when they close or the post goes live.
