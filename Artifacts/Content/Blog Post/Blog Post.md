---
title: "Blog Post"
notion_id: "4070ab4c57238195afdded938d742107"
---

# Blog Post

## Cross-agent authoring: common standard — 2026-11-16

All authorized AI authors—not just BLOG-BOT—must use [[MOT Universal Article Writing Standard — 50 Principles v1.1]], Content's ship gate, Blog Post metadata/brief/source ledger/finalQA, and the relevant Series/Visual/Brand standards. Claude, ChatGPT and future agents may research, draft, revise or propose lessons on assigned tasks, even if they are not the daily production agent. Do not confuse drafting rights with Posts database write, staged KV access or deployment authorization. Use the universal handoff packet (article, blueprint, sources, asset manifest, actual review results and blockers) when capabilities or rights stop short of publication. No claimed independent reviews without actual independent reviewers. Existing daily cadence and Founder queue remain unchanged.

## Required learning-path series architecture — 2026-11-15

Founder directive: A series is a pedagogically ordered **learning path**, not just a group of posts. Use [[Series]] as the planning registry, with exactly one Site category per series. Every published lesson retains its individual post category and ordinary quality gates. The series introduction is the permanent start-here hub and should be published before or alongside the first standalone lesson.

**Introduction hub (mandatory):** Write an actual broad educational overview of the entire subject, not just a table of contents. Teach its intellectual map, important concepts, prerequisites, relationships, why each component matters, and its known limits. Include a clearly ordered curriculum with the title, brief learning outcome and link for every already published lesson. Display future lessons as **Coming soon**, never link to unpublished slugs or invent URLs. The hub must remain a valuable self-contained article. Update it when lessons publish, move, split, merge, change URL or are retired; verify each link and ordered navigation.

**Individual lessons (mandatory):** One substantial distinct subject per lesson (for ICT, examples include Fair Value Gaps and Order Blocks). Explain from first principles and progress to advanced mechanics, diagrams, research, applications and counterexamples as appropriate. Each lesson stands on its own for search visitors. Include a compact series navigator: hub, previous published lesson and next published lesson, with current part context. Do not force a rigid number of lessons or duplicate material across posts. Reuse existing articles when they fit, with appropriate review. Pages should use their own clear educational titles, metadata and Site category.

**Planning and approval:** Keep planned curricula in the Series database, refine the list based on prerequisite dependencies, and maintain their progress and actual linked Posts. Proposed titles/lesson outlines are not automatically approved publication tasks. Series registered as Planned convey no instruction to consume the daily publishing slot, change Founder topic queue, change deployment authority, or write directly to live Cloudflare. Honor established Content/Blog Post, independent review, editorial, monetization and infrastructure rules.

**Completion condition:** Do not mark a series Complete until its introduction is live, the intended constituent lessons are live and correctly linked, all internal navigation works, and the learning objectives and editorial standard have been verified. Empty planned lesson URLs must never be fabricated.

## BLOG-BOT Master Writing System — controlling update (2026-11-15)

For BLOG-BOT drafting and revision, follow [[MOT Universal Article Writing Standard — 50 Principles v1.1]]. Newer Founder selections supersede earlier house-style demands for mandatory macro-to-micro ordering, plain/dry voice, and excluding an educational roadmap. Preserve first-principles clarity, technical rigor, existing topic/metadata/format/disclosure requirements, and the current ship gates. Topic-driven variation, expressive literary prose and artistic immersive visual direction are required; add elements only when they earn their reading cost. The benchmark draft for Support & Resistance is NOT approved for publication; its diagrams remain incomplete and independent review was not performed.

`class BlogPost extends Content` — every article. Instances: Posts; grouped by Series.

## Attributes: cadence

