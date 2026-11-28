---
title: "Visual"
notion_id: "40b0ab4c572381d6a0d8f2b0dd0179a0"
---

# Visual

[[MOT and Tick — approved character references]]

## In-post UI quality bar, UI-STD v1 (Founder standard 2026-11-19, always)

Founder, on the CMP v2 markets table: "Make this quality level of visual element the standard, always." Every in-post visual element (tables, comparisons, keys, figures, callouts, navigators) ships at this level. Reference: the Markets and Four lenses tables in The Complete Trading Learning Path (staging). Component spec: Content Store, Body, CMP v1/v2; CSS in post.css only.

1. **Purpose-built, never default.** A comparison or reference table is a CMP component (div.cmp), not a pipe table. Other elements reuse an existing post.css component or get a new documented one; never inline styles.
2. **Clear hierarchy.** One title line (caption or figure title), quiet uppercase column labels, the row subject strongest (white, semibold, with a small blue line icon and a short tag), body values in body grey, secondary items dimmer.
3. **Compact and flat.** Tight padding (about 10 by 14px), hairline dividers, a flat dark card with a 1px border. No outer glows, heavy shadows, gradients behind text or decorative effects.
4. **Uncluttered encoding.** One item per line when items carry a value; values in an aligned column. Magnitudes as small meters with a key (3 bars). Color carries meaning only: red = high impact or risk, blue = medium or neutral, grey = lower, green only for good or profitable (Visual green rules). Never color alone: text or screen-reader labels carry the same meaning.
5. **Honest content.** Ratings and summaries that are our judgment say so in the key or note, and go through fact-check like any claim. No facts added for decoration.
6. **Mobile first.** At 375px rows become stacked cards with no sideways scroll; check desktop and 375px renders before staging.
7. **Accessible and calm.** Real table semantics (caption, th scope), aria labels, visible keyboard focus, motion only subtle and scroll-linked, off under reduced motion.
8. **Review gate.** The reader reviewer judges each visual against this bar; anything below it is a High finding (fix before Ready).
9. **Consistent spacing, VIS-SPACE v1 (Founder 2026-11-19, always).** Every visual block (tables, comparison cards, figures, charts, images, asides, collapsibles, the contents box, button rows, code) sits on the paragraph column: same left and right edges as the text (70ch), 28px above and below (24px on phones), 12px between stacked collapsibles (10px on phones), 14px corner radius, 16px inner padding (14px on phones), and content inside a box never touches its border. post.css applies this globally (VIS-SPACE v1 block); never override it with inline margins or padding. Check: run editorial/tools/vis_check.js from KV mot-hq on the preview at 1280px and 375px; it must print VIS-SPACE OK at both.
10. **One idea per chart (Founder 2026-11-19, always).** "Charts should be a tool to simplify the written context to the user and reinforce understanding." A chart shows the single idea the nearby text states, in the fewest marks that make it obvious: its title is that idea, it adds no data, examples, notes or extra rows the text already covers, and it needs no reading beyond the title, the big numbers and one short label each. Sophisticated build, simple picture: "use complex methods to convey simple visuals that explain the given context with precise acuity" (Founder 2026-11-19). Finish matters too ("sleek and sexy"): refined fills (subtle vertical gradients, a 1px top highlight), generous bar widths, large tight-tracked key numbers, faint dashed guide lines only where they anchor the idea, and a staggered reveal (what stays, then what changes). If a chart needs a paragraph to read, cut it down or drop it. Reference visuals (updated 2026-11-19): the RC v2 recovery curve, EQ v1 running-total chart, OT v3 order-types panel, BK v1 quote panel, OB v2 order-book squares and SK v2 stages table in The Complete Trading Learning Path (staging). The earlier reference, the two-bar REC v3 chart, was replaced by RC v2.
11. **Build methods (Founder 2026-11-19, always: "use better coding, rendering, styling methods").** Text in charts is real HTML text, never drawn into an image, so it stays sharp and readable at every size. Values are data, not hand-set sizes: a data attribute or custom property drives each bar or mark. Colors and sizes are design tokens (CSS custom properties) on the component root. Sizing is fluid against the component's own width (container query, cqi units, clamp()), not the viewport. Animation changes a registered custom property (@property) rather than scaling elements, so borders, corners and text never distort; it is scroll-linked, subtle and off under reduced motion. Components use logical properties, contain their layout, support forced-colors (high contrast) mode, and carry a screen-reader description linked to the caption. Rendering is checked at desktop and 375px: whole-pixel bar edges, no blur, no overflow. Reference CSS: the RC v2 and EQ v1 blocks in staging templates/post.css (the earlier REC v3 copy stays at mot-content-staging history/templates/rec-v3.css).
12. **One surface color, SURFACE-STD v1.2 (Founder 2026-11-19, always: "Make them match. Make this a standard.").** Every visual on a post sits on the same surface: figure cards, framed panels, frameless 2x2 panels (each cell), comparison tables (CMP) and any future component all use the token --vis-surface #050608, with --vis-surface-hover #0a0b0e for hover (v1.2, Founder 2026-11-19: "Dark all visual element backgrounds more."; v1.1 used #08090c and #0d0f13 after "Make all visual element background slightly darker."; v1 used #0b0d10 and #101318). The tokens are defined once in post.css (SURFACE-STD v1.1 block, kept last in the file) and components read them; never hard-code a different dark, a gradient, or a translucent white overlay as a visual's background. The page itself stays solid black #000000. Check: in the preview, every visual's computed background is rgb(5, 6, 8).
13. **H2 bullet, H2-BULLET v1.1 (Founder 2026-11-19, all posts: "Remove the bullet points from H3, put them on H2" and "Change 'Sources' H2 bullet point to green").** An 8px brand-blue #1d9bf0 dot sits before every post H2. The Sources H2 dot is green #22c55e. H3s have no dot. Defined once in post.css (H2-BULLET block). Check: 10 blue dots and one green dot on the hub post, none on any H3, and no H2 wraps its dot onto its own line at 375px.
14. **White list markers, LIST-WHITE v1.1 (Founder 2026-11-19, all posts: "Make non-H2 bullet points white" and "And list numbers").** Every list bullet and list number in a post body is white #fff, including the numbers in the contents list. Blue dots are reserved for H2s. Defined once in post.css (LIST-WHITE block). Check: the computed ::marker color of every list item is rgb(255, 255, 255).
15. **Fit and finish check, FIT-CHECK v1 (Founder 2026-11-19, always: "Spacing, padding, margins, formatting; these problems occur often. I'd like it to be that standard that we check for these issues with every generation.").** Every generated or changed visual, component, style block or article edit is checked on the rendered preview at 1280px and 375px before it is presented as done, and the result is reported with it. VIS-SPACE (rule 9) checks a block's outer box; FIT-CHECK checks the inside. All seven must pass: (a) **Edges.** Nothing hangs outside its box or stops short of it; block edges sit on the text column. (b) **Rhythm.** Gaps between like items are equal (rows, list items, cells), padding matches on matching sides, and a label never touches its sub-label (4px or more). (c) **Wrapping.** No tag or category wraps when its siblings do not, and no line ends on a single orphaned word in a title or label. (d) **Alignment.** Cells in a row share one vertical alignment, and icons sit the same way in every row. (e) **Text roles.** One color and one size per role inside a component; nothing under 10.5px at 375px. (f) **Interaction.** Headings reached by a link land below the sticky header, tap targets are 40px or more on touch, and only clickable things react to hover. (g) **Overflow.** No clipped content and no sideways scroll. A failure is fixed before presenting; anything left open is listed in the report, never omitted. Measure with the browser (bounding boxes and computed styles), not by eye alone, and look at a screenshot at both widths.

