---
title: "Sitewide editorial revision — 2026-11-10 (progress record)"
notion_id: "4140ab4c57238161b34ad11b54c4ac45"
---

# Sitewide editorial revision — 2026-11-10 (progress record)

Progress record for the Founder's sitewide editorial improvement brief of 2026-11-10. Standard applied: [[MOT Editorial Standard — Comprehension, Continuity & Technical Depth]]. Run by Claude in the Founder's session, acting as Architect. Stages: Discovered, Audited, Revised, Fact-Checked, QA-Approved, Published, Verified.

## Totals

- Discovered: 18 published posts (live sitemap and KV `posts/` agree).
- Audited: 18.
- Revised, published and verified live: 17.
- Audited, not revised: 1 (Fibonacci Retracements; it met the standard and was being edited in another Founder session during this run, last modified 6:04 PM ET).

## What each stage means here

- Revised: exact-text replacements, moves and deletions applied to the canonical file `posts/<slug>.md` in KV mot-content. Each operation had to match exactly once or nothing was written.
- Fact-Checked: every worked-example number in the revised posts was recomputed in code and matched. No sourced fact, figure, date or citation target was changed, so sources were not re-opened. This is not the independent fact-check in Content, Ship gate.
- QA-Approved: one internal review pass per batch of three, by the same agent that revised, before publishing. The two-reviewer independent gate was not run. No human review took place.
- Published: file written, read back byte-for-byte, post URL purged from the Cloudflare cache.
- Verified: live page fetched after the purge; headings, new text and markdown rendering confirmed. Tag balance of the HTML checked before and after each change.

## Articles