One post daily, developed at 6:00 AM and published at 8:00 AM America/New_York by two scheduled tasks, "MOT daily blog post: develop and stage (6 AM)" and "MOT daily blog post: deploy (8 AM)". The steps live only in their runbooks under Task; this page holds the standard. Stop either from its Work Order. A post not staged by 8:00 AM is not published that day; the 8:10 AM X share follows a publish. X schedules are separate. Agent-team blog schedules stay paused. Accountable role (2026-11-07): BLOG-BOT drafts and publishes, DATA-BOT fact-checks, WEB-BOT takes separately assigned technical and visual work; until that cutover is verified, the scheduled tasks remain the runtime.

- Series publish in order, generally one installment per series per week, with next-article links and series navigation.
- Monthly coverage includes Psychology, Risk/Execution, Structure/TA and Markets/Economics. Series parts count toward their pillar.
- Reduce volume if quality slips, corrections increase, indexing deteriorates, traffic per article falls materially, or projected usage passes the budget.

## Attributes: topic balance

Provisional portfolio targets, assessed over a rolling 20 published articles; not a growth formula or per-post quota. Log one primary role in the brief, with no new schema. For shorter runs favor core subjects and avoid consecutive reference explainers. Never delete or republish to meet a ratio. Role is separate from Level, Format and pillar.

| Role | Target | Belongs here |
| --- | --- | --- |
| Core subjects | 60% (about 12 of 20) | Market behavior, psychology, decisions, risk, trade management, evaluating methods |
| Discoveries | 25% (about 5) | Sourced market history, research, unusual events, explained statistics |
| Reference education | 15% (about 3) | Settlement, order instructions, platform mechanics, supporting knowledge |

Choose topics around enduring reader interests: understanding market behavior; deciding under uncertainty; recognizing trading psychology; evaluating methods and evidence; understanding risk and trade management.

## Methods: pickNext()

**Topic gate.** Before research, answer in the brief: (1) What makes the intended reader want this: a recognizable experience, unresolved question, surprising supported finding or compelling story? (2) What specific understanding, discovery, perspective or capability does it deliver? (3) Why does it warrant a full article? This is editorial judgment, not measured demand; record real demand evidence only when available. A reader-led headline must describe the substance; a glossary entry with a curiosity hook does not pass. History and research need no invented trading message.

Inspect published articles and planned Ideas first. Refine overlapping records rather than duplicating. Example directions are hypotheses, not approved articles: evaluating a losing trade; a failed breakout; a short winning streak; regret after a missed move.

**Founder queue (2026-11-08).** Idea rows whose Notes start "Founder queue #N" publish next, in N order, before any scored Idea; they still pass the topic gate brief and the full ship gate.

**Rank.** One score: Content `score()` out of 100, recorded on the row. Real search demand, series or cluster fit and vetted affiliate fit count inside audience relevance and reader value; there is no separate ranking pass. Highest goes to the brief; ties go to the idea that strengthens a cluster. Then apply market conditions.

## Methods: pipeline

