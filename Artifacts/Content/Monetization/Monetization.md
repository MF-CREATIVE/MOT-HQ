---
title: "Monetization"
notion_id: "4070ab4c5723815d8501c837ab234dcf"
---

# Monetization

`mixin Monetization for Content` — revenue methods, affiliates, disclosure. Instances: 06 Resources & Affiliates, MOT — Affiliate Partnership Tracker. Strategy: [[Revenue]]. Law: Legal section 4.

## Invariants

**Revenue methods.** Every blog post ships with one, two or three revenue-generating methods, each documented in the post's revenue-decision file before publish. Zero or more than three fails the publish gate. Relevance and trust decide which methods, not whether. Commission rate never overrides relevance, usefulness, accuracy or trust. A high attention score never justifies forced placement.

Methods: Amazon Associates book or resource link; approved software affiliate; practical tool tip; other approved affiliate; approved display ads. Retention items (internal links, a series installment, a free resource, a site tool) are encouraged but never count.

1. **Vetted only.** We have used or tested it and it is good for readers. No signal services, guaranteed courses, or anything selling a dream. The Founder approves every new product and program; a tracker row marked approved is not approval to place it in an article.
2. **Disclose clearly, near the recommendation or link.**
    - Website: "Disclosure: Some links are affiliate links. If you buy through them, MindOverTicks may earn a commission at no additional cost to you." Before or immediately beside it; repeat where separated placements could confuse.
    - X and social: "Ad — I may earn a commission if you buy through this link." In the post, before or with the endorsement. Not "affiliate link" alone, a profile note or a footer.
    - Sponsorships, free products, discounts, referral benefits, employment or other material connections get a plain-language disclosure of the actual relationship.
    - X: turn on the Paid Partnership label for every post with an affiliate link, sponsorship or other paid relationship, in addition to the in-post disclosure. No paid partnerships for financial products or services (loans, investment services, crypto, BNPL) aimed at Australia, the EU or the UK. Re-check X's policy before each new program.
    - Other platforms: use the paid-promotion setting and verify official policy first. Adapt for video, livestream, stories and images so it is hard to miss.
    - The site-wide Affiliate Disclosure page and footer link are supplemental, never a substitute.
3. **Amazon Associates.** Show the Associates statement wherever Amazon links appear. Follow the Operating Agreement; re-check quarterly. No Amazon links in emails, no hardcoded prices, no cloaking.
4. **Links.** Every affiliate link uses rel="sponsored nofollow" and is a real, clickable anchor to a verified destination. An unlinked recommendation fails QA. Exception: rule 6.
5. **Honesty.** Software posts show downsides and alternatives. No fake reviews or testimonials, ever. No untested feature claims, invented experience, guaranteed outcomes or unsupported performance claims.
6. **One record.** Books live in Library Sources: link only when Approved to link is checked and No Amazon listing is unchecked (unchecked means eligible by rule, listing not yet verified). A source not approved to link stays plain text and is not a failure. Software, brokers, data, courses and program terms live in 06. Amazon account status lives in 16 Account Registry.
7. **Applications.** Growth researches programs and drafts applications. The Founder approves and submits, or names the exact signup in an explicit order that a worker runs under MOT.
8. High-risk financial products, broker referrals, securities-related compensation or unclear regulatory treatment follow Legal's escalation gate.

**Presentation.** No recommendation in the hook, forced into the takeaway, or interrupting the explanation; place it at the natural point of need. Normally one primary module. Avoid repeated mentions, shallow tips, promotional hooks, and the same product in consecutive articles unless it is genuinely the best fit in a different context. Secondary disclosures stay readable; never hide affiliate disclosure.

## Methods: decide(post)

1. Identify the reader's real problem and what resource would help.
2. Evaluate approved resources in 06 and approved books in Library Sources: current approval, verified terms, valid destination, defensible benefit.
3. Score for relevance, usefulness, evidence, trust impact, disclosure burden, commercial fit. Prefer reader benefit over commission.
4. Select one to three methods; extras only when each serves a distinct need and the article does not feel commercial.
5. If affiliate fit is weak, use an approved non-affiliate method. Never force a product; never a zero-method post.

**Tool tip.** A numbered, step-by-step how-to for one specific function, with exact settings: for example TradingView Long/Short Position tools with account size, risk %, entry, stop and target, and how to draw them. Explain who benefits, limits and a free or manual alternative. Never vague promo. Soft cadence: at most 2 tips per post, on roughly 1 in 3 posts. A tip counts as one method.

**Examples, not categories:** a history article may recommend a book; psychology a journal or research resource; a workflow article a tested software tip.

**Revenue-decision file.** Per method: disposition; resource and program ID; why it fits; placement; whether a tip is included; alternatives and limits; destination verified date; disclosure text and location; rel confirmation; reviewer and result. Each affiliate method carries its own disclosure; Amazon also carries the Associates statement.

## Methods: review(software)

1. What it is, in one sentence
2. Who it is for, and who it is not for
3. What it does well (specific, tested)
4. Where it falls short
5. Pricing: link the official page with the date checked; no hardcoded prices
6. Alternatives: at least two, including a free option if one exists
7. Our verdict
8. Disclosure line

## Attributes: programs

- Amazon Associates: live posts use tag mindovertic0e-20; never use the older mindovertic0a-20. Account status lives in 16 Account Registry.
- No approved display-ad program is live, so in practice a post needs an approved book, affiliate or tip to meet the 1 to 3 rule.
- TradingView Partner Program: held pending Founder and counsel review. Whether free widgets may run on a monetized site is unresolved (Legal; Decision Log). Never put referral links in widget attribution or HTML.

## Instances

[[06 Resources & Affiliates]]

[[MOT — Affiliate Partnership Tracker]]