| Article | Reader and form | Main problems found | What changed | Stage |
| --- | --- | --- | --- | --- |
| [The 1% Rule](https://mindoverticks.com/posts/one-percent-rule/) | Basics, risk arithmetic | Terms box before the lesson; share-count how-to came after two streak sections; 13 long paragraphs; no transitions; stale "next post" line | Terms defined in line; one trade first, then the streak, then its odds; transitions added; paragraphs split; citations as natural links; sections renamed | Verified |
| [Trading Journal](https://mindoverticks.com/posts/trading-journal/) | Basics, practical | Two research sections ahead of the journal itself; terms box; Related reading mid-article | Journal first; hindsight study explains fields 1 to 3; overtrading study explains review step 1; small-sample caution added to the example | Verified |
| [Support and Resistance](https://mindoverticks.com/posts/support-and-resistance/) | Basics, chart reading | "Here's what..." roadmap intro; terms box; role reversal after the how-to; a term used before its definition | Hook states the idea; terms in line; role reversal moved ahead of marking; explanations separated from evidence; mistakes reordered | Verified |
| [Disposition Effect](https://mindoverticks.com/posts/disposition-effect/) | Core, research breakdown | Terms box; realization rate used before the reader saw a count; abrupt jump from research to practice | Counting example now opens the evidence; terms in line; plain reading of prospect theory added; bridge into the practical sections | Verified |
| [Expectancy](https://mindoverticks.com/posts/expectancy/) | Core, explainer | 17 H2s; terms box; history between the hook's question and its answer; parenthetical citations | Worked example moved to the top; formula, research and streaks became H3s; history moved late and labeled; terms in line; take line removed | Verified |
| [The Greeks (hub)](https://mindoverticks.com/posts/options-greeks/) | Core, beginner path | Objectives list and seven-term glossary ahead of the lesson; "four things" introduced five items; one overpromise | Objectives and glossary removed, terms defined in Options in one minute and the example; four forces named; theta pull line made exact | Verified |
| [Hedging](https://mindoverticks.com/posts/hedging/) | Core, full guide | Stat row and terms list before the lesson; hedge ratio given only in formal terms; three overloaded sentences | Stat row and terms list removed, terms defined at first use; plain reading before the formula; long sentences split | Verified |
| [Liquidity](https://mindoverticks.com/posts/liquidity-spread-depth-volume/) | Core, full guide | Opened on a 1985 definition before any example; stat row and terms list; dense episode paragraphs | Order book and the $28 example first, then The four parts of liquidity; contents reordered; terms in line; five long sentences split | Verified |
| [Globex](https://mindoverticks.com/posts/globex/) | Core, reference guide | Topic order jumped from the clock to the dollar and back; fix used before its definition; stat row | Clock sections grouped first (hours, events, fixes), then the money sections (dollar, four clocks, cross-market); contents reordered; bridge added. Schedule, calendar and figures untouched | Verified |
| [Partial Fills](https://mindoverticks.com/posts/partial-fills-explained/) | Basics, execution | Compressed, formal sentences throughout; "Source:" tags at paragraph ends | 27 passages rewritten in plain language with the same facts; sources linked on natural phrases | Verified |
| [T+1 Settlement](https://mindoverticks.com/posts/t1-settlement-available-cash/) | Basics, cash-account mechanics | Abstract phrasing; parenthetical citations | 18 passages reworded; citations as natural links | Verified |
| [Delta](https://mindoverticks.com/posts/options-delta/) | Core, series part | Take marker; IV undefined for a cold reader | Term bolded in the hook; IV and share-equivalent glossed | Verified |
| [Gamma](https://mindoverticks.com/posts/options-gamma/) | Core, series part | Hook assumed Part 2; 275 and 305 shares given for what read as the same thing | Hook stands alone; the two figures explained; one sizing sentence made descriptive | Verified |
| [Theta](https://mindoverticks.com/posts/options-theta/) | Core, series part | Take marker; IV undefined | Term bolded; IV glossed | Verified |
| [Vega](https://mindoverticks.com/posts/options-vega/) | Core, series part | Take marker | Term bolded | Verified |
| [Rho](https://mindoverticks.com/posts/options-rho/) | Core, series part | Take marker | Term bolded | Verified |
| [GameStop](https://mindoverticks.com/posts/gamestop-short-squeeze/) | Core, history (reference post) | Leftover take sentence repeating the hook | Sentence removed | Verified |
| [Fibonacci Retracements](https://mindoverticks.com/posts/fibonacci-retracements/) | Core, myth vs evidence | None material | None | Audited |

## Common problems

Terms boxes and stat rows ahead of the lesson. Abstraction or research placed before the concrete case. Sections with no first line saying why they follow. Compressed, formal sentences carrying two claims. Parenthetical or tagged citations. Fragmented short sections in the oldest posts.

## Backups and rollback

- Full pre-run copy of all 18 posts: `history/posts/<slug>.md@2026-11-10T22:50:39.026Z`, plus `history/index.json@...` and `history/templates/post.css@...` with the same stamp. A second history copy was saved before each write.
- Roll back one post: copy its history file over `posts/<slug>.md` and purge the URL (Content Store, Roll back). index.json, the Worker and post.css were not changed.

## Not done, and open items

- Headers were not changed: modified dates, read times, descriptions, slugs, covers and tags are as before (Content Store, wording-only rule).
- Two wording fixes touch precision, not numbers: the Greeks hub theta pull line, and the Gamma 275 versus 305 explanation. No dated correction note was added; MOT or the Founder decides whether one is wanted.
- No new graphics. Visual needs noticed: a fills-ladder figure for Partial Fills; the probability-table image in the 1% Rule conflicts with the Numbers rule; both left as follow-ups.
- 14 unpublished full-guide rewrites from 2026-11-08 remain in `staged/` (globex, hedging, liquidity, one-percent-rule, options-delta, gamma, greeks, rho, theta, vega, partial-fills, support-and-resistance, t1-settlement, trading-journal). They use the retired terms box and take line and are now behind the live files. Untouched; the Founder decides whether to rework or retire them.
- Posts database rows were not edited.
- Agent Roster prompts were not edited; the scheduled jobs read the develop runbook, Content and Blog Post, which now point at the Editorial Standard.
- Layout was measured with Cloudflare Browser Rendering on five revised posts (liquidity, expectancy, globex and options-greeks at 390px; hedging at 1280px): no horizontal page overflow, text column 358px on a phone and about 704px on desktop. No screenshots were viewed and no CSS was changed.
