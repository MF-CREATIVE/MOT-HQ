---
title: "Revenue"
notion_id: "4070ab4c5723810abb66d859163fbe0c"
---

# Revenue

`class Revenue extends Company` — singleton: how MOT earns and how success is measured. Per-post rules: [[Monetization]].

## Principles

1. **Trust is the asset.** Every revenue decision is tested against one question: would a reader feel used?
2. **Build what we own.** The site, its search rankings and its library are ours; X followers are rented. X builds interest and sends readers to the site when a link genuinely helps (X Post).
3. **Diversify.** After launch, no single stream should exceed half of revenue.
4. **Revenue follows usefulness.** The best-earning pages solve a real problem: tools, honest software comparisons, book breakdowns.

## Funnel

X and search lead to a post, glossary term or tool, then related posts and the next series part (keep reading), then resources, reviews and products. Follow on X is the return channel; RSS serves power users. No newsletter (Founder decision).

## Revenue streams

| Stream | Phase | Notes |
| --- | --- | --- |
| Amazon Associates (books) | Live | Resources page and book breakdowns. Small per sale, builds trust |
| Software and platform affiliates | 3 | Charting, journals, futures platforms, order flow, backtesting. Vetted only; the highest-value affiliate category for us |
| Display ads | 4 | Only once traffic qualifies for a premium network; layouts stay clean |
| Digital products | 4 | Ebooks and courses built from finished series (for example The Greeks), premium templates |
| Membership or community | Later | Forum and member deep dives, only if demand proves out |
| X creator revenue | Opportunistic | Minor; never chase it with engagement bait. Rules to be set in a Decision Log row before any X revenue program is joined |

## Free downloads (no email gate)

Ungated, branded with the site URL. They earn shares, links and return visits:

- **The Pre-Trade Checklist** (one-page PDF)
- **Trading Journal template** (Notion and Google Sheets)
- **Economic Calendar Cheat Sheet:** every major US release, what it measures and its usual timing. Timeless, no forecasts
- **Options Greeks one-page reference**

## Engagement and traffic plays

- Interactive calculators on /tools/ (search traffic and repeat visits)
- Test yourself quizzes at the end of each series
- Home-page economic calendar beside links to each release's evergreen Decoded guide
- Historical fun-fact posts on X (X Post, Style 5), never riding an anniversary for reach
- Myth vs evidence posts (highly shareable)
- Start here reading paths for new, intermediate and options-curious traders
- Series next part links so one read turns into several

## KPIs

**North star: engaged returning readers** (monthly users who come back and have an engaged session, from GA4).

| Area | KPIs | Review |
| --- | --- | --- |
| Content | Posts shipped at the quality threshold; post-publish corrections (target 0) | Weekly |
| Search | Indexed pages, impressions, clicks, CTR, average position | Weekly |
| Site | Sessions, engaged sessions, pages per session, returning readers | Weekly |
| X | Followers, impressions, engagement rate, profile visits, link clicks, site sessions from X | Weekly |
| Revenue | Affiliate clicks, conversion rate, earnings per click, revenue by stream, revenue per 1,000 sessions | Monthly |

Targets are set after a 30-day baseline, then reviewed monthly and logged in the Decision Log. The same weekly data drives the publishing rate (Content, weekly review).

## Attributes: north-star measurement dictionary

Proposed operational definition, pending instrumentation verification and baseline review; not an approved final metric policy or a measured result. The north-star intent above is unchanged.

| Field | Proposed definition or current evidence state |
| --- | --- |
| Metric | Engaged returning readers; count distinct observed users, not sessions or page views |
| Returning | A user with a session after an earlier session on a different America/New_York calendar date; earlier session may precede the reporting month |
| Engaged | The returning session has more than 10 seconds of active engagement or at least two article/tool page views; exclude conversion-only engagement unless the event is separately justified as reader value |
| Window | Calendar month in America/New_York; also show previous complete month. The weekly 28-day review remains a separate diagnostic, not an interchangeable monthly total |
| Formula | Distinct users with at least one qualifying returning engaged session in the window. Optional rate: that count divided by distinct observed users with any session in the same window; show numerator and denominator |
| Intended source | GA4, subject to confirmation of property, event definitions, identity method, reporting timezone and query support. Do not substitute another tool's user count as equivalent |
| Interpretation | Observed browser/device identity is not a count of people. Report consent coverage, retention/lookback limits, identity resets, cross-device gaps, bot/internal exclusions and missing periods |
| Accountable measurement owner | Unknown; confirmation required. Existing growth coordination and independent numerical checks follow Agent and Content; this dictionary assigns no new owner or access |
| Verification | NOT VERIFIED: property access, implementation, source query and test cases not inspected for this documentation change; tooling may exist, but is not confirmed here |
| Baseline and target | Unknown; no numeric target. Establish the existing required 30-day baseline only after confirming coverage, definition and reproducible extraction |
| Evidence record | Property/source ID, query/report link and version, event mapping, timezone, exclusions, coverage, last verified date, verifier, sample checks, baseline interval and value; all currently unknown |

