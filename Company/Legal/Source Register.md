---
title: "Source Register"
notion_id: "4090ab4c572381e2aadcf1ba4914acf1"
---

# Source Register

`class SourceRegister extends Legal` — the authorities behind MOT's compliance decisions and how they are maintained. A source being authoritative does not prove it applies to MOT. Was: Framework Audit & Resource Register — 2026-10-30. The dated audit narrative is in Pre-refactor Snapshots.

## Standing findings

1. **Legal risk is activity-dependent.** The securities publisher exclusion and CFTC CTA publisher/exemption analysis are fact-specific. Compensation, instrument, content, targeting, frequency, personalization, and actual delivery can change the analysis. A disclaimer does not decide the issue.
2. **Commercial and platform controls need source-level precision.** FTC endorsement disclosures must be unavoidable/clear and close to the endorsement; platform labels do not necessarily replace legal disclosures. X AI reply bots require prior written explicit X approval; the internal no-auto-reply rule is a stricter MOT choice.
3. **Market data rights need a use-case register.** CME's website terms restrict commercial use, extraction, redistribution, text/data mining and AI use without written permission. A widget/embed is not a blanket license to scrape, cache, train on, or redistribute its underlying feed.

## Sources

### Securities, commodities and financial publishing

- SEC, [General Information: Regulation of Investment Advisers](https://www.sec.gov/files/divisions/investment/iaregulation/memoia.htm) — overview of adviser definition, exclusions, and the publisher exclusion's three elements; background guidance, not a substitute for current statute/rules or counsel.
- Supreme Court, [Lowe v. SEC, 472 U.S. 181 (1985)](https://www.govinfo.gov/content/pkg/USREPORTS-472/pdf/USREPORTS-472-181.pdf) — primary judicial authority on impersonal advice and bona fide general/regular circulation.
- SEC, [Securities Law and the Internet](https://www.sec.gov/newsroom/speeches-statements/spch395-securities-law-internet) — historical SEC staff statement applying Lowe to internet publications; use as background, not a current safe-harbor determination.
- eCFR, [17 CFR § 4.14](https://www.ecfr.gov/current/title-17/chapter-I/part-4/section-4.14) — current CTA registration exemptions; confirm exact conditions and applicability.
- eCFR, [17 CFR § 4.41](https://www.ecfr.gov/current/title-17/chapter-I/part-4/section-4.41) — hypothetical performance and advertising requirements; applicability depends on activity and regulatory status.
- NFA, [Compliance Rule 2-29 / Interpretive Notice 9003](https://www.nfa.futures.org/rulebooksql/rules.aspx?RuleiD=9003&Section=9) — conditional member/associate obligations; do not apply as if MOT were an NFA member absent that status.
- CFTC, [Commodity Trading Advisor registration and exemptions](https://www.cftc.gov/IndustryOversight/Intermediaries/CTAs/index.htm) — official CTA overview; pair with statute and current regulations.

### Advertising, affiliates, reviews and sponsorships

- FTC, [Endorsements, Influencers, and Reviews](https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews) — current central guidance hub.
- FTC, [What People Are Asking about the Endorsement Guides](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) — placement and wording examples; “affiliate link” alone may not communicate compensation.
- FTC, [Consumer Reviews and Testimonials Rule Q&A](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) — fake reviews, incentives, insider reviews and disclosure requirements.
- eCFR, [16 CFR Part 255](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255) — Endorsement Guides text.
- eCFR, [16 CFR Part 465](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465) — Consumer Reviews and Testimonials Rule.

### Privacy and security

- Virginia Code, [§ 59.1-576 — Scope and exemptions](https://law.lis.virginia.gov/vacode/title59.1/chapter53/section59.1-576/) — Virginia applicability thresholds and exemptions.
- Virginia Code, [§ 59.1-578 — Controller responsibilities](https://law.lis.virginia.gov/vacodeupdates/title59.1/section59.1-578/) — current transparency, minimization and security duties; confirm effective amendments and related sections.
- FTC, [Protecting Personal Information: A Guide for Business](https://www.ftc.gov/business-guidance/resources/protecting-personal-information-guide-business) — practical data inventory and security guidance.
- CISA, [Secure Our World](https://www.cisa.gov/secure-our-world) — MFA, phishing-resistant practices, software updates and password management.
- NIST, [Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework) — voluntary governance and risk-management reference.

### Market data and research

- CME Group, [Market Data Explanation and Disclaimer](https://www.cmegroup.com/trading/market-data-explanation-disclaimer.html) — public website use is limited; commercial use, extraction, redistribution, caching and AI/data mining require careful rights review.
- CME Group, [Market Data Policy Education Center](https://www.cmegroup.com/market-data/license-data/market-data-policy-education-center.html) — display, non-display, historical, distribution and AI-related licensing pathways.
- SEC, [MIDAS](https://www.sec.gov/data-research/sec-markets-data/midas) — equity-market microstructure research data; check terms, coverage and methodology.
- Cboe, [Market Data](https://www.cboe.com/market_data_services/) — options, volatility and equity market data; product-specific license/terms apply.
- Federal Reserve Bank of St. Louis, [FRED](https://fred.stlouisfed.org/) and [ALFRED](https://alfred.stlouisfed.org/) — macroeconomic series and vintage data; retain series IDs, release dates, units and transformations.
- CFTC, [Commitments of Traders](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm) — positioning data; retain report date, category, market and contract scope.

### Platforms, search and publishing

- X, [Automation Rules](https://help.x.com/en/rules-and-policies/x-automation) — current rules for API automation, unsolicited replies, opt-in, DMs and AI-powered reply bots; AI reply bots require prior written explicit approval.
- YouTube, [Paid promotion disclosure](https://support.google.com/youtube/answer/154235) — creators must flag paid promotions in video details; legal disclosures remain the creator's responsibility.
- Google Search, [Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies) — scaled content abuse includes mass-produced unoriginal pages, regardless of whether AI was used.
- Google Search, [Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article) — recommended article metadata and validation workflow; structured data does not guarantee rich results.
- Google Search, [Search Console](https://search.google.com/search-console/about) — indexing, performance and URL inspection evidence.

### AI, copyright and trademarks

- NIST, [AI RMF Generative AI Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — voluntary lifecycle risk-management reference.
- U.S. Copyright Office, [Copyright and Artificial Intelligence](https://www.copyright.gov/ai/) — official reports and current AI copyright work.
- U.S. Copyright Office, [Part 2: Copyrightability](https://www.copyright.gov/newsnet/2025/1060.html) — human authorship and sufficient expressive contribution; prompts alone do not establish copyright in generated expression.
- USPTO, [Federal Trademark Searching](https://www.uspto.gov/trademarks/search/federal-trademark-searching) — federal database search is one step, not comprehensive clearance.
- USPTO, [Comprehensive Clearance Search](https://www.uspto.gov/trademarks/search/comprehensive-clearance-search-similar-trademarks) — related goods/services, similar marks, common-law and broader search considerations.

## Source maintenance rules

Every source entry used to approve a material claim or policy must record: title, issuing body, canonical URL, source type (law/regulation/court/regulator guidance/platform contract/standard/research), publication/effective date, last checked date, exact passage or section, scope/applicability, and the MOT policy/claim it controls. Store the source record once and link to it; do not copy full policy text into every agent prompt.

A link being present does not prove it was checked. A source match does not mean data were independently reproduced. When a source changes, record the delta and the affected policy and content records.

## Statutory precision addendum — securities and commodity publishers

The source register should distinguish the two statutory publisher provisions from the separate CFTC registration exemption:

- Securities: [15 U.S.C. § 80b-2(a)(11)(D)](https://uscode.house.gov/us/usc/119-121/t15/s80b-2/) — excludes the publisher of a bona fide newspaper, news magazine, or business/financial publication of general and regular circulation from the Investment Advisers Act definition, subject to case law including *Lowe*.
- Commodity trading advisors: [7 U.S.C. § 1a(12)(A)–(C)](https://www.law.cornell.edu/uscode/text/7/1a) — the CTA definition expressly reaches compensated advice through publications/writings/electronic media; subsection (B)(iv) includes a publisher/producer exclusion for print or electronic data of general and regular dissemination, and subsection (C) conditions the exclusions on services being solely incidental to the person's business or profession.
- Separately, [17 CFR § 4.14(a)(9)](https://www.ecfr.gov/current/title-17/chapter-I/part-4/section-4.14) is a registration exemption for certain CTAs that do not direct client accounts or provide advice tailored to particular client positions/circumstances. It is not the statutory publisher exclusion and must not be described as interchangeable with it.

This distinction is a legal issue for counsel to apply to MOT's actual compensation, content, audience, publication regularity, instrument coverage and services.
