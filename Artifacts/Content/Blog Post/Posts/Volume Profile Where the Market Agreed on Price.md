---
title: "Volume Profile: Where the Market Agreed on Price"
type: "Posts"
Affiliate links: true
Categories: "Support & Resistance"
Format: "Explainer"
Handoff note: "X share posted 8:31 AM ET; pinned 8:38 AM ET to Technical Analysis; index requested 12:10 AM ET 2026-11-21"
Last edited: "2026-11-21T00:10"
Level: "Core"
Live URL: "https://mindoverticks.com/posts/volume-profile/"
Meta description: "How a volume profile stacks a session's volume by price, how its point of control and 70% value area are built, and what the evidence says about those levels."
Monetization decision: "Affiliate link included"
Monetization rationale: "Reader need: the auction framework behind value areas, from its practitioner source. Fit: Library Sources row approved to link, Volume & Order Flow topic. Placement: aside after 'Why traders watch these levels', framed as a practitioner framework on time-based Market Profile, not evidence. Disclosure (website text + Amazon Associates statement) in the same aside before the link; rel=sponsored nofollow noopener. Destination verified live 2026-11-17 (title and authors). No tool tip (TradingView tip ran 2026-11-14). Alternatives considered: Trader Dale Volume Profile book (approved, but setup-promotional framing), Aronson Evidence-Based TA (used 2026-11-10). Limits stated in text. Reviewer: independent editing agent, round 1 PASS on method count/disclosure."
Notes: "Founder queue #8 (2026-11-08). Point of control, value area, high/low volume nodes; link Support and Resistance."
Pillar: "Price Action & TA"
Primary category: "Support & Resistance"
Primary keyword: "volume profile"
Priority: "Launch"
Publish date: "2026-11-17"
Quality score: "86"
"Revenue methods (1-3)": "1: Amazon Associates book link, Markets in Profile (Dalton, Dalton, Jones; Wiley 2007), tag mindovertic0e-20"
Search intent: "Learn"
Site category: "Technical Analysis"
Slug: "volume-profile"
Spot-check: false
Statistics used:
  - "[[Published FX support resistance levels vs random levels intraday bounce frequency (Osler 2000)]]"
  - "[[WIG20 reactions to prior session's volume-profile POC (Jóźwicki & Trippner 2025)]]"
Status: "Published"
Takeaway: "A volume profile records where trading happened; whether those levels matter again is barely tested, so treat them as measurements to test against a baseline."
notion_id: "4120ab4c572381b290fae4bc446fe89b"
---

# Volume Profile: Where the Market Agreed on Price

## Brief

- **Working title:** Volume Profile: Where the Market Agreed on Price (slug volume-profile)
- **Pillar / Series + part / Level / Editorial role:** Price Action & TA (internal) / Site category Technical Analysis / no series / Core / Core subject (evaluating methods and evidence)
- **Reader:** a trader who reads candlestick charts and knows what volume is; has seen a volume profile on a platform but not how its levels are computed. Prerequisites stated in line: volume, limit orders, support and resistance (linked).
- **Purpose and promised value:** explain what a volume profile measures, how the POC, value area and nodes are calculated (with a reproducible worked example of the 70% procedure), what the evidence says about whether profile levels matter later, and which settings move the levels.
- **Why this reader wants it (topic gate):** an unresolved question every profile user meets: is the POC a real level or just a busy row? The answer needs the construction plus the evidence, which a full article can carry.
- **Takeaway (one sentence):** A volume profile records where trading happened; whether those levels matter again is barely tested, so treat them as measurements to test against a baseline.
- **Search intent + primary keyword:** Learn; volume profile
- **Angle:** top results describe POC/VA/HVN/LVN and assume they work; we compute the value area step by step, show row-size and session sensitivity, and test the one direct study against Osler's random-level baseline.
- **Page type and central question:** teaching explainer; central question: what does a volume profile actually show, and does it show anything about tomorrow?
- **Progression (adaptive, per Universal Standard):** familiar time-based volume → turn it by price (definition, agreement not aggressor) → Market Profile origin (brief) → one hypothetical profile and its features → value area algorithm by hand → why traders watch levels (auction framework, attributed) → order-book depth mechanism (our reading marked) → evidence with baseline lesson and grades → settings that move the levels → guided application without fooling yourself.
- **Techniques selected:** one continuing hypothetical example (reused for algorithm and row-size sensitivity); mechanism with marked uncertainty; confusion clarified at point of need (volume vs aggressor, past trades vs resting orders, instrument firewall); two body graphics (profile bars; Osler two-bar baseline). Omitted: calculator (not needed), What to keep recap (answer complete), separate Limits section (limits inline).
- **Founder exception for a different overall style:** none.
- **Material distinctions and limits:** framework vs evidence; S&R depth study is not about volume profiles; WIG20 study has no random baseline; profiles from bars are estimates; session and row size choices; ES vs SPY vs SPX datasets; index profiles use tick volume.
- **Market conditions read:** not angled (evergreen).
- **Internal links:** /posts/footprint-chart-order-flow/, /posts/liquidity-spread-depth-volume/, /posts/fibonacci-retracements/, /posts/support-and-resistance/, /posts/globex/; glossary volume, limit-order, futures-contract.
- **Monetization assessment:** 1 method. Amazon book: Markets in Profile (Dalton, Dalton, Jones; Library Sources Approved to link, No Amazon listing unchecked; destination verified live 2026-11-17 via Firecrawl, title and authors match). Placed after the auction-framework section where the reader meets it; framed as a practitioner framework with its limits. No tool tip this time (a TradingView tip ran 2026-11-14). Disclosure and Associates statement adjacent; rel sponsored nofollow noopener.
- **Spot-check:** no (not first of a series or format, not Advanced, no software recommended; not drawn in 1-in-5).