`class Visual extends Content` — covers, diagrams, charts, X cards. Tokens and type: [[Brand]].

## Attributes: cover

Every post gets its own cover. It is also the post's og:image, so every X link card is distinct.

### Default cover template, COVER-TPL v1 (Founder 2026-11-20, every cover)

Every cover starts from this blank template: same canvas, kicker position, title position, domain and lockup, with only the placeholders and the artwork changing per post. Reference image: mot-cover-template-placeholders.png (2400×1260, 2x of 1200×630), attached below.

> Template image: drop mot-cover-template-placeholders.png here.
> 
- **Fixed, never changed:** solid black 1200×630 canvas; blue kicker rule at top-left; [mindoverticks.com](http://mindoverticks.com) at top-right; the lockup at bottom-left exactly as specified under Lockup, fixed.
- **Replace per post:** CATEGORY becomes the post's Site category in capitals (kicker rule above). "Post title / goes here." becomes the short title, 2 to 3 lines: white first line(s), accent line in brand blue #1d9bf0, Inter 800 at 68px, shrunk automatically so no line exceeds 430px.
- **Artwork:** only in the graphic region on the right (about x 486 to 1136 at 1200×630), never under the title block, kicker, domain or lockup.
- **Source of truth:** templates/cover.html in KV (placeholders KICKER, TEXT, SVG; FONT and LOGO filled at render). The PNG is the visual reference; when they differ, the HTML template wins and the PNG is re-rendered.
- **Outside image tools (ChatGPT and others):** they make artwork only, with no text, numbers or logo. The render step composites that artwork into this template, so type and lockup stay pixel-exact; never accept a cover where an outside tool redrew the template.
- **Canvas:** 1200×630, solid black #000000, always. No gridlines of any kind in the background. No generated backplates, plate composites or fades over a plate.
- **Composition:** golden ratio in the usable area, graphic to text about 1.618:1 (61.8% and 38.2%). At 1200×630 with 64px side margins, the 1072px usable width gives about 662px of graphic and 410px of headline. This applies to the two content regions, excluding shared margins; it is not a count of non-black pixels. The illustration fills its region with purposeful scale, never a small floating icon.
- **Top-left:** short blue rule and small uppercase category kicker. The kicker is the post's Site category in capitals (one of the 25 on /categories/, the same value as the post header and Posts row), never the internal Pillar (Founder, 2026-11-12). A wrong kicker on a live cover is fixed by a new cover file with only the kicker replaced; the artwork stays as approved. **Top-right:** [mindoverticks.com](http://mindoverticks.com), tiny.
- **Left:** a 2 to 3 line bold white title, a short version of the post title, optionally with one phrase in the accent color.
- **Bottom-left, required:** the lockup (below).
- **Palette:** blue, red #f4212e, white and optional cover-green #3EEB24 on black, each chosen by meaning: green = good, safe, profitable, protected or correct only; red = bad, loss, risk; blue = normal, neutral, okay, the default; white = text and anything negligible or unremarkable.
- **Cover-green, conditional (Founder update, 2026-11-18):** cover-green **#3EEB24** is **optional**. Use zero green when the article and chosen concept have no genuinely good, safe, profitable, protected or correct element. Never invent a benefit, add a green checkmark, or recolor a neutral focal idea, price level, indicator, statistic or decoration merely to satisfy a quota. If green is meaningful, use exactly #3EEB24 on one element or one small coherent group; no other green, tint or gradient. Blue is the default neutral focus; red conveys risk, loss or harm; green never denotes price direction and candles/bars stay blue up and red down. Never recolor the logo or lockup green. Covers with zero green are valid and should not fail render metrics or editorial QA. Earlier green placements in Cover Design Examples describe historical covers, not a requirement for new ones. In post bodies, green remains a selective semantic accent under Green in post bodies; never use cover-green in site UI.

**Lockup, fixed.** At 1200×630: original icon asset 44px high, aspect preserved; 14px gap; wordmark Inter 800 at 22px; 64px from left, 56px from bottom. Mind and Ticks white, Over brand blue. Wordmark vertically centered on the icon. Scale the whole lockup uniformly by output width / 1200, never in response to the headline, chart, empty space or model output. Render and place it deterministically after generating artwork. Reject any preview with an enlarged or redrawn lockup. Compare with a published cover at equal canvas size before export.

## Methods: concept()

1. Choose the article's central lesson first. The subject-to-title connection must read at a glance and at thumbnail size; change the concept if it needs explaining. Do not rely on tiny labels.
2. Open the [[Image Reference Library]] (Attributes: Image Reference Library, below) and pull 1 to 3 matching entries for theming. Then review recent covers to avoid repetition. No default to a price chart, candlesticks, target and stop diagram, or any single motif. A chart only when it is the clearest concept.
3. Study topic-matched reference images before composing any cover, OG or in-post image, from several public sources: blog artwork, image search, video thumbnails, social images. For accuracy and ideas only; never copy.
4. Pick the approach from the lesson. Approved directions: emotional metaphor; polished flat-vector editorial illustration; directly relevant illustrated trading interface; a recognizable trading subject illustrated well.
5. Render with crisp editorial illustration, confident contours, solid colors, restrained flat facets or offset shadows. One dominant idea with sparse supporting decor. Avoid gradient-heavy shading, glossy or neon rendering, photorealism, glossy 3D, crude shapes, instructional dashboards, extra badges and numerical readouts.
6. When editing an approved cover, keep what was approved and change only what the Founder names.

| Approved reference | What worked | Applies to |
| --- | --- | --- |
| Liquidity v6, order book (Cover Design Examples) | The post's Snapshot B drawn to scale as a price ladder: canceled size as a dashed outline, a 400-share buy eating three ask levels, the unchanged 2¢ spread | Market-structure lessons: draw the book itself |
| Hedging v3, displacement candle (Cover Design Examples) | The post's scenario as a coherent candlestick chart: one long earnings candle through entry, put strike, premium band and floor, levels to scale from the worked example | Technical lessons: draw the real trading subject, not a metaphor |
| Reading Volume, bars without the RVOL badge | Illustrated blue and red bars, dashed reference line, baseline ticks, small activity accents. The bars carry the idea | Technical covers: the topic's recognizable subject, illustrated well. Not a rule requiring bars |
| Bird above a fish | Stillness, patience | Intuitive emotional metaphors; not a universal animal theme |
| Moth and flame | Temptation, danger | Psychological themes |
| Flat-vector journal | Clean contours, clear focal lesson | Preferred flat rendering; do not make unrelated topics look like notebooks |
| Illustrated order panel | Recognizable trading objects, believable interface | Technical lessons |
| Refined slippage | Polish | Not its shading, which later feedback replaced |
| Break of Structure | Natural chart: varied candles and wicks, uneven swings, overlapping ranges, choppy consolidation, breakout and pullback; flat, screen-like, subtle borderless grid | Chart direction only; its oversized logo and wordmark are rejected |

Rejected: generic gradient price and volume charts, trading-floor crowds, trading-terminal scenes, safety strap and caliper (weak relevance), repeated worksheets for position sizing, dripping or glass candles, the support-and-resistance mockups as references. One approval says what worked; it does not approve every detail.

## Methods: coverStudio() — autonomous quality directive (Founder, 2026-11-18)

Goal: covers the Founder rarely needs to revise. Passing the template is the floor, not the bar: a cover must be visually compelling, thoughtfully composed, technically accurate and directly relevant to the article. Founder approvals are examples of good decisions, never templates to copy.

1. **Read:** Brand; this page (cover, concept(), render(), Image Reference Library); Cover Design Examples; Image Provider; Content F1 to F13.
2. **Article:** read the whole post and write its single most important visual idea in one sentence.
3. **Three concepts minimum,** materially different (a different subject or metaphor, not variations of one layout). Compare them on relevance, originality against recent covers and the Library, clarity at card size and educational accuracy. Record all three and why the winner won.
4. **Brief before rendering:** the idea; subject; composition and focal point inside the 61.8% graphic region; palette by meaning, including whether any element genuinely earns green; what is deterministic and what is generated; 1 to 3 Library references; exclusions.
5. **Tools:** generated illustration only through the authorized provider on Image Provider, and only while it is active; otherwise code-drawn flat vector. Charts, data, numbers, labels, typography and the logo are always deterministic. Never improvise or redraw protected branding.
6. **Render** the complete cover from templates/cover.html (runbook render method) and inspect it at 1200×630 and at card size (390px wide).
7. **Two separate reviews** by fresh agents that did not make the cover: a visual-art review and a factual/technical review. Each scores the rubric below; the lower total counts.
8. **Pass** = 90/100 or more and every gate passes. Otherwise refine autonomously within the limits. Never present a first pass, or anything not yet reviewed, as finished.
9. **Limits per cover:** at most 3 refinement rounds after the first full render; generated illustration only through Fal on the approved model in Image Provider, within the per-cover budget recorded there; always inside the Image Provider monthly cap. On cap, quota or outage, stop; no provider switch.
10. **Hold rule:** if no concept passes, hold the cover and report the specific unresolved problem (criterion, cause), the best candidate and its scores. A post cannot ship without a cover, so in the daily run a held cover holds the post (runbook 7: cadence never beats quality).
11. **Record** the shipped cover the same day in the Image Reference Library (concept and the rejected alternatives, brief, prompt, model, references, source file paths, final artwork, both rubric scores, lessons learned), marked as review-approved until the Founder comments, and in the Posts row Release H2.

**Avoid:** repeated compositions (no two consecutive covers share a layout or primary subject), unnecessary green, generic candles, unrelated trading props, floating symbols, weak metaphors, inaccurate technical diagrams, and anything visually impressive but misleading. Color keeps its meaning: never force positive symbolism onto neutral data. Never show a trading concept as predictive or reliable beyond what the article's evidence supports (no arrow "confirming" a pattern the article grades weak). If a rule seems to force a misleading cover, follow the rule, flag the conflict to the Founder and log Escalated.

| Rubric (100) | Points | Pass test |
| --- | --- | --- |
| A. Relevance and single idea | 20 | The article's central lesson reads at a glance, without relying on labels |
| B. Technical and educational accuracy | 20 | **Gate.** Geometry, data and labels match the post; no implied predictive power beyond the evidence |
| C. Visual craft | 20 | Composition, contours, finish and focal hierarchy; no artifacts |
| D. Originality | 10 | Distinct from the last five covers and from Library entries |
| E. Color meaning | 10 | **Gate.** Green only on something genuinely good; red and blue by meaning; candles blue up, red down |
| F. Card-size legibility | 10 | Idea and title read at 390px wide |
| G. Brand and layout | 10 | **Gate.** Lockup exact to spec, kicker, title block, solid black, no gridlines, about 61.8/38.2 |

A failed gate rejects the cover whatever the total.

## Methods: render()

- **Illustration** may be generated, through the provider below.
- **Text, numbers and logo are always deterministic:** typeset by code or design tooling, proofread against the post.
- **Data visuals are deterministic:** charts, candlestick patterns, order books and price series render from verified or explicitly hypothetical data, in code. Never AI-generated.
- **Body images** may be literal and instructional: precise charts, diagrams, tables, screenshots we have the right to use, worked examples. The golden ratio does not apply to them.
- **Accuracy:** no misleading geometry; labeled numbers match the drawing; a chart is coherent, not decorative candles. A visual demonstrates the mechanism and answers a stated reader question.
- **Other assets:** diagrams use a dark background, blue, red and white by meaning, plus selective green on what is good (Green in post bodies), tabular numbers, labeled axes. Save WebP or AVIF with width, height and alt text.

## Attributes: in-post charts (Founder, 2026-11-09)

**Method.** Before drawing any in-post chart or diagram, load the `dataviz` skill and follow its procedure: pick the form from the point the figure makes, then color by meaning, then marks. The MOT body palette (blue #1d9bf0, red #f4212e on figure surface #0b0d10) passes the dataviz validator (checked 2026-11-08); re-run it if a new color is added. Marks: bars at most 24px thick in a chart, up to 36px when a figure has only two or three bars; 4px rounded data end, square at the baseline; hairline solid baseline; each color group labeled directly beside it, with a legend only when direct labels cannot do the job; labels selective; text in white or gray, never in the series color (the colored mark beside it carries the meaning). Render the figure at 390px and look at it before shipping: no label collisions, no horizontal scroll.

**The standard: simple, intuitive, beautiful.** Every in-post graphic meets all of these. (1) One focal point: one mark or group the eye lands on first, made with full color against muted neighbors or with a single large number. (2) Few labels: at most five short text items inside the graphic, usually one large number plus two or three dates or names. No axis scale, gridlines, legend, figure number or site name unless the graphic cannot be read without it. (3) The title is the takeaway in one plain sentence and matches the drawing exactly: a count in the title equals the marks drawn. (4) One short caption line says what each mark is and where the data came from; detail goes in Sources. (5) Bold and calm: rounded shapes, generous space, large Inter 800 numbers in white, secondary words in gray, color by meaning. (6) Variety: no two graphics in a post use the same form. (7) Draw on a 320-wide canvas so type is true size on a phone, nothing under 12px, and look at it at 375px before shipping.

**Approved forms** (reference set: the GameStop guide): a numbered ring for a loop that feeds itself; one column per period with the peak labeled and the phases told apart by brightness; two or three bars on one scale with a number under each; a block of unit squares with the overflow set apart; a short left-to-right sequence of the same object gaining tags; simple horizontal or vertical bars; a "needs vs has" bar with a marker. One point per graphic. Body graphics have no minimum count: include only those that resolve a specific reader question better than prose or an existing table. A text-only body is valid when clearer. Skip redundant or unverifiable diagrams, including those implying hidden orders or motives are known. Set up useful graphics in the text, place them with their explanation and interpret their implication where needed. Cover requirements remain separate. This supersedes the earlier three-to-five-graphics quota (Founder-approved editorial boundaries, 2026-11-10; MOT Editorial Standard, section 1.2).

**Accuracy is absolute.** Every graphic is drawn by code from values in the claim log, to one stated scale, and the build asserts the geometry: lengths, counts and labeled values are checked against the data before the file is written. Real market data comes from one source and is checked against a second on every period shown, and the labeled values also match the primary document. Say whether a price is a close, a high or a low. Never draw a mark for a period with no data: no bars for days the market was closed. Count the rendered marks and confirm they equal any number in the title or text. A graphic that cannot be made exact is not made.

**Forms not to use:** curve or line charts with shaded regions; candlestick charts with price scales, gridlines and legends; floating range bars; charts with several callouts or leader lines; boxes-and-arrows chains with a label on every step; arrowheads or other decoration stuck onto bars; figure-number or site-name header rows; dual axes; dense multi-layer diagrams; grids of stacked label/value cards; tables of probabilities.

## Attributes: Green in post bodies (Founder, 2026-11-08)

The Founder wants green used selectively throughout each post, not only on the cover. Use cover-green #3EEB24 (no other green) on the few elements that are good, safe or profitable for the reader, by the same color meaning as covers. Typical places: the chart mark that shows the good outcome (the strategy that clears breakeven, the protected position), a positive calculator result, Strong grades in the evidence scorecard, the What to keep check marks, a key positive figure. Rules: selective, about 3 to 6 uses in a post, never decorative; never for price direction (candles and up/down bars stay blue up, red down); never for neutral data (that stays blue); never whole paragraphs of green text; always paired with a label or text so meaning is not carried by color alone. Blue stays the dominant accent (Founder, 7:28 PM ET: "now you're not using enough blue"): use it on neutral emphasis throughout the post, such as lead-in phrases in body text (the one-line take was removed 2026-11-09), bold lead-ins of list-like paragraphs, neutral or moderate grades, step numbers, neutral calculator outputs, and box borders; green stays the exception. In charts green is a status color (good), not a series hue: dataviz checks it for contrast, and its CVD separation from red passes (deltaE 19, checked 2026-11-08).

## Attributes: Canva (retired 2026-11-28)

Canva is no longer used ([[Development Stack]]). In-post graphics, infographics, summary cards, Pinterest pins and X images are drawn in code (written with OpenCode) for anything deterministic, with Fal artwork only where an illustration is needed ([[Image Provider]]). Older records that cite Canva design IDs stay as history.

## Attributes: Image Reference Library (Founder, 2026-11-18)

The [[Image Reference Library]] is the shared memory of what MOT visuals look like. Every agent checks it before creating any visual: covers, in-post graphics, X images, Pinterest pins and other graphics. It exists to build ideas fast and keep theming consistent while each piece stays unique.

- **Before you draw.** Filter Approved entries by Format, Topic and Style. Read What works, Remix ideas and Avoid on 1 to 3 entries, and the theme spec in the page body.
- **Borrow the system, not the layout.** Reuse the theming: grid and margins, hierarchy, type treatment, color by meaning, mark style and lockup. Change the form, composition or metaphor so no new piece reads as a copy of an entry. Two consecutive pieces never share the same layout.
- **Rejected entries bind.** Status Rejected records directions the Founder turned down; never repeat them.
- **Log it the same day.** When the Founder approves a visual or gives feedback on one, add or update its entry: upload the final image to the Image property and embed it in the page, fill every property, write the reproducible theme spec in the body, and quote the Founder's feedback. Turned-down directions get their own Rejected entry when they teach something.
- **Rules still win.** An entry never overrides Brand or Content rules (F1 to F13). If an entry conflicts with a rule, follow the rule and flag the conflict to the Founder.

## Invariants

Rules F1 to F13 (images) live on [[Content]] with every other rule ID. The exact render method for covers (font embedding, Browser Rendering calls, render-metrics checks) lives in the develop runbook.

## Children

[[Cover Design Examples]]

[[Image Provider]]

[[Image Reference Library]]