The develop run takes a row from Idea to Ready in one pass; the deploy run takes it to Published. Status changes only at the handoffs below, each with a one-line Handoff note. Row bodies use four fixed H2s: **Brief** (template below), **Sources & claims** (source pack and claim log in one table), **Review** (lint result, both reviewers' checks and scores, tier, revisions) and **Release** (staged file, preview checks, publish steps, live checks, rollback). The post text lives only in its Markdown file (Content Store); never copy the draft into Notion.

| Status | Set by | Means | Exit |
| --- | --- | --- | --- |
| Idea | Growth, MOT | Topic with pillar, level, keyword, intent | Picked by the develop run (pickNext) |
| In production | Develop run | Brief, research, draft, visuals, lint and the two independent reviews, in one run | Clean PASS and staged: Ready. HOLD: Held. Cannot meet the bar: Killed |
| Ready | Develop run | Staged file and release record exist; clean PASS, Tier 1 or 2 | Deploy run publishes: Published |
| Published | Deploy run | Live URL works; OG card correct | 30 or 90-day review: Needs refresh |
| Held | Any run, MOT or the Founder | Review HOLD, technical block, Tier 3 or a Founder hold; reason in the Handoff note | Cleared by MOT or the Founder: back to In production or Ready |
| Needs refresh | Growth | A review flagged an update | Revision passes the ship gate: Published |
| Killed | MOT | Cannot meet the bar | Reason noted |

The ship gate (Content) runs on every item before Ready; a missing source, inaccessible policy, uncertain rights, incomplete disclosure or failed check blocks release. A post marked done is not published until its Live URL works.

**After publishing.** Verify the live URL, then one dedicated X share (X Post). 48 hours: log X results. 30 and 90 days: review Search Console and flag refreshes. Add relevant internal links from older related articles. Corrections: Content.

**Records.** Posts is the sole planning and production ledger: topic ideas are Idea rows. The article itself is one Markdown file, `posts/&lt;slug&gt;.md` in KV namespace mot-content, with its header block driving the card, RSS, sitemap, head tags and categories ([[Content Store]]). Search slug and URL before creating a row. Posts owns production status, content, approvals and Live URL. The Globex series is not continuing: the one Globex guide covers it (planning database deleted 2026-11-08). A share needs an actual new publication, a verified live canonical URL and a duplicate check; metadata reconciliation never triggers one. Never invent a live slug.

## Attributes: article elements

**Mandatory macro-to-micro style (Founder directive, 2026-11-10).** Every new blog post and revision uses the relevant context to build toward mechanisms and detail, with the approved adaptations in sections 1.1 and 1.2 of the [[MOT Editorial Standard — Comprehension, Continuity & Technical Depth]]. Supply only the context the next idea needs. Direct questions receive direct answers; research findings may lead; advanced posts state prerequisites; history follows its chronology after brief context; references prioritize lookup. Those applications need no separate permission. A genuinely different overall style requires an explicit Founder instruction. Select examples, depth, visuals and headings for reader benefit. X earns curiosity; the blog delivers understanding, evidence and depth. Every added paragraph must teach or serve the page's purpose.

**Depth and coverage.** Deliver the understanding promised by the title for the stated audience. Full guides may match the depth of [Globex](https://mindoverticks.com/posts/globex/) and [Liquidity](https://mindoverticks.com/posts/liquidity-spread-depth-volume/), but their inventories are not compulsory templates. Include definitions, mechanisms, measurement, examples, research, history, rules, practical evaluation and evidence grades only where they materially serve this subject. Retain relevant evidence and technical distinctions; explain material uncertainty and limitations. Do not invent history, examples, application checklists or a trading lesson to fill a section. Explain unfamiliar terms in line and state advanced prerequisites rather than teaching every article from zero. A reference, narrow answer or series installment may be complete at a shorter length; record its scope in the brief. Sources and required publication notices remain mandatory.

**Numbers (Founder, 2026-11-08).** Use few numbers, chosen for impact. Keep a figure only where it is the point: a probability as a percentage or ratio, a single result such as win − loss = profit, the figure a claim depends on. Lead with the result, then show only the working necessary to explain or reproduce it. Do not add tables of probabilities, chains of equations or calculation graphics that make the lesson harder to follow. Prefer one continuing worked example when it remains representative; contrasting examples are allowed when conditions or comparisons are the lesson. Use only the figures and calculation steps needed for understanding; say obvious steps in words. Sample, period and method stay in the claim log and Sources, and go in the text as a plain phrase only when they change how the reader should read the figure. A calculator is optional, only when the reader would run their own numbers. Every number kept is still sourced and recomputed in code (B11).

**Elements of a full guide.** Publication furniture stays consistent: kicker and H1; one-sentence dek; dateline and read time; cover; concise opening; collapsible contents where required; body; relevant sources, disclosures, revision notes and navigation. Body teaching follows the MOT Editorial Standard's macro-to-micro applications. Place evidence grades with the findings they interpret when useful. Explain material limits inline or in a dedicated section as appropriate. What to keep, practical checklists, stat tiles and an extra closing implication are optional; omit them when redundant. The hook and collapsed contents are the only elements before the first section. No mandatory number of introductory paragraphs or body graphics. Retain relevant monetization and disclosure requirements without manufacturing a practical lesson.

**Required on every post:** specific plain title; one-sentence dek; a collapsible table of contents at the top ("In this guide") linking every H2, on any post with four or more H2s; unfamiliar terms defined before reliance, with advanced prerequisites stated; demonstration or evidence appropriate to the page's purpose (test 2); material limits or uncertainty, where applicable (test 7); sources section with every source linked; reader notice where appropriate and Disclaimer link; hypotheticals labeled, actual data identified with instrument, source and period; 1 to 3 revenue methods with contextual disclosure (Monetization); unique cover.

**Used when they serve the lesson:** hook of 2 to 4 short paragraphs in the reader's world; worked example with diagram; misconceptions and exceptions; how to think about it (habit, checklist, mistake to avoid); takeaway box of 3 to 5 bullets; series navigation or Up next; Share on X and Follow @MOT_HQ; primary sources and related lessons; a memorable closing idea. Say AI assisted only when accurate and useful. Never claim review that did not happen.

**Length** follows the promised scope and necessary explanation. Earlier guide ranges (Core or Advanced about 4,000 to 7,000 words; Basics about 1,500 to 2,500) are orientation only, not targets, minimums or acceptance thresholds. Narrow answers and references may be much shorter. Split when topics form useful independent lessons or are read on different days. Never pad, repeat prerequisites or compress necessary reasoning to hit a count. Calculate the displayed read time from the actual post.

**Metadata:** Title (60 characters or fewer), Slug, Meta description (140 to 160), Pillar (internal), Site category (one of the 25; header field pillar, cover kicker), Tags (3 to 5), Level, Series and Part, Primary keyword, Takeaway, cover and OG file, Publish date, last updated, Affiliate links, Spot-check.

**Categories and tags.** Every new post and revision populates them. **Category (Founder, 2026-11-12):** every post has exactly one Site category, one of the 25 on [/categories/](https://mindoverticks.com/categories/), chosen by the definitions on that page (for example PDT, Reg T, T+1 and FINRA margin rules are Regulations & Market Mechanics; order types and account types are Trading Fundamentals; the Greeks are Options). The same value goes in the Posts row's Site category, the post header field `pillar` (the field name is historical; it holds the Site category), the cover kicker in capitals, the card label and the Filed under line. The Notion Pillar stays an internal planning field and never appears on a cover or card. The site builds /categories/ and /tags/ from the post cards: the card kicker before the level is the Site category; the card's data-tags attribute holds 3 to 5 tags separated by |, each a real subject of the article. Reuse existing tags before adding one. A revision updates the kicker and tags if the subject changed. A card without data-tags still gets tags from a vocabulary match on its title and dek, as a fallback, not the standard. Tag terms with one post stay noindex until a second post joins them.

| Format | Use it for |
| --- | --- |
| Explainer | One concept, end to end, at full-guide depth |
| Deep dive | Advanced mechanics (Greeks, microstructure, quant) |
| Strategy guide | Complete rules, rationale, failure modes, testing checklist; always hypothetical |
| Series part | One installment, with brief prior context only if needed and useful series navigation |
| History | A market event told as a story |
| Trader profile | A famous trader's method and mindset, sourced |
| Book breakdown | Two or three ideas from a classic, with Amazon link when approved |
| Research breakdown | A landmark study in plain English |
| Data release guide | How a release is built, read and historically treated; never the latest number |
| Myth vs evidence | A popular claim checked against evidence |
| Software review | Honest review per Monetization |

**Flexible pattern for practical, reader-first posts** (psychology, execution, decisions); reference: [[Knowing When to Trade Patience, Timing, and the Discipline to Sit Out|Knowing When to Trade]]. Open with the reader's real problem and state the idea early. Establish the governing principle. Develop through purposeful H2s in the order a reader needs: recognize, understand, decide, improve. Make advice operational with conditions, examples, decision questions. Add tools only when they support the point, with limits. Connect action to review, judged on information available at the time. End when the promised answer is complete; add a concise implication only when useful. Evidence of an approach, not a mold.

**Presentation.** One H1; logical H2 and H3; consistent spacing; readable line length; restrained palette; no excess callouts. Honest promise in title and opening; central insight early. Use a useful question, contrast, scenario, analogy or supported surprise; no clickbait, fake suspense, forced jokes or false urgency. An analogy states where it stops being accurate. Charts answer a question, with labeled axes, units, timeframe, source and annotations, honest scales, mobile legibility, accessible contrast. A CTA is relevant, optional and proportionate. Read it as the target reader; inspect mobile.

**Evidence and book references.** Occasional, when they make the lesson more accurate, useful or memorable; not a quota. Probabilities follow Market Statistic: event, market, timeframe, sample, method, source, caveats. Name the book when useful, explain in our words, add our application or critique. Vary hooks, transitions and section sequences across posts. Technical distinctions that change interpretation get explained: activity vs aggressor-side pressure for volume; invalidation vs execution and slippage for stops; formula and denominator for metrics.

**Assets.** Consider a downloadable template, worksheet or calculator when it solves a real reader problem; test usability, calculations, privacy and mobile first. No asset ships without QA.

## Attributes: writing style

The required overall teaching style is macro to micro, as defined in the MOT Editorial Standard, section 1.1. The Founder-requested Fibonacci rewrite and price-movement draft illustrate the progression. The [GameStop guide](https://mindoverticks.com/posts/gamestop-short-squeeze/) remains a reference for house voice and evidence handling where compatible with that progression. Reviewers score Clarity and Voice against this section and the [[MOT Editorial Standard — Comprehension, Continuity & Technical Depth]], the canonical standard for teaching order, continuity, cognitive load and the prepublication questions. This section is its house-style part; read both before drafting, revising or reviewing.

- **Macro to micro, always.** Apply the MOT Editorial Standard, sections 1.1 and 1.2: relevant context before dependent detail, with concise orientations, early answers and findings, chronological history and lookup references as appropriate. Do not force a long introduction or unnecessary stages. Only a genuinely different overall teaching style needs an explicit Founder instruction.
- **Nothing in the way.** Between the cover and the first section the reader meets only the hook and the collapsed table of contents. No terms box, stat row or other component before the first section. The text reads in one continuous body type: no one-line take, pull quote or display-size sentence anywhere in the post; the opening makes the central idea clear without delaying a direct answer or forcing a hook onto a lookup page.
- **Formatting for flow and anchors.** Every post follows [[FORMAT-STD v1 reading flow and anchors|FORMAT-STD v1: reading flow and anchors]] (Founder 2026-11-19): formatting is navigation for a skimmer and a straight-through reader; anchors by scarcity; H3s where a section holds two ideas; bold only for defined terms; lists only for parallel items.
- **Terms in line.** Define unfamiliar terms in plain words before relying on them, preferably at first mention, in bold once. State advanced prerequisites and do not repeatedly define established knowledge. A lookup entry may open with its definition.
- **Sources as quiet links.** Link the source on a natural phrase in the sentence. No parenthetical citations in running text. Say once where a section's facts come from, then stop repeating it. The grouped Sources list still carries every source.
- **Say only what the source says.** Match the strength of each sentence, heading and label to its source: "likely helped" stays "likely helped". Mark our own reasoning as ours. Say whether a price is a close, a high or a low.
- **Fewer, purposeful sections.** About six to nine H2s in a full guide, each a plain statement of what the reader gets. Evidence grades sit inside the section that presents the findings, not in a section of their own. Depth is unchanged (Depth and coverage): this governs order and furniture, not coverage.
- **Purposeful visuals, right there.** A body graphic answers a specific reader question more clearly than prose or an existing table. Place it with its explanation; the text still carries material numbers. Skip redundant, decorative or unverifiable graphics. No body-graphic quota (MOT Editorial Standard, section 1.2; Visual, in-post charts).
- **Plain, calm, a little dry.** Short declarative sentences, a trader talking to traders. Test the popular story against the evidence and say what held up. No forced jokes.
- **Borrowed principles, never copied work.** Use plain talk, well-placed visuals and continuing examples where useful, and test claims against evidence. Add contrasting cases when a single case would mislead. Omit techniques that add no understanding. Never imitate another site's wording, structure or graphics (A7, F9).

## Invariants

Rules E1 to E10 (blog writing and links) live on [[Content]] with every other rule ID.

## Methods: templates

```jsx
Working title:
Pillar / Series + part / Level / Editorial role:
Reader: who they are, prerequisites
Purpose and promised value:
Why this reader wants it (topic gate):
Takeaway (one sentence):
Search intent + primary keyword:
Angle: what we will explain better than the top results
Page type and central question, or reference scope and navigation:
Macro-to-micro progression: necessary context → foundations/mechanism → supported detail; adapt for early answers/findings, chronology or lookup as appropriate
Techniques selected or materially adapted, with reader-benefit reason (ES 1.2; no compulsory inventory):
Founder exception for a genuinely different overall style, if requested (quote actual instruction; otherwise none):
Evidence, example continuity or contrasting cases, and purposeful visuals if needed:
Material interpretation-changing distinctions, limits and appropriate stopping point:
Market conditions read, source and date (if angled):
Internal links:
Sources to find:
Monetization assessment (1 to 3 methods; reader-benefit rationale; placement; tip yes or no; alternatives and limits):
Spot-check: yes or no, and why
```

**Sources & claims**, one table, primary sources first. The writer fills the first four columns from sources opened during the run; the fact-checker fills Verified and adds rows for anything missed. The writer never edits Verified.

| # | Claim or key fact as written | Source: title, publisher, link, accessed | Passage that supports it | Verified |
| --- | --- | --- | --- | --- |
| 1 |  |  |  |  |

Under the table, short notes only: definitions, what the top results miss, misconceptions to address, conflicts or open questions.

## Methods: finalQA()

The one checklist for blog posts; Review and the runbooks point here. It is split by who checks, so nothing is checked twice.

**Lint checks these** ([[Lint post and X checks|Lint: post and X checks]]): title 60 characters or fewer; one-sentence dek; meta description 140 to 160; header fields; 3 to 5 tags and the exact Pillar; slug matches the file; cover exists at 1200×630; alt text on every image; green in the body only as #3EEB24 and within the selective count (Visual, Green in post bodies); Sources section; material limits and any need for a separate Limits section judged by the reviewer; no Conclusion section or "in this article" intro; em dashes; the Brand Never-write list; emoji; newsletter or subscribe CTA; paragraphs over 4 sentences; plain-text URLs; Amazon tag, rel, disclosure and Associates statement; cashtags.

**The runs check these** (develop and deploy runbooks): cover lockup position and conditional semantic use of cover-green (zero green is allowed; if used, one meaningful group only) in render metrics; preview at 390px and 1280px with no horizontal overflow at 375px; table of contents entries resolve to their H2s; tables, charts and embeds legible on mobile; every link returns 200; after publish, the card, RSS, sitemap and Filed under line, and no 404s in the sitemap.

**Reviewers check these** (judgment):

- [ ]  Title specific and honest; tags are real subjects of the article
- [ ]  1 to 3 revenue methods; revenue-decision file complete; placement relevant, approved, substantiated, non-intrusive
- [ ]  Reader or risk notice where appropriate; disclosure before or with each endorsement
- [ ]  Hypotheticals labeled; math recomputed in code and matching the text and visuals
- [ ]  Every statistic and non-obvious claim linked, and each source supports its exact claim
- [ ]  Limits, technical distinctions and failure modes explained accurately
- [ ]  Any body visual resolves a specific reader question better than prose or an existing table, and meets Visual production and accessibility standards. Omission is valid when text is clearer; do not mark a missing essential explanation as not applicable.
- [ ]  Examples are representative and reproducible where used, with assumptions. Continue one case where helpful; add contrasting cases when necessary; omit manufactured or irrelevant examples.
- [ ]  Practical resources (templates, calculators, downloads) exist and work wherever the post claims them
- [ ]  Cover unique to this post, not a repeat of recent covers, on brand; slug short
- [ ]  Internal links genuine; glossary terms linked on first mention where the entry is live
- [ ]  Numbers selective (Numbers): retain interpretation-changing figures and only the calculation steps needed to explain or reproduce them; no redundant numeric displays
- [ ]  Coverage fulfills the page's purpose and audience prerequisites. Evidence, terms, rules and material limits are handled where needed; no mandatory example, history, evidence scorecard, checklist or What to keep section when irrelevant or redundant. Sources and publication requirements still apply.
- [ ]  Writing style followed (Attributes: writing style): appropriate macro-to-micro application; only the hook and the contents before the first section; no take line, pull quote or display-size text; unfamiliar terms explained before reliance; sources linked on natural phrases; no sentence, heading or label stronger than its source; the six groups of prepublication questions in the MOT Editorial Standard (section 13) each answered yes or no with evidence in the Review H2
- [ ]  Macro-to-micro progression follows ES 1.1 with appropriate early answers, findings, chronology or lookup organization. Necessary context is present without needless background; any genuinely different overall style has an explicit Founder instruction recorded in the brief.
- [ ]  No repeated phrasing or stock headings against the last 3 posts; retain the required macro-to-micro progression
- [ ]  Learning path and series navigation correct where applicable; useful asset considered where relevant. Central question or scope, examples, mechanisms, confusion checks, transitions, visuals, material limits and ending follow ES 1.2's use/adapt/omit guidance.
- [ ]  AI or synthetic-media disclosure when required; no unsupported authorship or review claims
- [ ]  No news, signals, personalized advice or unsupported claims; high-risk content held

## Attributes: revising existing articles

- Revise live posts to the MOT Editorial Standard; its section 12 holds the procedure. Historical routes returning 404 are not silently republished. Track revisions and image replacements apart from deployment; keep rollback evidence.
- Revision targets. Psychology: anticipation, regret, attention, mental accounting and loss aversion as supported explanations, realistic labeled scenarios, ways to observe behavior in a journal. Risk: percent vs fixed-dollar, compounding, drawdown recovery, payoff distributions, costs, execution, limits of a fixed percentage. Journaling: usable template, completed multi-trade example, review walkthrough, win rate, average R, expectancy and profit factor, journal vs software, selection bias, small samples. Mechanics: order interaction, contextual candle sequences, RVOL vs liquidity, meaningful zones, failed breakouts and retests; never infer hidden orders with certainty. Stops: trending and range examples, stop-market vs stop-limit, ATR as illustrative, logical stops with unattractive risk and reward. Globex: session participation, spreads, contract schedules, trade dates, event timing; keep the Globex cover.
- Learning paths: Foundations, Risk Management, Psychology, Technical Analysis, Trading Development, Global Markets. Link only existing lessons; proposed guides are not published pages.
- Override: the Globex intro ships with zero tips and two ordered book affiliates; the removed tip is not restored.

## Instances and children

[[Posts]]

[[Series]]

[[Existing articles — subject and audience editorial review — 2026-11-04]]

[[MOT Editorial Standard — Comprehension, Continuity & Technical Depth]]

[[Sitewide editorial revision — 2026-11-10 (progress record)]]

## Readability amendment — 2026-11-14

All future drafts and reviews must follow the [[MOT Editorial Standard — Comprehension, Continuity & Technical Depth]], especially its 2026-11-14 readability and narrative continuity amendment. Check coherent idea progression, reader context, concrete explanation, natural rhythm, no repetitive filler, and a meaningful reader reward. This is a human editorial gate, not a word-count or automatic-lint pass. Preserve the existing format, evidence, publishing and safety requirements.

[[FORMAT-STD v1 reading flow and anchors|FORMAT-STD v1: reading flow and anchors]]