## Sources & claims

| # | Claim or key fact as written | Source: title, publisher, link, accessed | Passage that supports it | Verified |
| --- | --- | --- | --- | --- |
| 1 | A volume profile shows trading activity over a time period at specified price levels | TradingView, Volume profile indicators: basic concepts, [https://www.tradingview.com/wiki/Volume_Profile](https://www.tradingview.com/wiki/Volume_Profile), 2026-11-17 | "an advanced charting indicator that displays trading activity over a specified time period at specified price levels" |  |
| 2 | POC = price level with the highest traded volume for the period | same | "The price level for the time period with the highest traded volume." |  |
| 3 | Value area holds a chosen share of volume; 70% typical, trader's discretion | same | "Typically, this percentage is set to 70%, however, it is up to the trader's discretion." |  |
| 4 | Value area algorithm: start at POC, compare next row above and below, add larger if it does not exceed remaining target, else stop; ties to closer, then above | same | Steps 1 to 9 of the Value Area calculation |  |
| 5 | HVN = peaks in volume; LVN = valleys where volume dropped | same | "peaks in volume at specific price levels"; "valleys where volume dropped significantly" |  |
| 6 | Profiles are calculated from lower-timeframe bars of the same symbol, e.g. 1-minute bars for a daily session | same | "calculated using data from lower timeframes for the same symbol"; daily session loads 1-minute bars |  |
| 7 | Indices, forex and crypto CFDs use tick volume | same | volume type: "tick volume for indices, forex, and crypto CFDs" |  |
| 8 | Session Volume Profile default session "All" combines pre-market, main and post-market; row size set as number of rows or ticks per row | TradingView, Session Volume Profile, [https://www.tradingview.com/support/solutions/43000703072-session-volume-profile/](https://www.tradingview.com/support/solutions/43000703072-session-volume-profile/), 2026-11-17 | "If set to "All" (default), the indicator will consider the pre-market, main trading session and post-market as one session"; Rows Layout options "Number of Rows" or "Ticks Per Row" |  |
| 9 | TPO chart: each block of time (default 30 minutes) gets a letter at each price traded | TradingView, Time Price Opportunity charts explained, [https://in.tradingview.com/support/solutions/43000725590-time-price-opportunity-charts-explained](https://in.tradingview.com/support/solutions/43000725590-time-price-opportunity-charts-explained), 2026-11-17 | "Each letter represents one block of time within a profile"; "the default is 30 minutes"; "A block of one letter appears at each price level where market activity occurred" |  |
| 10 | Steidlmayer joined the CBOT in 1963; publisher credits him with initiating Market Profile while a director | Wiley-VCH, Steidlmayer on Markets, [https://www.wiley-vch.de/en/areas-interest/finance-economics-law/steidlmayer-on-markets-978-0-471-21556-1](https://www.wiley-vch.de/en/areas-interest/finance-economics-law/steidlmayer-on-markets-978-0-471-21556-1), 2026-11-17 | "joined the Chicago Board of Trade in 1963"; "While a director, he was responsible for initiating Market Profile and the Liquidity Data Bank." |  |
| 11 | Market Profile visualizes the market's auction process (publisher description) | Wiley, Markets in Profile, [https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0470039094.html](https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0470039094.html), 2026-11-17 | Description: the Market Profile, a graphic that visualizes the market's ongoing auction process; 2007 |  |
| 12 | Kavajecz and Odders-White: S&R levels coincide with peaks in depth on the limit order book; study covers S&R and moving averages | Kavajecz & Odders-White, Technical Analysis and Liquidity Provision, RFS 17(4) 2004, [https://ideas.repec.org/a/oup/rfinst/v17y2004i4p1043-1071.html](https://ideas.repec.org/a/oup/rfinst/v17y2004i4p1043-1071.html), 2026-11-17 (co-author confirmed at [academicnewsletter.sufe.edu.cn/info/355597](http://academicnewsletter.sufe.edu.cn/info/355597)) | Abstract: "support and resistance levels coincide with peaks in depth on the limit order book"; moving average forecasts reveal information about the relative position of depth |  |
| 13 | Osler: six firms' published levels, three currency pairs, 1996 to 1998; hit within 0.01%; bounce judged 15 minutes later; published 60.8% vs random 56.2%; significant for most firm-currency pairs | Osler, Support for Resistance, FRBNY Economic Policy Review 6(2) 2000, [https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.html](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.html), 2026-11-17 | "bounced off arbitrary support and resistance levels 56.2 percent of the time on average"; "bounced off the published levels 60.8 percent of the time on average (Table 8)"; hit/bounce definitions |  |
| 14 | Jóźwicki & Trippner 2025: WIG20, Jan to Jun 2024, reaction to prior session POC; rebounds 61% of classified cases, consolidation 29%; no random-level comparison; authors say confirm with other methods and test other instruments | Journal of Finance and Financial Law 4(48) 2025, [https://czasopisma.uni.lodz.pl/fipf/article/view/28410](https://czasopisma.uni.lodz.pl/fipf/article/view/28410) (full text PDF /download/28410/27868), 2026-11-17 | Table 1 categories 5 to 7 total 61%, category 3 29%; text: noticeable reaction "took place in 61% of cases"; limitations section |  |
| 15 | Worked example: 185,000 shares; POC $50.40 35,000; VA $50.20 to $50.60 = 129,000 (69.7%); 20-cent rows POC $50.40 to $50.59, offset rows $50.30 to $50.49 | Hypothetical; computed in Python (`calc.py`) | n/a, our arithmetic |  |
| 16 | Book link destination is live: Markets in Profile, Dalton, Dalton, Jones | Amazon product page via tagged link, 2026-11-17 | title and authors read from page |  |

Notes: top results describe POC/VA as support and resistance without a baseline. The 70% is often explained as one standard deviation; no primary source found, so omitted. Osler concerns FX published levels, not volume profiles; text says so. The WIG20 paper's "about 90%" figure is ambiguous in derivation; not used.

## Review

**Lint v6, final (staged/`volume-profile.md`):** `{"pass":true,"fail":[],"warn":["T8: 4 paragraph(s) over 4 sentences: \"The idea has an older, time-based cousin. **Market Profile**...\""],"stats":{"cover":"1200x630","words":2789,"read_minutes_est":12,"h2":8,"em_dashes":0,"links":31,"internal_links":8,"green_uses":2}}`. Editing reviewer judged the T8 paragraphs one idea each; no split needed.

**Fact-check (independent agent, round 1):** REVISE, Accuracy 4. Every number recomputed in its own code (VA $50.20 to $50.60 = 129 of 185 = 69.73%; 20-cent POCs $50.40 to $50.59 and $50.30 to $50.49; WIG20 Table 1 100/163 = 61.3% rebounds, 48/163 = 29.4% consolidation; Osler 60.8 vs 56.2; figure geometry proportional from zero). All 9 external and 8 internal links resolve. Fixes: publisher attribution (Wiley), "borrow" to "share" vocabulary, "exactly" study scope, WIG20 wording (reactions not sessions; further research on other instruments), Figure 2 headline, "later" to "also", "turned the rate back", Fibonacci sentence, and a cover Hypothetical label. Claims 10, 11, 14 Partial; added claims 17 to 27.
**Fact-check round 2 (changed parts):** PASS, **Accuracy 5**. Claims 1 to 27 Yes (11 a minor wording Partial, acceptable). Cover label fix not applied: see Escalated below.

**Editing and compliance (independent agent, round 1):** REVISE. U5 C4 O5 V4 Vis4. Fixes R1 to R11: "simply true" contradiction, "exactly", two E2 "None of..." constructions, roadmap echo of the footprint post, TPO and VAH/VAL spelled out, Figure 1 over five text items, missing in-body reader notice and block order, monetization fields Pending, stale figure render.
**Editing round 2 (changed parts):** PASS. **Usefulness 5, Clarity 5, Originality 5, Voice 5, Visuals 4.** Test 10 PASS. finalQA reviewer items all yes or n/a. Rule scan A to G and H: no hits. **Tier 2.** Optional non-blocking notes not applied: "His publisher" pronoun order; Figure 2 headline states numbers rather than the takeaway.

**MOT Editorial Standard section 13 (editing reviewer, final):**

- Comprehension: yes. Terms defined in line; worked example demonstrates the value-area procedure.
- Continuity: yes. Central question set in the hook; each section follows; adaptive progression, no different overall style.
- Engagement: yes. Opens on the time-versus-price question; payoff is the random-level baseline.
- Technical quality: yes (after R1, R2). Figures and mechanisms accurate; uncertainty and limits shown.
- Presentation: yes. Preview passed at 390 and 1280; figures beside their explanations.
- Overall: yes. Reader gets the promised understanding; calculator and recap omitted as unnecessary.

**Disposition: PASS, Tier 2, 1 revision round.** No human review took place; both reviewers were separate AI agents.

**Escalated:** (1) Content F1 asks for the word Hypothetical on images of hypothetical data; the runbook, cover template and Cover Design Examples carry the Founder's 2026-11-09 rule of no Hypothetical label on covers. Followed the Founder cover rule (alt text, post and reader notice say hypothetical); fact-checker agreed escalation is the right route. (2) Cover green pop is on the POC line and label, following the approved Fibonacci precedent (green on the key level); Visual's color meaning would normally keep a neutral level blue. Flag for MOT.

## Release

- **Staged file:** staged/`volume-profile.md` in mot-content (sha256 27ca582c…, 23,506 chars), header format markdown, published/modified 2026-11-17T08:00:00-05:00, preview_token set. Record: staged/2026-11-17.json.
- **Cover:** assets/img/covers/volume-profile-2026-v1.webp (new file, 1200×630 WebP, 21,400 bytes, sha8 619eb12a). Built from templates/cover.html; Browser Rendering metrics: logo natural width 96, left 64, bottom 574, Inter loaded, kicker blue, one green group (POC line + label). Visual check was a local twin render (Playwright, @fontsource-variable/inter, 44px placeholder logo) at full size and 390px. Artwork drawn in code from the post's hypothetical rows; candles OHLC asserted (wicks cover bodies, each open = prior close).
- **In-post graphics:** two inline SVGs (no image files): Figure 1 hypothetical profile (horizontal bars), Figure 2 Osler two-bar baseline. Built by code with geometry asserts; rendered and viewed at 390px. No Canva used.
- **Preview checks (Browser Rendering, final file):** 390px and 1280px: one H1 with the title, 9 TOC anchor links all resolve, cover and logo load, figures fit (316px / 420px), scrollWidth = viewport (no horizontal page overflow), reader notice renders with no stray class text. No tables in the post.
- **Links:** all external sources opened this run; fact-checker confirmed all 9 external and 8 internal links plus /disclaimer/ and /affiliate-disclosure/ resolve. Amazon destination verified live (title and authors).
- **Producer and reviewers:** produced by the scheduled develop run (Claude); fact-check and editing by two separate fresh AI agents.
- **Residual risk:** WIG20 study figures come from one paper without a baseline (stated in text); Kavajecz/Odders-White data details not read beyond the abstract (post claims only the abstract's finding). Firecrawl credits ran out during review (resets 2026-11-17T23:34Z).
- **Not done:** no publish (8:00 AM deploy job), no X/Pinterest/Buffer, no index.json or posts/ write, Market Statistics rows created for the two cited study statistics (Osler 2000; Jóźwicki & Trippner 2025), Verified at source, reproduction not attempted, Notion claims table Verified column not filled by the writer (reviewer verdicts recorded above).

### Deploy 2026-11-17 (8:00 AM deploy run, Claude scheduled task)

- **Stop checks and gates:** Work Order 40f0ab4c… In progress; staged/2026-11-17.json and staged/`volume-profile.md` present; row Ready, no hold; Review shows PASS from both independent reviewers, Tier 2; post lint v6 on staged file PASS (1 WARN T8, already judged by the editing reviewer); slug not in index.json (23 entries before). Editorial release gate (50 Principles v1.1): visuals finished (two inline SVGs + cover), independent reviews recorded, no open educational gaps recorded. Cover Hypothetical-label conflict left as the develop run escalated it (Founder 2026-11-09 cover rule; alt text and reader notice say hypothetical).
- **Publish (13:11 UTC, 8:11 AM ET):** preview_token removed; published/modified kept at 2026-11-17T08:00:00-05:00; no existing posts/`volume-profile.md` (no history copy needed); index.json copied to index.prev.json (read back identical); PUT posts/`volume-profile.md` (23,464 chars, read back identical, body byte-identical to staged); index.json rebuilt with this header appended, other entries untouched, updated 2026-11-17T13:11:50.629Z (24 entries, read back identical). Purge of zone eadb03ac… for /, /posts/, /index.xml, /sitemap.xml, the post URL and /categories/technical-analysis/: success. No Worker, route, DNS or other post touched.
- **Verify live (Browser Rendering at 375px + WebFetch):** post 200, title, canonical [https://mindoverticks.com/posts/volume-profile/](https://mindoverticks.com/posts/volume-profile/), og:image = this post's cover (200), twitter:card summary_large_image; Filed under Technical Analysis; home "Recent posts" first card is this post; /posts/, /index.xml, /sitemap.xml (lastmod 2026-11-17T08:00:00-05:00) list it; /categories/technical-analysis/ lists it; /tags/volume-profile/, /tags/volume/, /tags/support-and-resistance/, /tags/technical-analysis/ list it; older posts support-and-resistance, globex, options-gamma, expectancy 200; sitemap lists 24 posts, each with its posts/ file in KV (24 keys); all internal links and glossary/legal links 200; 8 of 9 external links loaded (TradingView x3, Wiley-VCH, Wiley, RePEc, NY Fed, Łódź journal); Amazon link not re-fetched (robots-blocked for the fetcher; destination verified by the develop run today); scrollWidth 375 = viewport (no horizontal overflow). Post lint v6 on posts/`volume-profile.md` PASS (token removed; same WARN T8).
- **SEO audit (live):** 1 title 48 chars, unique; meta description 158, unique: PASS. 2 HTTP 200, canonical matches, no meta robots noindex: PASS (X-Robots-Tag header not inspectable through the in-page fetch; page served normally). 3 og:title, og:description, og:image (cover, 200), twitter:card: PASS. 4 JSON-LD Article (headline, image, datePublished/dateModified match header, author and publisher Mind Over Ticks) and BreadcrumbList (3 items) parse: PASS. 5 one H1, H2/H3 in order, TOC present (8 H2): PASS. 6 internal links to 5 distinct live posts (footprint-chart-order-flow, liquidity-spread-depth-volume, fibonacci-retracements, support-and-resistance, globex), all 200; Editorial Policy link present: PASS. 7 cover and related-card images have width, height, alt, WebP, lazy after the cover; body figures are inline SVG: PASS (site-chrome logo has alt="" as on every page, not part of the post file). 8 in sitemap with lastmod and in RSS: PASS. 9 slug short, lowercase, hyphenated: PASS. Fixes made: none. Open items: none.
- **Cleanup:** staged/`volume-profile.md` and staged/2026-11-17.json deleted.

### Social, same run (2026-11-17)

- **X share:** Style 5 (cycle 2026-11-17-B #2; the final 8:10 AM share run had already opened that cycle with Style 1). Text: "Market Profile, the volume profile's time-based cousin, began with a Chicago Board of Trade director: J. Peter Steidlmayer." + canonical URL. X lint PASS 148/150; fact-check and editing (separate fresh AI agents) PASS after 1 revise round. Buffer 6afc5635685aa7614ba3f6ee sent 8:31 AM ET; X [https://x.com/2116649081858650112/status/2122684019020050733](https://x.com/2116649081858650112/status/2122684019020050733). Card not verified after posting (og:image and twitter:card verified before). X Posts row [[Market Profile, the volume profile's time-based cousin, began with a Chicago Board of Trade director J. Peter Steidlmayer]].
- **Pinterest pin:** new image assets/pins/volume-profile.png (1000×1500 PNG, sha8 769bf0b0; cover concept re-laid tall from the post's hypothetical rows; Browser Rendering metrics: logo nw 96, left 53, bottom 1453, Inter loaded, one green group = POC line + label; twin render checked at full size and 390px), served 200 image/png at [https://mindoverticks.com/pins/volume-profile.png](https://mindoverticks.com/pins/volume-profile.png). Board Technical Analysis. Fact-check PASS; visual/brand REVISE (alt text said "holding 70%") then PASS. Buffer 6afc57f6ddb326928b5ccb12 sent 8:38 AM ET; [https://www.pinterest.com/pin/252131279136369703](https://www.pinterest.com/pin/252131279136369703).
- **Escalated (carried from the cover):** green #3EEB24 on the POC line (Visual says a neutral focal idea stays blue) and no "Hypothetical" word on the pin (Content F1 vs the Founder's 2026-11-09 no-label-on-covers rule; the pin is a cover variant). Both reviewers flagged, neither blocked. If the Founder rules against either, the cover and pin need new files.