Before adopting the definition, compare it with the actual GA4 engaged-session configuration; label differences rather than silently treating them as equivalent. Validate repeat same-day, repeat different-day, short, long, bot/internal and consent-limited cases. A definition change starts a new version and requires comparable historical recalculation or an explicit series break. No tracking or analytics configuration is authorized by this text.

## Growth operations

Moved here from [[Content]] on 2026-11-08 so the daily production jobs do not read it. Unchanged in substance.

### Experiment contract

Use this compact template in the existing brief or owning record for proposed growth experiments; it does not create database fields or authorize production changes. Keep the review cadence below. Metric definitions live on this page; audience evidence lives under [[Company]].

- Hypothesis: for which reader, what single change should improve which reader benefit, and why? Separate evidence from intuition.
- Scope: channel, artifact/version, accountable owner, decision owner, required authorization and current state (proposed, not running unless execution is evidenced).
- Comparison: control and variant, allocation method, eligible audience, exclusions and exposure unit; hold other major variables stable. Prefer randomized comparison when feasible. For matched observational comparisons, specify matching by topic, level, format, timing and article age; label confounding and avoid causal claims.
- Primary metric: exact formula, numerator/denominator, source and definition version; record instrumentation/coverage verification. Choose one primary outcome and any diagnostic metrics before exposure.
- Trust safeguards: existing accuracy, disclosure, accessibility and ship-rule gates remain binding. Predefine unacceptable misleading promise, complaint, correction or reader-experience deterioration; stop on a material breach regardless of traffic gain.
- Window and evidence: start/end, lag needed for the outcome, minimum comparable exposure/sample and rationale, baseline variability and minimum worthwhile effect. Values remain unknown until data supports them; no universal sample threshold. No repeated early peeking to declare success or selecting the best metric afterward.
- Stop and analysis: safety stop, fixed analysis time, missing-data handling, effect size and uncertainty, channel/segment differences and limitations. Never infer a winner from one post or treat historical before/after differences as randomized evidence.
- Decision and handoff: adopt, reject or inconclusive, with evidence and rationale; who decides, who acts next, and when to recheck. Insufficient coverage or sample means inconclusive, not failure or success. A standing change still follows the existing Decision Log route and release gates.

No experiment is launched by completing this template. Baselines, actual owners, tooling and results stay unknown unless verified. LOVE-BOT may advise on the contract but cannot authorize execution or certify results.

### Review cycle

Research, score, produce, distribute, measure, learn, optimize, on the weekly review with no added meeting.

**Weekly (Monday).** MOT reviews the previous 28 days and sets separate blog and X targets. Report: channel cadence and results, quality, repeat-visit indicators, monetization, usage and forecast, actual topic mix, top and bottom performers, score versus actual for items older than 7 days, first-of-format X posts, and at most 3 proposed adjustments, each changing one variable, as Proposed Decision Log rows. Gauge verifies the numbers. Volume is a constraint to optimize, not the measure of success.

| Metric | Channel | Source |
| --- | --- | --- |
| Impressions per post; engagement rate; profile visits; follower change | X | X Posts, Buffer analytics, X |
| Link clicks, attributable sessions | X to site | X analytics, Cloudflare Web Analytics |
| Page views, unique visitors per post | Blog | Cloudflare Web Analytics |
| Engaged sessions, time, scroll depth where available; internal click-through; returning visitors | Blog | Analytics |
| Organic impressions, clicks, CTR, position | Blog | Search Console, when connected |
| Affiliate clicks, conversions per post | Revenue | Program dashboards |
| Usage per item | Ops | Usage Events |
| Attention score vs result | All | Posts, X Posts |

Record only measured values; otherwise "not instrumented." Evaluate reader value alongside traffic; never optimize for views at the expense of trust. Blog and X have separate calendars, targets and reports. Glossary production never counts toward either. Do not publish merely to fill a slot.

### Policy sources

The growth role re-checks these quarterly and before material changes; live terms win: [AdSense eligibility](https://support.google.com/adsense/answer/9724), [AdSense page readiness](https://support.google.com/adsense/answer/7299563), [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies), [X Authenticity](https://help.x.com/en/rules-and-policies/authenticity), [X Automation](https://help.x.com/en/rules-and-policies/x-automation).

### Ad readiness

Never treat 12 articles, 100 terms or any invented count as an ad-network threshold; AdSense states no minimum post count. Before applying: substantial original content, full navigation, About and contact, privacy and legal pages, ownership verification, clear UX, no policy violations. Keep an Ad Network Eligibility Register: provider, requirements URL, checked date, thresholds, geography, revenue share, status, next review. Never publish thin pages to reach a count.
