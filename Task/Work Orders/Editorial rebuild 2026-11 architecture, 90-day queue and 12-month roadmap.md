---
title: "Editorial rebuild 2026-11: architecture, 90-day queue and 12-month roadmap"
type: "Work Orders"
Approval ref: "Founder \"GO AHEAD\" 2026-11-18 10:57 PM ET; directive fec1ade8 Step 5 authorizes implementing the new editorial architecture and a publication inventory in MOT-HQ. Live deployment not authorized."
Assigned to: "MOT"
Audited: false
Cold archive: false
Created: "2026-11-19T00:08"
Last edited: "2026-11-19T20:21"
Last touched by: "MOT"
Notes: "Bulk writes: Posts +270 rows, Series 93 rows updated, KV mot-hq editorial/ mirror. No publishing, no production writes."
Output: "Posts +270 rows; Series 93 rows updated (74 kept/renamed, 19 merged); KV mot-hq editorial/inventory-v1.json and editorial/queue-90d-v1.csv verified. Failures: none."
Reopened: false
Requested by: "Founder"
Risk tier: "Medium"
Status: "In review"
Tests passed: "39"
Tests run: "39"
Type: "Data / Notion"
notion_id: "41d0ab4c572381c4ba9fc73ec1253333"
---

# Editorial rebuild 2026-11: architecture, 90-day queue and 12-month roadmap

## Summary

Implements directive Step 5 (reconcile and rebuild Notion documentation) and Step 6 (publication queue) of the editorial rebuild in MOT-HQ. Source plan files: /home/claude/mot-rebuild/plan (inventory.json, queue_90d.csv, roadmap_m4_`m12.md`, series_`map.md`, legacy_`mapping.md`, validation_output.txt), generated 2026-11-19. Planning and Notion records only: nothing is published and production is untouched.

**Totals**

- Inventory: 1,125 planned articles (hub 74, lesson 671, conclusion 62, discovery 198, reference 120). Year 1 schedules 820; 305 are a Year 2 backlog.
- Architecture: 73 learning paths plus the master hub TE0 across the 25 public categories. Series DB: 93 rows audited; 72 kept, 2 renamed, 19 merged (rows kept as history, not deleted or archived).
- Days 1-90 (2026-11-20 to 2027-02-17): 270 articles at 3 per day (08:00, 13:00, 18:00 ET): hubs 26, lessons 144, discoveries 62, references 38.
- Cumulative milestones: Day 30 = 90, Day 90 = 270, Day 180 = 495, Day 270 = 660, Day 365 = 820 (all on target).
- Writes under this order: 270 Posts rows (Status Idea; TE0-00 In production), 93 Series rows (74 surviving paths, 19 merged rows), KV mirror in mot-hq. Actual results: see Results at the end and the Activity Log.

**Validation: PASS 39/39** (0 warnings, 0 failed; `validate.py`). Covers unique ids, one category per article, prerequisites and related ids exist, no duplicate or near-duplicate titles, one hub per path, path lengths 6-15, max 3 per day, Day 1 08:00 = The Complete Trading Learning Path, every 18:00 slot a discovery or reference, hubs in the 08:00 anchor slot, no prerequisite violations across Days 1-365, every lesson after its hub, milestone counts, rolling-20 mix (Days 1-90: core 63%, discovery 23%, reference 14%), category coverage (Day 30: 16/25; Day 90: every category at least 2; Day 365: every category at least 15), and weekly focus.

**Judgement calls**

- First-month composition is 11 hubs / 44 lessons / 35 independent (directive target about 10/45/35); Day 90 is 26/144/100 (target about 24/146/100). Both within tolerance.
- Day 30 covers 16 of 25 categories (foundations first). Fundamental Analysis, Trading Strategies, Forex, Cryptocurrency, Commodities, Indices, Algorithmic Trading, Trading Tools & Platforms and Brokerages & Exchanges first appear in Days 31-90.
- The legacy Strategy Guides row is renamed to TS3 and takes the Trading Strategies slot; Systematic Strategy Development merges into AL1 (Algorithmic Trading).
- The Trade Settlement, Clearing & Investor Protection row is renamed to RG2 Market Safeguards (no new row created); clearing and T+1 move to BE3.
- Classic Trading Books is assigned Trading Education (TE2); Famous Traders is assigned Market History (MH4, a fourth path there). Learning to Research Financial Markets merges into RS2.
- EA2 Central Banks & Monetary Policy also carries bond and yield-curve basics (there is no fixed-income path).
- ICT (PA3): the 14 existing drafts are held for re-review, not published; the evidence finale publishes last. Market News & Events covers timeless mechanics only, never news.
- Months 4-12 are planned at month level; exact dates are assigned at monthly re-planning and re-ranked on real site performance.
- Notion field mapping (this run): Posts Format = Series part for hubs, lessons and conclusions in a path; Explainer for references; discoveries = History (21), Research breakdown (33) or Myth vs evidence (8) by subject. Priority Launch for Days 1-30, Next for Days 31-90. Series Priority by first hub appearance (Launch 11, Next 15, Later 48). Series Status left unchanged everywhere. Posts Publish date = slot time in ET (-05:00; all 90 days fall before DST on 2027-03-14).
- The 42 pre-rebuild Posts rows are untouched; new rows were checked for title duplicates (none) and slugs avoid every existing slug.

**Open Founder questions**

1. Approve the 73-path architecture (coordinator decision, pending Founder review).
2. FU3 Globex & Global Futures Sessions is kept and absorbs Market Sessions, which conflicts with the Founder's Nov 8 note that the Globex series is obsolete: keep, fold into FU1/MS3, or drop?
3. Approve a Superseded status option on Series for the 19 merged rows (not created: existing options only).
4. Cadence: the current one-post-daily policy conflicts with the 3-per-day queue; the publishing policy change needs separate approval before Day 2.
5. Confirm that the 14 held ICT drafts stay held until PA3 re-review (hub Month 4).
6. Live deployment remains gated on PUBLISH LIVE — DEPLOY THE REBUILT SITE; the retirement of the old Published rows and URLs follows that decision.

## Status flags

LIVE AUTHORIZATION: not given

FOUNDER HOLD: none

## Architecture

73 learning paths plus master hub TE0. Format: code, path, category, lessons (incl. conclusion), hub live, complete; absorbed legacy rows in brackets.

- TE0 The Complete Trading Learning Path (master hub) | Trading Education | 0 | Day 1 | Day 1
- TF1 How Financial Trading Works | Trading Fundamentals | 9 | Day 2 | Month 12 [The Markets]
- TF2 Order Types & Trade Execution | Trading Fundamentals | 11 | Day 4 | Month 7 [Execution Craft]
- TF3 Trading Accounts, Margin & Buying Power | Trading Fundamentals | 11 | Month 5 | Year 2 [Margin Rules & Account Restrictions]
- TA1 Chart Patterns & Classical Technical Analysis | Technical Analysis | 12 | Day 32 | Month 11
- TA2 Technical Indicators: The Complete Guide | Technical Analysis | 14 | Day 31 | Month 4
- TA3 Wyckoff Method | Technical Analysis | 9 | Month 4 | Year 2
- FA1 Reading Financial Statements | Fundamental Analysis | 11 | Day 38 | Year 2
- FA2 Analyzing Companies & Competitive Advantages | Fundamental Analysis | 9 | Month 6 | Year 2
- FA3 Business Valuation & Intrinsic Value | Fundamental Analysis | 10 | Month 9 | Year 2
- TS1 Intraday Trading Strategies | Trading Strategies | 10 | Month 4 | Year 2
- TS2 Swing Trading Strategies | Trading Strategies | 8 | Month 12 | Year 2
- TS3 Strategy Guides: Trend Following, Mean Reversion & Breakouts | Trading Strategies | 8 | Day 50 | Month 11 [Strategy Guides; Systematic Strategy Development(partial)]
- RM1 Position Sizing & Capital Preservation | Risk Management | 11 | Day 3 | Month 11
- RM2 Portfolio Risk & Drawdowns | Risk Management | 9 | Month 11 | Month 12
- RM3 Hedging & Advanced Risk Management | Risk Management | 9 | Month 11 | Year 2 [Hedging, Practically]
- TP1 Cognitive Biases in Trading | Trading Psychology | 11 | Day 9 | Month 8 [Biases in the Chart]
- TP2 Emotions & Decision-Making Under Risk | Trading Psychology | 9 | Month 8 | Year 2
- TP3 Developing Trading Discipline | Trading Psychology | 8 | Day 64 | Month 8
- TE1 Developing a Professional Trading Process | Trading Education | 9 | Month 11 | Year 2 [Execution Craft(partial)]
- TE2 Classic Trading Books | Trading Education | 11 | Month 6 | Year 2
- MS1 Market Microstructure & Order Books | Market Structure | 10 | Day 78 | Month 7 [Market Structure, Explained(partial)]
- MS2 Liquidity, Market Makers & Price Discovery | Market Structure | 10 | Month 7 | Year 2 [Market Structure, Explained(partial)]
- MS3 Exchanges, Auctions & Market Fragmentation | Market Structure | 10 | Month 7 | Year 2 [Market Structure, Explained; Market Sessions(partial)]
- PA1 Candlestick Analysis & Patterns | Price Action | 9 | Day 8 | Month 12
- PA2 Price Structure, Breakouts & Reversals | Price Action | 9 | Day 10 | Month 4
- PA3 Inner Circle Trader (ICT) Concepts | Price Action | 13 | Month 4 | Year 2
- ME1 The Economic Calendar | Market News & Events | 9 | Month 4 | Month 12
- ME2 Earnings Season & Corporate Events | Market News & Events | 9 | Month 6 | Year 2
- ME3 Trading Around Major Market Events | Market News & Events | 9 | Month 11 | Year 2
- EA1 Macroeconomics for Traders | Economic Analysis | 12 | Month 9 | Year 2 [Market Cycles & Seasonality]
- EA2 Central Banks & Monetary Policy | Economic Analysis | 13 | Day 23 | Month 9
- EA3 Inflation, Employment & Economic Indicators | Economic Analysis | 15 | Day 22 | Month 8 [Economic Data Decoded]
- SE1 How the Stock Market Works | Stocks & Equities | 12 | Day 36 | Year 2 [Market Sessions(partial)]
- SE2 ETFs & Equity Market Products | Stocks & Equities | 10 | Month 5 | Year 2
- SE3 Short Selling & Equity Market Mechanics | Stocks & Equities | 9 | Month 8 | Year 2
- FX1 Foreign Exchange Fundamentals | Forex | 9 | Day 45 | Month 9
- FX2 Currency Valuation & Exchange Rates | Forex | 9 | Month 9 | Year 2
- FX3 Forex Carry, Crosses & Global Capital Flows | Forex | 8 | Month 12 | Year 2
- FU1 Futures Contracts from First Principles | Futures | 13 | Day 43 | Month 5 [Derivatives from the Ground Up]
- FU2 Futures Pricing, Spreads & Term Structure | Futures | 9 | Month 5 | Month 5
- FU3 Globex & Global Futures Sessions | Futures | 8 | Month 7 | Year 2 [Market Sessions]
- OP1 Options from First Principles | Options | 14 | Day 15 | Month 5
- OP2 The Options Greeks | Options | 11 | Day 20 | Month 5
- OP3 Options Strategies & Volatility Structures | Options | 13 | Month 5 | Year 2 [The Markets(partial)]
- CR1 Blockchain & Digital Asset Fundamentals | Cryptocurrency | 10 | Month 4 | Month 12
- CR2 Cryptocurrency Market Structure | Cryptocurrency | 10 | Month 7 | Year 2 [The Markets(partial)]
- CR3 Tokenomics & On-Chain Analysis | Cryptocurrency | 8 | Month 9 | Year 2
- CM1 Energy Markets | Commodities | 9 | Month 4 | Year 2 [Commodities, One by One(partial)]
- CM2 Precious & Industrial Metals | Commodities | 9 | Month 9 | Year 2 [Commodities, One by One(partial)]
- CM3 Agricultural Commodities & Seasonality | Commodities | 12 | Month 10 | Year 2 [Commodities, One by One]
- IX1 How Stock Market Indices Work | Indices | 10 | Day 44 | Month 12 [Index Construction & Rebalancing]
- IX2 Index Futures, Arbitrage & Market Breadth | Indices | 9 | Month 10 | Year 2
- AL1 Building Algorithmic Trading Systems | Algorithmic Trading | 9 | Day 53 | Year 2 [Systematic Strategy Development]
- AL2 Backtesting & Strategy Validation | Algorithmic Trading | 11 | Month 6 | Month 12 [Quant Basics for Discretionary Traders(partial); Trading Tools Reviewed(partial)]
- AL3 Quantitative Models & Machine Learning | Algorithmic Trading | 9 | Month 12 | Year 2
- TT1 Market Data & Charting Tools | Trading Tools & Platforms | 9 | Month 4 | Month 7 [Trading Tools Reviewed(partial)]
- TT2 TradingView & Pine Script | Trading Tools & Platforms | 11 | Month 6 | Year 2
- TT3 Trading Journals, Screeners & Analytics Platforms | Trading Tools & Platforms | 8 | Month 8 | Year 2 [Trading Tools Reviewed]
- MH1 The Evolution of Financial Markets | Market History | 12 | Month 11 | Year 2 [Market History]
- MH2 Famous Speculative Bubbles & Market Manias | Market History | 12 | Day 71 | Month 10 [Market History(partial)]
- MH3 Financial Crashes & Panics | Market History | 10 | Month 10 | Year 2 [Market History(partial)]
- MH4 Famous Traders | Market History | 11 | Month 10 | Year 2
- RS1 Probability & Statistics for Traders | Research & Statistics | 12 | Day 57 | Month 6 [Quant Basics for Discretionary Traders]
- RS2 Understanding Financial Research | Research & Statistics | 10 | Month 11 | Year 2 [Learning to Research Financial Markets; Research Desk]
- RS3 Market Anomalies & Empirical Evidence | Research & Statistics | 13 | Month 12 | Year 2 [Market Theories; Research Desk(partial)]
- PF1 Measuring Trading Performance | Trading Performance | 9 | Day 58 | Month 6
- PF2 Expectancy, Distributions & Risk-Adjusted Returns | Trading Performance | 9 | Month 6 | Month 6 [Quant Basics for Discretionary Traders(partial)]
- PF3 Trading Journals & Performance Review | Trading Performance | 8 | Month 8 | Month 12
- BE1 How Brokerages Operate | Brokerages & Exchanges | 7 | Day 37 | Month 12
- BE2 How Stock and Futures Exchanges Operate | Brokerages & Exchanges | 8 | Month 10 | Year 2
- BE3 Clearinghouses, Custody & Settlement | Brokerages & Exchanges | 9 | Month 5 | Year 2 [Trade Settlement, Clearing & Investor Protection(partial); Market Structure, Explained(partial)]
- RG1 US Trading Regulations | Regulations & Market Mechanics | 9 | Month 4 | Year 2
- RG2 Market Safeguards: Circuit Breakers, Halts & Investor Protection | Regulations & Market Mechanics | 8 | Month 6 | Year 2

## Queue Days 1-90

Slots: 08:00 Educational Anchor, 13:00 Knowledge Expansion, 18:00 Discovery or Reference (ET). Each item has a Posts row (Notes start with REBUILD id). Table 1 of 2: Days 1-45.

| Day | Date | Slot | ID | Title | Role | Category | Path | Prerequisites |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2026-11-20 | 08:00 | TE0-00 | The Complete Trading Learning Path | hub | Trading Education | TE0 | - |
| 1 | 2026-11-20 | 13:00 | DSC-001 | Why Bulls and Bears? The Origins of Market Language | discovery | Market History | - | - |
| 1 | 2026-11-20 | 18:00 | REF-001 | Essential Trading Terms: A Starter Glossary | reference | Trading Education | - | - |
| 2 | 2026-11-21 | 08:00 | TF1-00 | How Financial Trading Works: The Complete Introduction | hub | Trading Fundamentals | TF1 | TE0-00 |
| 2 | 2026-11-21 | 13:00 | TF1-01 | Why Financial Markets Exist | lesson | Trading Fundamentals | TF1 | TF1-00 |
| 2 | 2026-11-21 | 18:00 | DSC-002 | The Share That Never Split | discovery | Stocks & Equities | - | - |
| 3 | 2026-11-22 | 08:00 | RM1-00 | Position Sizing and Capital Preservation: The Complete Guide | hub | Risk Management | RM1 | TE0-00 |
| 3 | 2026-11-22 | 13:00 | TF1-02 | Who Trades and Why: The Market Participants | lesson | Trading Fundamentals | TF1 | TF1-00 TF1-01 |
| 3 | 2026-11-22 | 18:00 | DSC-003 | What Large Datasets Say About Day Trader Outcomes | discovery | Research & Statistics | - | - |
| 4 | 2026-11-23 | 08:00 | TF2-00 | Order Types and Trade Execution: The Complete Guide | hub | Trading Fundamentals | TF2 | TE0-00 |
| 4 | 2026-11-23 | 13:00 | RM1-01 | Why Risk Management Comes Before Strategy | lesson | Risk Management | RM1 | RM1-00 |
| 4 | 2026-11-23 | 18:00 | REF-002 | Order Types at a Glance | reference | Trading Fundamentals | - | TF2-00 |
| 5 | 2026-11-24 | 08:00 | TF1-03 | Investing, Trading and Speculating: What Separates Them | lesson | Trading Fundamentals | TF1 | TF1-00 TF1-02 |
| 5 | 2026-11-24 | 13:00 | TF2-01 | Market Orders: Speed at a Price | lesson | Trading Fundamentals | TF2 | TF2-00 |
| 5 | 2026-11-24 | 18:00 | DSC-004 | Doubling Down: Why Martingale Betting Systems Eventually Break | discovery | Risk Management | - | - |
| 6 | 2026-11-25 | 08:00 | RM1-02 | Defining Risk Per Trade: The R Unit | lesson | Risk Management | RM1 | RM1-00 RM1-01 |
| 6 | 2026-11-25 | 13:00 | TF2-02 | Limit Orders: Price at the Cost of Certainty | lesson | Trading Fundamentals | TF2 | TF2-00 TF2-01 |
| 6 | 2026-11-25 | 18:00 | REF-003 | US Market Hours: Stocks, Futures and Options | reference | Trading Fundamentals | - | - |
| 7 | 2026-11-26 | 08:00 | TF1-04 | How a Price Forms: Bids, Offers and Agreement | lesson | Trading Fundamentals | TF1 | TF1-00 TF1-03 |
| 7 | 2026-11-26 | 13:00 | TF2-03 | Stop Orders and Stop-Limit Orders | lesson | Trading Fundamentals | TF2 | TF2-00 TF2-02 |
| 7 | 2026-11-26 | 18:00 | DSC-005 | The Economics of Funded-Trader Evaluations | discovery | Trading Performance | - | - |
| 8 | 2026-11-27 | 08:00 | PA1-00 | Candlestick Charts and Patterns: The Complete Guide | hub | Price Action | PA1 | TE0-00 |
| 8 | 2026-11-27 | 13:00 | TF2-04 | The Spread and Slippage: The Hidden Cost of Every Fill | lesson | Trading Fundamentals | TF2 | TF2-00 TF2-03 |
| 8 | 2026-11-27 | 18:00 | DSC-006 | Dojima: The Osaka Rice Exchange Where Futures Began | discovery | Market History | - | - |
| 9 | 2026-11-28 | 08:00 | TP1-00 | Cognitive Biases in Trading: The Complete Guide | hub | Trading Psychology | TP1 | TE0-00 |
| 9 | 2026-11-28 | 13:00 | PA1-01 | Anatomy of a Candlestick: Open, High, Low and Close | lesson | Price Action | PA1 | PA1-00 |
| 9 | 2026-11-28 | 18:00 | DSC-007 | Can You Tell a Random Chart From a Real One? | discovery | Technical Analysis | - | - |
| 10 | 2026-11-29 | 08:00 | PA2-00 | Price Structure, Breakouts and Reversals: The Complete Guide | hub | Price Action | PA2 | PA1-01 TE0-00 |
| 10 | 2026-11-29 | 13:00 | PA2-01 | Swing Highs and Swing Lows | lesson | Price Action | PA2 | PA2-00 |
| 10 | 2026-11-29 | 18:00 | DSC-008 | Why Prices Cluster at Round Numbers | discovery | Market Structure | - | - |
| 11 | 2026-11-30 | 08:00 | PA1-02 | Timeframes: How One Candle Contains Many | lesson | Price Action | PA1 | PA1-00 PA1-01 |
| 11 | 2026-11-30 | 13:00 | REF-005 | Trading Biases Quick Reference: Signs and Countermeasures | reference | Trading Psychology | - | TP1-00 |
| 11 | 2026-11-30 | 18:00 | DSC-009 | The Hot Hand: A Fallacy That Turned Out Partly Real | discovery | Trading Psychology | - | - |
| 12 | 2026-12-01 | 08:00 | TP1-01 | Two Modes of Thinking: Fast Intuition and Slow Reasoning | lesson | Trading Psychology | TP1 | TP1-00 |
| 12 | 2026-12-01 | 13:00 | PA2-02 | Trend Structure: Higher Highs and Higher Lows | lesson | Price Action | PA2 | PA2-00 PA2-01 |
| 12 | 2026-12-01 | 18:00 | REF-006 | Chart Timeframes and What Each Is For | reference | Technical Analysis | - | - |
| 13 | 2026-12-02 | 08:00 | TP1-02 | Loss Aversion and Prospect Theory | lesson | Trading Psychology | TP1 | TP1-00 TP1-01 |
| 13 | 2026-12-02 | 13:00 | PA1-03 | Single-Candle Patterns: Doji, Hammers and Shooting Stars | lesson | Price Action | PA1 | PA1-00 PA1-02 |
| 13 | 2026-12-02 | 18:00 | REF-004 | Candlestick Patterns Reference | reference | Price Action | - | PA1-03 |
| 14 | 2026-12-03 | 08:00 | TP1-03 | The Disposition Effect | lesson | Trading Psychology | TP1 | TP1-00 TP1-02 |
| 14 | 2026-12-03 | 13:00 | PA1-04 | Engulfing and Harami Patterns | lesson | Price Action | PA1 | PA1-00 PA1-03 |
| 14 | 2026-12-03 | 18:00 | DSC-010 | Willpower as a Battery: An Idea That Failed Replication | discovery | Trading Psychology | - | - |
| 15 | 2026-12-04 | 08:00 | OP1-00 | Options: The Complete Guide From First Principles | hub | Options | OP1 | TE0-00 |
| 15 | 2026-12-04 | 13:00 | RM1-03 | Fixed-Fractional Position Sizing | lesson | Risk Management | RM1 | RM1-00 RM1-02 TF2-03 |
| 15 | 2026-12-04 | 18:00 | DSC-011 | 1973: The Year Modern Options Trading Began | discovery | Market History | - | - |
| 16 | 2026-12-05 | 08:00 | RM1-04 | Stop Placement: Structural, Volatility and Time Stops | lesson | Risk Management | RM1 | RM1-00 RM1-03 |
| 16 | 2026-12-05 | 13:00 | OP1-01 | What an Option Is: A Right Without an Obligation | lesson | Options | OP1 | OP1-00 |
| 16 | 2026-12-05 | 18:00 | REF-007 | Options Terms Glossary | reference | Options | - | OP1-00 |
| 17 | 2026-12-06 | 08:00 | PA1-05 | Three-Candle Patterns: Stars and Soldiers | lesson | Price Action | PA1 | PA1-00 PA1-04 |
| 17 | 2026-12-06 | 13:00 | OP1-02 | Call Options | lesson | Options | OP1 | OP1-00 OP1-01 |
| 17 | 2026-12-06 | 18:00 | DSC-012 | Do 90% of Options Really Expire Worthless? | discovery | Options | - | - |
| 18 | 2026-12-07 | 08:00 | OP1-03 | Put Options | lesson | Options | OP1 | OP1-00 OP1-02 |
| 18 | 2026-12-07 | 13:00 | DSC-014 | Triple Witching: What Actually Happens on Quarterly Expiration Days | discovery | Options | - | - |
| 18 | 2026-12-07 | 18:00 | REF-009 | Options Expiration Rules and Calendar | reference | Options | - | OP1-00 |
| 19 | 2026-12-08 | 08:00 | OP1-04 | Intrinsic Value and Time Value | lesson | Options | OP1 | OP1-00 OP1-03 |
| 19 | 2026-12-08 | 13:00 | OP1-05 | Moneyness: In, At and Out of the Money | lesson | Options | OP1 | OP1-00 OP1-04 |
| 19 | 2026-12-08 | 18:00 | DSC-013 | Do Stocks Pin to Strikes at Expiration? | discovery | Options | - | OP1-05 |
| 20 | 2026-12-09 | 08:00 | OP2-00 | The Options Greeks: The Complete Guide | hub | Options | OP2 | OP1-04 OP1-05 TE0-00 |
| 20 | 2026-12-09 | 13:00 | OP2-01 | Delta: Direction and Hedge Ratio | lesson | Options | OP2 | OP2-00 |
| 20 | 2026-12-09 | 18:00 | REF-008 | The Greeks at a Glance | reference | Options | - | OP2-00 |
| 21 | 2026-12-10 | 08:00 | OP2-02 | Gamma: How Delta Changes | lesson | Options | OP2 | OP2-00 OP2-01 |
| 21 | 2026-12-10 | 13:00 | OP2-03 | Theta: Time Decay | lesson | Options | OP2 | OP2-00 OP2-02 |
| 21 | 2026-12-10 | 18:00 | DSC-015 | What Studies of Retail Options Trading Found | discovery | Research & Statistics | - | - |
| 22 | 2026-12-11 | 08:00 | EA3-00 | Inflation, Employment and Economic Indicators: The Complete Guide | hub | Economic Analysis | EA3 | TE0-00 |
| 22 | 2026-12-11 | 13:00 | OP1-06 | What Determines an Option's Price | lesson | Options | OP1 | OP1-00 OP1-05 |
| 22 | 2026-12-11 | 18:00 | REF-010 | Major US Economic Releases: Schedule Reference | reference | Market News & Events | - | - |
| 23 | 2026-12-12 | 08:00 | EA2-00 | Central Banks and Monetary Policy: The Complete Guide | hub | Economic Analysis | EA2 | TE0-00 |
| 23 | 2026-12-12 | 13:00 | EA3-01 | CPI: How Consumer Inflation Is Measured | lesson | Economic Analysis | EA3 | EA3-00 |
| 23 | 2026-12-12 | 18:00 | DSC-016 | Owners' Equivalent Rent: The Biggest Piece of CPI Nobody Pays | discovery | Economic Analysis | - | EA3-01 |
| 24 | 2026-12-13 | 08:00 | EA3-02 | Core vs Headline Inflation | lesson | Economic Analysis | EA3 | EA3-00 EA3-01 |
| 24 | 2026-12-13 | 13:00 | EA2-01 | What Central Banks Do and Why They Exist | lesson | Economic Analysis | EA2 | EA2-00 |
| 24 | 2026-12-13 | 18:00 | DSC-017 | The Birth-Death Model: Payrolls' Most Misunderstood Adjustment | discovery | Economic Analysis | - | - |
| 25 | 2026-12-14 | 08:00 | OP1-07 | Implied Volatility: The Market's Price of Uncertainty | lesson | Options | OP1 | OP1-00 OP1-06 |
| 25 | 2026-12-14 | 13:00 | DSC-018 | Hedonic Adjustment: What It Is and What It Is Not | discovery | Economic Analysis | - | - |
| 25 | 2026-12-14 | 18:00 | REF-011 | Central Bank Glossary: Policy Terms Decoded | reference | Economic Analysis | - | - |
| 26 | 2026-12-15 | 08:00 | EA2-02 | The Federal Reserve: Structure and Dual Mandate | lesson | Economic Analysis | EA2 | EA2-00 EA2-01 |
| 26 | 2026-12-15 | 13:00 | OP2-04 | Vega: Sensitivity to Implied Volatility | lesson | Options | OP2 | OP2-00 OP2-03 OP1-07 |
| 26 | 2026-12-15 | 18:00 | DSC-019 | The 1951 Accord: How the Fed Won Its Independence | discovery | Market History | - | - |
| 27 | 2026-12-16 | 08:00 | EA3-03 | PCE: The Fed's Preferred Inflation Gauge | lesson | Economic Analysis | EA3 | EA3-00 EA3-02 |
| 27 | 2026-12-16 | 13:00 | EA2-03 | The Policy Rate and How the Fed Sets It | lesson | Economic Analysis | EA2 | EA2-00 EA2-02 |
| 27 | 2026-12-16 | 18:00 | REF-012 | Free Primary Data Sources for Economic Research | reference | Research & Statistics | - | - |
| 28 | 2026-12-17 | 08:00 | OP2-05 | Rho: Sensitivity to Interest Rates | lesson | Options | OP2 | OP2-00 OP2-04 |
| 28 | 2026-12-17 | 13:00 | EA3-04 | PPI: Inflation at the Producer Level | lesson | Economic Analysis | EA3 | EA3-00 EA3-03 |
| 28 | 2026-12-17 | 18:00 | DSC-020 | The Orange Juice Rule: From Film Plot to Federal Law | discovery | Regulations & Market Mechanics | - | - |
| 29 | 2026-12-18 | 08:00 | TP1-04 | Confirmation Bias | lesson | Trading Psychology | TP1 | TP1-00 TP1-03 |
| 29 | 2026-12-18 | 13:00 | TF2-05 | Time in Force: Day, GTC, IOC and FOK | lesson | Trading Fundamentals | TF2 | TF2-00 TF2-04 |
| 29 | 2026-12-18 | 18:00 | DSC-021 | The Golden Cross and Death Cross: How They Have Actually Performed | discovery | Technical Analysis | - | - |
| 30 | 2026-12-19 | 08:00 | PA2-03 | Ranges and Consolidations | lesson | Price Action | PA2 | PA2-00 PA2-02 |
| 30 | 2026-12-19 | 13:00 | REF-013 | Futures Month Codes and Contract Naming | reference | Futures | - | - |
| 30 | 2026-12-19 | 18:00 | DSC-022 | Are Stops Really Hunted? What the Evidence Says | discovery | Market Structure | - | - |
| 31 | 2026-12-20 | 08:00 | TA2-00 | Technical Indicators: The Complete Guide | hub | Technical Analysis | TA2 | TE0-00 |
| 31 | 2026-12-20 | 13:00 | RM1-05 | Risk of Ruin | lesson | Risk Management | RM1 | RM1-00 RM1-04 |
| 31 | 2026-12-20 | 18:00 | DSC-023 | Gann Angles: The History and the Evidence | discovery | Technical Analysis | - | - |
| 32 | 2026-12-21 | 08:00 | TA1-00 | Chart Patterns and Classical Technical Analysis: The Complete Guide | hub | Technical Analysis | TA1 | TE0-00 |
| 32 | 2026-12-21 | 13:00 | TA1-01 | The Premises of Technical Analysis | lesson | Technical Analysis | TA1 | TA1-00 |
| 32 | 2026-12-21 | 18:00 | REF-014 | Technical Indicators at a Glance | reference | Technical Analysis | - | TA2-00 |
| 33 | 2026-12-22 | 08:00 | TA2-01 | How Indicators Are Built: Transforming Price, Volume and Time | lesson | Technical Analysis | TA2 | TA2-00 |
| 33 | 2026-12-22 | 13:00 | TA1-02 | Dow Theory: The Original Market Framework | lesson | Technical Analysis | TA1 | TA1-00 TA1-01 |
| 33 | 2026-12-22 | 18:00 | DSC-024 | The Hindenburg Omen: Anatomy of a Breadth Signal | discovery | Indices | - | - |
| 34 | 2026-12-23 | 08:00 | TA2-02 | Moving Averages: Simple, Exponential and Weighted | lesson | Technical Analysis | TA2 | TA2-00 TA2-01 |
| 34 | 2026-12-23 | 13:00 | TA1-03 | Trendlines and Channels | lesson | Technical Analysis | TA1 | TA1-00 TA1-02 |
| 34 | 2026-12-23 | 18:00 | REF-015 | Chart Patterns Reference | reference | Technical Analysis | - | TA1-00 |
| 35 | 2026-12-24 | 08:00 | TA2-03 | VWAP and Anchored VWAP | lesson | Technical Analysis | TA2 | TA2-00 TA2-02 |
| 35 | 2026-12-24 | 13:00 | TA2-04 | RSI: The Relative Strength Index | lesson | Technical Analysis | TA2 | TA2-00 TA2-03 |
| 35 | 2026-12-24 | 18:00 | DSC-025 | Moving Average Lengths: Why 20, 50 and 200? | discovery | Technical Analysis | - | - |
| 36 | 2026-12-25 | 08:00 | SE1-00 | How the Stock Market Works: The Complete Guide | hub | Stocks & Equities | SE1 | TE0-00 |
| 36 | 2026-12-25 | 13:00 | TA2-05 | MACD | lesson | Technical Analysis | TA2 | TA2-00 TA2-04 |
| 36 | 2026-12-25 | 18:00 | DSC-026 | Benford's Law: The Digit Pattern That Flags Suspicious Numbers | discovery | Fundamental Analysis | - | - |
| 37 | 2026-12-26 | 08:00 | BE1-00 | How Brokerages Operate: The Complete Guide | hub | Brokerages & Exchanges | BE1 | TF1-03 TE0-00 |
| 37 | 2026-12-26 | 13:00 | SE1-01 | What a Share Is: Ownership and Claims | lesson | Stocks & Equities | SE1 | SE1-00 |
| 37 | 2026-12-26 | 18:00 | REF-016 | SEC Filing Types: 10-K, 10-Q, 8-K, S-1, Form 4 and More | reference | Fundamental Analysis | - | - |
| 38 | 2026-12-27 | 08:00 | FA1-00 | Reading Financial Statements: The Complete Guide | hub | Fundamental Analysis | FA1 | SE1-00 TE0-00 |
| 38 | 2026-12-27 | 13:00 | BE1-01 | Broker Types: Full-Service, Discount and Direct-Access | lesson | Brokerages & Exchanges | BE1 | BE1-00 |
| 38 | 2026-12-27 | 18:00 | DSC-027 | How Enron's Accounts Hid the Truth | discovery | Fundamental Analysis | - | FA1-00 |
| 39 | 2026-12-28 | 08:00 | SE1-02 | Listings: How Companies Go Public | lesson | Stocks & Equities | SE1 | SE1-00 SE1-01 |
| 39 | 2026-12-28 | 13:00 | DSC-028 | Most Stocks Lose to Treasury Bills: The Skewness of Stock Returns | discovery | Research & Statistics | - | - |
| 39 | 2026-12-28 | 18:00 | REF-017 | Financial Ratios Reference | reference | Fundamental Analysis | - | FA1-00 |
| 40 | 2026-12-29 | 08:00 | FA1-01 | The Annual Report and 10-K: Where Everything Lives | lesson | Fundamental Analysis | FA1 | FA1-00 |
| 40 | 2026-12-29 | 13:00 | BE1-02 | How Brokers Make Money | lesson | Brokerages & Exchanges | BE1 | BE1-00 BE1-01 |
| 40 | 2026-12-29 | 18:00 | DSC-029 | IPO Returns: The First-Day Pop and the Long-Run Lag | discovery | Stocks & Equities | - | - |
| 41 | 2026-12-30 | 08:00 | FA1-02 | The Income Statement | lesson | Fundamental Analysis | FA1 | FA1-00 FA1-01 |
| 41 | 2026-12-30 | 13:00 | SE1-03 | IPOs: Pricing, Allocation and Lockups | lesson | Stocks & Equities | SE1 | SE1-00 SE1-02 |
| 41 | 2026-12-30 | 18:00 | REF-018 | Ticker Symbols, Share Classes and Exchange Suffixes | reference | Stocks & Equities | - | - |
| 42 | 2026-12-31 | 08:00 | FA1-03 | The Balance Sheet | lesson | Fundamental Analysis | FA1 | FA1-00 FA1-02 |
| 42 | 2026-12-31 | 13:00 | SE1-04 | Market Capitalization and Share Count | lesson | Stocks & Equities | SE1 | SE1-00 SE1-03 |
| 42 | 2026-12-31 | 18:00 | DSC-030 | Pieces of Eight: Why US Stocks Were Priced in Fractions for Two Centuries | discovery | Market History | - | - |
| 43 | 2027-01-01 | 08:00 | FU1-00 | Futures Contracts: The Complete Guide | hub | Futures | FU1 | TE0-00 |
| 43 | 2027-01-01 | 13:00 | TF1-05 | Why Prices Move: Supply, Demand and New Information | lesson | Trading Fundamentals | TF1 | TF1-00 TF1-04 |
| 43 | 2027-01-01 | 18:00 | DSC-031 | How Crude Oil Futures Went Negative | discovery | Commodities | - | FU1-00 |
| 44 | 2027-01-02 | 08:00 | IX1-00 | How Stock Market Indices Work: The Complete Guide | hub | Indices | IX1 | TE0-00 |
| 44 | 2027-01-02 | 13:00 | FU1-01 | What a Derivative Is and Why Derivatives Exist | lesson | Futures | FU1 | FU1-00 |
| 44 | 2027-01-02 | 18:00 | REF-019 | Market Holidays and Early Closes: The Rules | reference | Trading Fundamentals | - | - |
| 45 | 2027-01-03 | 08:00 | FX1-00 | Foreign Exchange: The Complete Guide to the Currency Market | hub | Forex | FX1 | TE0-00 |
| 45 | 2027-01-03 | 13:00 | IX1-01 | What an Index Is and What It Is For | lesson | Indices | IX1 | IX1-00 |
| 45 | 2027-01-03 | 18:00 | DSC-032 | The Day the Swiss Franc Floor Broke | discovery | Forex | - | FX1-00 |

Table 2 of 2: Days 46-90.

| Day | Date | Slot | ID | Title | Role | Category | Path | Prerequisites |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 46 | 2027-01-04 | 08:00 | FU1-02 | Forward Contracts: Custom Agreements and Their Risks | lesson | Futures | FU1 | FU1-00 FU1-01 |
| 46 | 2027-01-04 | 13:00 | FX1-01 | Currency Pairs: Base, Quote and Direction | lesson | Forex | FX1 | FX1-00 |
| 46 | 2027-01-04 | 18:00 | REF-020 | Equity Index Futures Specifications Reference | reference | Futures | - | FU1-00 |
| 47 | 2027-01-05 | 08:00 | IX1-02 | Capitalization Weighting | lesson | Indices | IX1 | IX1-00 IX1-01 |
| 47 | 2027-01-05 | 13:00 | FU1-03 | From Forwards to Futures: Standardization and Clearing | lesson | Futures | FU1 | FU1-00 FU1-02 |
| 47 | 2027-01-05 | 18:00 | DSC-033 | The Onion Ban: The Only Commodity Barred From US Futures | discovery | Commodities | - | - |
| 48 | 2027-01-06 | 08:00 | FX1-02 | Pips, Lots and Quote Conventions | lesson | Forex | FX1 | FX1-00 FX1-01 |
| 48 | 2027-01-06 | 13:00 | IX1-03 | Price Weighting and the Dow | lesson | Indices | IX1 | IX1-00 IX1-02 |
| 48 | 2027-01-06 | 18:00 | REF-021 | Currency Codes and Pair Nicknames | reference | Forex | - | - |
| 49 | 2027-01-07 | 08:00 | FU1-04 | Reading a Contract Specification | lesson | Futures | FU1 | FU1-00 FU1-03 |
| 49 | 2027-01-07 | 13:00 | FX1-03 | Majors, Minors and Exotics | lesson | Forex | FX1 | FX1-00 FX1-02 |
| 49 | 2027-01-07 | 18:00 | DSC-034 | The Index Effect: What Happens When Stocks Join or Leave an Index | discovery | Indices | - | IX1-00 |
| 50 | 2027-01-08 | 08:00 | TS3-00 | Strategy Guides: Trend Following, Mean Reversion and Breakouts | hub | Trading Strategies | TS3 | TA2-00 RM1-00 TE0-00 |
| 50 | 2027-01-08 | 13:00 | TA2-06 | ATR: Measuring Volatility in Price Terms | lesson | Technical Analysis | TA2 | TA2-00 TA2-05 |
| 50 | 2027-01-08 | 18:00 | DSC-035 | Forty-Five Minutes: The Knight Capital Software Failure | discovery | Algorithmic Trading | - | - |
| 51 | 2027-01-09 | 08:00 | TA2-07 | Bollinger Bands | lesson | Technical Analysis | TA2 | TA2-00 TA2-06 |
| 51 | 2027-01-09 | 13:00 | FU1-05 | Tick Size, Tick Value and Profit and Loss | lesson | Futures | FU1 | FU1-00 FU1-04 |
| 51 | 2027-01-09 | 18:00 | REF-022 | Algorithmic Trading Glossary | reference | Algorithmic Trading | - | - |
| 52 | 2027-01-10 | 08:00 | TS3-01 | Anatomy of a Strategy: Edge, Rules, Risk and Costs | lesson | Trading Strategies | TS3 | TS3-00 |
| 52 | 2027-01-10 | 13:00 | TA1-04 | Support and Resistance | lesson | Technical Analysis | TA1 | TA1-00 TA1-03 |
| 52 | 2027-01-10 | 18:00 | DSC-036 | The Quant Quake of August 2007 | discovery | Algorithmic Trading | - | - |
| 53 | 2027-01-11 | 08:00 | AL1-00 | Building Algorithmic Trading Systems: The Complete Guide | hub | Algorithmic Trading | AL1 | TS3-01 TE0-00 |
| 53 | 2027-01-11 | 13:00 | DSC-037 | Why You Will Always Find a Great Backtest | discovery | Research & Statistics | - | - |
| 53 | 2027-01-11 | 18:00 | REF-023 | Strategy Specification Template | reference | Trading Strategies | - | - |
| 54 | 2027-01-12 | 08:00 | AL1-01 | From Idea to Testable Hypothesis | lesson | Algorithmic Trading | AL1 | AL1-00 |
| 54 | 2027-01-12 | 13:00 | SE1-05 | Dividends: Dates, Yields and Payout | lesson | Stocks & Equities | SE1 | SE1-00 SE1-04 |
| 54 | 2027-01-12 | 18:00 | DSC-038 | Volatility Drag: Why Average Returns Overstate Growth | discovery | Research & Statistics | - | - |
| 55 | 2027-01-13 | 08:00 | AL1-02 | Turning Rules Into Code: Signal Logic | lesson | Algorithmic Trading | AL1 | AL1-00 AL1-01 |
| 55 | 2027-01-13 | 13:00 | TS3-02 | Trend Following: Rules, Rationale and Failure Modes | lesson | Trading Strategies | TS3 | TS3-00 TS3-01 |
| 55 | 2027-01-13 | 18:00 | REF-024 | Reading a Backtest Report: Metrics Defined | reference | Trading Tools & Platforms | - | - |
| 56 | 2027-01-14 | 08:00 | AL1-03 | Market Data for Algorithms: Bars, Ticks and Corporate Actions | lesson | Algorithmic Trading | AL1 | AL1-00 AL1-02 |
| 56 | 2027-01-14 | 13:00 | TS3-03 | Mean Reversion: Rules, Rationale and Failure Modes | lesson | Trading Strategies | TS3 | TS3-00 TS3-02 TA2-07 |
| 56 | 2027-01-14 | 18:00 | DSC-039 | The Rebalancing Demon: Profit From Rebalancing a Random Asset | discovery | Research & Statistics | - | - |
| 57 | 2027-01-15 | 08:00 | RS1-00 | Probability and Statistics for Traders: The Complete Guide | hub | Research & Statistics | RS1 | TE0-00 |
| 57 | 2027-01-15 | 13:00 | RM1-06 | Leverage and Position Size | lesson | Risk Management | RM1 | RM1-00 RM1-05 |
| 57 | 2027-01-15 | 18:00 | DSC-040 | The St. Petersburg Paradox: When Expected Value Is Not Enough | discovery | Research & Statistics | - | - |
| 58 | 2027-01-16 | 08:00 | PF1-00 | Measuring Trading Performance: The Complete Guide | hub | Trading Performance | PF1 | RM1-00 TE0-00 |
| 58 | 2027-01-16 | 13:00 | FA1-04 | The Cash Flow Statement | lesson | Fundamental Analysis | FA1 | FA1-00 FA1-03 |
| 58 | 2027-01-16 | 18:00 | REF-025 | Statistics Terms for Traders | reference | Research & Statistics | - | - |
| 59 | 2027-01-17 | 08:00 | PF1-01 | Returns: Simple, Log and Percentage | lesson | Trading Performance | PF1 | PF1-00 |
| 59 | 2027-01-17 | 13:00 | RM1-07 | Daily and Weekly Loss Limits | lesson | Risk Management | RM1 | RM1-00 RM1-06 |
| 59 | 2027-01-17 | 18:00 | DSC-041 | Ensemble vs Time Averages: The Ergodicity Problem | discovery | Research & Statistics | - | - |
| 60 | 2027-01-18 | 08:00 | RS1-01 | Probability: The Language of Uncertainty | lesson | Research & Statistics | RS1 | RS1-00 |
| 60 | 2027-01-18 | 13:00 | PF1-02 | Win Rate and Average Win vs Average Loss | lesson | Trading Performance | PF1 | PF1-00 PF1-01 |
| 60 | 2027-01-18 | 18:00 | REF-026 | Performance Metrics Glossary | reference | Trading Performance | - | - |
| 61 | 2027-01-19 | 08:00 | RS1-02 | Randomness and Streaks | lesson | Research & Statistics | RS1 | RS1-00 RS1-01 |
| 61 | 2027-01-19 | 13:00 | PF1-03 | Profit Factor | lesson | Trading Performance | PF1 | PF1-00 PF1-02 |
| 61 | 2027-01-19 | 18:00 | DSC-042 | Base Rates: Why a 90% Accurate Signal Can Be Mostly Wrong | discovery | Research & Statistics | - | - |
| 62 | 2027-01-20 | 08:00 | RS1-03 | Distributions: Normal, Fat-Tailed and Skewed | lesson | Research & Statistics | RS1 | RS1-00 RS1-02 |
| 62 | 2027-01-20 | 13:00 | PF1-04 | Drawdown Metrics: Depth, Duration and Recovery Time | lesson | Trading Performance | PF1 | PF1-00 PF1-03 |
| 62 | 2027-01-20 | 18:00 | REF-027 | Position Size Formulas Reference | reference | Risk Management | - | RM1-03 |
| 63 | 2027-01-21 | 08:00 | RS1-04 | Mean, Median and Why Averages Mislead | lesson | Research & Statistics | RS1 | RS1-00 RS1-03 |
| 63 | 2027-01-21 | 13:00 | RS1-05 | Variance and Standard Deviation | lesson | Research & Statistics | RS1 | RS1-00 RS1-04 |
| 63 | 2027-01-21 | 18:00 | DSC-043 | Simpson's Paradox in Trading Results | discovery | Research & Statistics | - | - |
| 64 | 2027-01-22 | 08:00 | TP3-00 | Developing Trading Discipline: The Complete Guide | hub | Trading Psychology | TP3 | TP1-00 TE0-00 |
| 64 | 2027-01-22 | 13:00 | TF2-06 | Bracket, OCO and Conditional Orders | lesson | Trading Fundamentals | TF2 | TF2-00 TF2-05 |
| 64 | 2027-01-22 | 18:00 | DSC-044 | What Pilots' Checklists Teach Traders | discovery | Trading Education | - | - |
| 65 | 2027-01-23 | 08:00 | TP1-05 | Overconfidence and Overtrading | lesson | Trading Psychology | TP1 | TP1-00 TP1-04 |
| 65 | 2027-01-23 | 13:00 | EA2-04 | FOMC Meetings: Statements, Minutes and the Dot Plot | lesson | Economic Analysis | EA2 | EA2-00 EA2-03 |
| 65 | 2027-01-23 | 18:00 | REF-028 | Pre-Trade Checklist Template | reference | Trading Education | - | - |
| 66 | 2027-01-24 | 08:00 | OP2-06 | How the Greeks Shift With Time and Moneyness | lesson | Options | OP2 | OP2-00 OP2-05 |
| 66 | 2027-01-24 | 13:00 | TP3-01 | Process vs Outcome: Judging Decisions Correctly | lesson | Trading Psychology | TP3 | TP3-00 |
| 66 | 2027-01-24 | 18:00 | DSC-045 | When Can a Trader Trust Intuition? | discovery | Trading Psychology | - | - |
| 67 | 2027-01-25 | 08:00 | TF2-07 | Partial Fills and Queue Position | lesson | Trading Fundamentals | TF2 | TF2-00 TF2-06 |
| 67 | 2027-01-25 | 13:00 | DSC-046 | What Sleep Loss Does to Risk Decisions | discovery | Trading Psychology | - | - |
| 67 | 2027-01-25 | 18:00 | REF-029 | Execution Errors Catalog: Common Order Mistakes and Fixes | reference | Trading Fundamentals | - | - |
| 68 | 2027-01-26 | 08:00 | OP2-07 | Position Greeks: Adding Up a Portfolio | lesson | Options | OP2 | OP2-00 OP2-06 |
| 68 | 2027-01-26 | 13:00 | EA2-05 | Open Market Operations, Reserves and the Funds Market | lesson | Economic Analysis | EA2 | EA2-00 EA2-04 |
| 68 | 2027-01-26 | 18:00 | DSC-047 | Fat-Finger Errors: Famous Order-Entry Mistakes | discovery | Market Structure | - | - |
| 69 | 2027-01-27 | 08:00 | TP1-06 | Recency Bias | lesson | Trading Psychology | TP1 | TP1-00 TP1-05 |
| 69 | 2027-01-27 | 13:00 | TP3-02 | Rules You Can Follow: Writing Executable Trading Rules | lesson | Trading Psychology | TP3 | TP3-00 TP3-01 |
| 69 | 2027-01-27 | 18:00 | REF-030 | Decision Journal Template | reference | Trading Psychology | - | - |
| 70 | 2027-01-28 | 08:00 | TP3-03 | Precommitment: Deciding Before the Market Opens | lesson | Trading Psychology | TP3 | TP3-00 TP3-02 |
| 70 | 2027-01-28 | 13:00 | TP3-04 | Routines That Stabilize Decisions | lesson | Trading Psychology | TP3 | TP3-00 TP3-03 |
| 70 | 2027-01-28 | 18:00 | DSC-048 | Deliberate Practice: What the 10,000-Hour Rule Got Wrong | discovery | Trading Education | - | - |
| 71 | 2027-01-29 | 08:00 | MH2-00 | Speculative Bubbles and Market Manias: The Complete Guide | hub | Market History | MH2 | TE0-00 |
| 71 | 2027-01-29 | 13:00 | RS1-06 | Sample Size: How Many Trades Are Enough? | lesson | Research & Statistics | RS1 | RS1-00 RS1-05 |
| 71 | 2027-01-29 | 18:00 | DSC-049 | When the NYSE Closed for Four Months: 1914 | discovery | Market History | - | - |
| 72 | 2027-01-30 | 08:00 | PF1-05 | Measuring in R Multiples | lesson | Trading Performance | PF1 | PF1-00 PF1-04 RM1-02 |
| 72 | 2027-01-30 | 13:00 | FX1-04 | Who Trades Currencies and Why | lesson | Forex | FX1 | FX1-00 FX1-03 |
| 72 | 2027-01-30 | 18:00 | REF-031 | Timeline of Major Financial Crises | reference | Market History | - | - |
| 73 | 2027-01-31 | 08:00 | AL1-04 | Execution Algorithms: TWAP, VWAP and Implementation Shortfall | lesson | Algorithmic Trading | AL1 | AL1-00 AL1-03 |
| 73 | 2027-01-31 | 13:00 | RS1-07 | Conditional Probability and Bayes' Rule | lesson | Research & Statistics | RS1 | RS1-00 RS1-06 |
| 73 | 2027-01-31 | 18:00 | DSC-050 | Black Friday 1869: The Gold Corner | discovery | Market History | - | - |
| 74 | 2027-02-01 | 08:00 | MH2-01 | Tulip Mania: The Story and the Revisionist Evidence | lesson | Market History | MH2 | MH2-00 |
| 74 | 2027-02-01 | 13:00 | DSC-051 | The Salad Oil Scandal | discovery | Market History | - | - |
| 74 | 2027-02-01 | 18:00 | REF-032 | Timeline of US Market Structure Milestones | reference | Market History | - | - |
| 75 | 2027-02-02 | 08:00 | PF1-06 | Time-Weighted vs Money-Weighted Returns | lesson | Trading Performance | PF1 | PF1-00 PF1-05 |
| 75 | 2027-02-02 | 13:00 | MH2-02 | The Mississippi Bubble | lesson | Market History | MH2 | MH2-00 |
| 75 | 2027-02-02 | 18:00 | DSC-052 | The Nifty Fifty: One-Decision Stocks | discovery | Market History | - | - |
| 76 | 2027-02-03 | 08:00 | IX1-04 | Equal Weighting and Other Schemes | lesson | Indices | IX1 | IX1-00 IX1-03 |
| 76 | 2027-02-03 | 13:00 | MH2-03 | The South Sea Bubble | lesson | Market History | MH2 | MH2-00 |
| 76 | 2027-02-03 | 18:00 | REF-033 | TradingView Power-User Reference: Shortcuts and Settings | reference | Trading Tools & Platforms | - | - |
| 77 | 2027-02-04 | 08:00 | MH2-04 | Railway Mania | lesson | Market History | MH2 | MH2-00 |
| 77 | 2027-02-04 | 13:00 | MH2-05 | The Roaring Twenties Stock Boom | lesson | Market History | MH2 | MH2-00 |
| 77 | 2027-02-04 | 18:00 | DSC-053 | The Factor Zoo: Hundreds of Discoveries That Do Not Replicate | discovery | Research & Statistics | - | - |
| 78 | 2027-02-05 | 08:00 | MS1-00 | Market Microstructure and Order Books: The Complete Guide | hub | Market Structure | MS1 | TF2-02 TE0-00 |
| 78 | 2027-02-05 | 13:00 | OP1-08 | Reading an Options Chain | lesson | Options | OP1 | OP1-00 OP1-07 |
| 78 | 2027-02-05 | 18:00 | DSC-054 | The Odd-Eighths Mystery: How a Study Exposed Dealer Quoting | discovery | Market Structure | - | - |
| 79 | 2027-02-06 | 08:00 | OP2-08 | Delta Hedging and Gamma Scalping | lesson | Options | OP2 | OP2-00 OP2-07 |
| 79 | 2027-02-06 | 13:00 | FU1-06 | Futures Margin: Performance Bonds, Not Loans | lesson | Futures | FU1 | FU1-00 FU1-05 |
| 79 | 2027-02-06 | 18:00 | DSC-055 | The Race for Microseconds Between Chicago and New York | discovery | Market Structure | - | - |
| 80 | 2027-02-07 | 08:00 | EA3-05 | The Jobs Report: Nonfarm Payrolls | lesson | Economic Analysis | EA3 | EA3-00 EA3-04 |
| 80 | 2027-02-07 | 13:00 | MS1-01 | The Top of the Book: How the Best Bid and Offer Are Set | lesson | Market Structure | MS1 | MS1-00 |
| 80 | 2027-02-07 | 18:00 | REF-034 | Order Book and Microstructure Glossary | reference | Market Structure | - | - |
| 81 | 2027-02-08 | 08:00 | OP1-09 | Exercise, Assignment and Expiration | lesson | Options | OP1 | OP1-00 OP1-08 |
| 81 | 2027-02-08 | 13:00 | BE1-03 | Best Execution Obligations | lesson | Brokerages & Exchanges | BE1 | BE1-00 BE1-02 |
| 81 | 2027-02-08 | 18:00 | DSC-056 | The 38-Mile Coil: How a Speed Bump Changed an Exchange | discovery | Market Structure | - | - |
| 82 | 2027-02-09 | 08:00 | FU1-07 | Daily Settlement and Mark-to-Market | lesson | Futures | FU1 | FU1-00 FU1-06 |
| 82 | 2027-02-09 | 13:00 | OP2-09 | Second-Order Greeks: Vanna, Charm and Vomma | lesson | Options | OP2 | OP2-00 OP2-08 |
| 82 | 2027-02-09 | 18:00 | DSC-057 | Fleeting Quotes: Liquidity That Vanishes | discovery | Market Structure | - | - |
| 83 | 2027-02-10 | 08:00 | MS1-02 | The Limit Order Book: Depth and Levels | lesson | Market Structure | MS1 | MS1-00 MS1-01 |
| 83 | 2027-02-10 | 13:00 | MS1-03 | Matching Engines and Price-Time Priority | lesson | Market Structure | MS1 | MS1-00 MS1-02 |
| 83 | 2027-02-10 | 18:00 | REF-035 | Volatility Measures Reference: Historical, Implied, ATR and VIX | reference | Options | - | - |
| 84 | 2027-02-11 | 08:00 | MS1-04 | Pro-Rata and Other Allocation Methods | lesson | Market Structure | MS1 | MS1-00 MS1-03 |
| 84 | 2027-02-11 | 13:00 | MS1-05 | Tick Sizes and Why They Matter | lesson | Market Structure | MS1 | MS1-00 MS1-04 |
| 84 | 2027-02-11 | 18:00 | DSC-058 | The Treasury Flash Rally of October 2014 | discovery | Market Structure | - | - |
| 85 | 2027-02-12 | 08:00 | PA1-06 | Context: Why the Same Candle Means Different Things | lesson | Price Action | PA1 | PA1-00 PA1-05 |
| 85 | 2027-02-12 | 13:00 | SE1-06 | Stock Splits, Reverse Splits and Spin-Offs | lesson | Stocks & Equities | SE1 | SE1-00 SE1-05 |
| 85 | 2027-02-12 | 18:00 | DSC-059 | Ten Thousand Bitcoins for Two Pizzas | discovery | Cryptocurrency | - | - |
| 86 | 2027-02-13 | 08:00 | TP3-05 | Habit Formation for Traders | lesson | Trading Psychology | TP3 | TP3-00 TP3-04 |
| 86 | 2027-02-13 | 13:00 | MS1-06 | Reading the Tape: Time and Sales | lesson | Market Structure | MS1 | MS1-00 MS1-05 |
| 86 | 2027-02-13 | 18:00 | REF-036 | Crypto Glossary | reference | Cryptocurrency | - | - |
| 87 | 2027-02-14 | 08:00 | RS1-08 | Correlation and Causation | lesson | Research & Statistics | RS1 | RS1-00 RS1-07 |
| 87 | 2027-02-14 | 13:00 | TF1-06 | The Life of a Trade: From Click to Settlement | lesson | Trading Fundamentals | TF1 | TF1-00 TF1-05 |
| 87 | 2027-02-14 | 18:00 | DSC-060 | Breaking Inflation: The Early-1980s Rate Shock | discovery | Market History | - | - |
| 88 | 2027-02-15 | 08:00 | FA1-05 | How the Three Statements Connect | lesson | Fundamental Analysis | FA1 | FA1-00 FA1-04 |
| 88 | 2027-02-15 | 13:00 | REF-037 | Commodity Units and Contract Sizes: Barrels, Bushels and Troy Ounces | reference | Commodities | - | - |
| 88 | 2027-02-15 | 18:00 | DSC-061 | Why Companies Report Earnings Outside Market Hours | discovery | Market News & Events | - | - |
| 89 | 2027-02-16 | 08:00 | TA1-05 | Reversal Patterns: Head and Shoulders, Double Tops and Bottoms | lesson | Technical Analysis | TA1 | TA1-00 TA1-04 |
| 89 | 2027-02-16 | 13:00 | AL1-05 | Pre-Trade Risk Checks and Kill Switches | lesson | Algorithmic Trading | AL1 | AL1-00 AL1-04 |
| 89 | 2027-02-16 | 18:00 | REF-038 | US Trading Rules Quick Reference | reference | Regulations & Market Mechanics | - | - |
| 90 | 2027-02-17 | 08:00 | MH2-06 | Japan's 1980s Asset Bubble | lesson | Market History | MH2 | MH2-00 |
| 90 | 2027-02-17 | 13:00 | PA2-04 | Break of Structure and Change of Character | lesson | Price Action | PA2 | PA2-00 PA2-03 |
| 90 | 2027-02-17 | 18:00 | DSC-062 | Buying Stocks on 10% Margin: Leverage in the 1920s | discovery | Market History | - | - |

## Months 4-12

Month-level plan (30-day blocks from Day 1). Per-month counts and the hubs that launch in each month are below; the full ordered id/title lists (555 articles) are in roadmap_m4_`m12.md` and mirrored in the KV inventory (see Data).

- **Month 4: Trading Methodologies** (2027-02-18 to 2027-03-19): 75 (cumulative 345); hubs 8, lessons 36, conclusions 2, discoveries 18, references 11. Themes: PA2, TA2, PA3, TA3, TS1, TS3, TA1, TS2. Hubs: PA3-00 Smart Money Concepts and ICT: The Complete Guide; TA3-00 The Wyckoff Method: The Complete Guide; TS1-00 Intraday Trading Strategies: The Complete Guide; ME1-00 The Economic Calendar: The Complete Guide; CR1-00 Blockchain and Digital Assets: The Complete Guide; TT1-00 Market Data and Charting Tools: The Complete Guide; RG1-00 US Trading Regulations: The Complete Guide; CM1-00 Energy Markets: The Complete Guide
- **Month 5: Derivatives and Market Mechanics** (2027-03-20 to 2027-04-18): 75 (cumulative 420); hubs 5, lessons 37, conclusions 4, discoveries 18, references 11. Themes: OP1, OP2, OP3, FU2, FU1, MS2, BE3, IX2. Hubs: OP3-00 Options Strategies and Volatility: The Complete Guide; FU2-00 Futures Pricing, Spreads and Term Structure: The Complete Guide; BE3-00 Clearinghouses, Custody and Settlement: The Complete Guide; TF3-00 Trading Accounts, Margin and Buying Power: The Complete Guide; SE2-00 ETFs and Equity Market Products: The Complete Guide
- **Month 6: Quantitative and Statistical Education** (2027-04-19 to 2027-05-18): 75 (cumulative 495); hubs 7, lessons 36, conclusions 3, discoveries 18, references 11. Themes: RS1, PF1, PF2, AL2, TT2, RS2, AL1. Hubs: PF2-00 Expectancy and Risk-Adjusted Returns: The Complete Guide; AL2-00 Backtesting and Strategy Validation: The Complete Guide; TT2-00 TradingView and Pine Script: The Complete Guide; TE2-00 Classic Trading Books: The Essential Library; ME2-00 Earnings Season and Corporate Events: The Complete Guide; RG2-00 Market Safeguards: The Complete Guide; FA2-00 Analyzing Companies and Competitive Advantages: The Complete Guide
- **Month 7: Advanced Market Structure** (2027-05-19 to 2027-06-17): 55 (cumulative 550); hubs 4, lessons 28, conclusions 2, discoveries 13, references 8. Themes: MS1, MS2, TT1, MS3, TF2, BE2, BE1. Hubs: MS2-00 Liquidity, Market Makers and Price Discovery: The Complete Guide; MS3-00 Exchanges, Auctions and Market Fragmentation: The Complete Guide; CR2-00 Crypto Market Structure: The Complete Guide; FU3-00 Globex and the 24-Hour Futures Day: The Complete Guide
- **Month 8: Psychology and Trading Performance** (2027-06-18 to 2027-07-17): 55 (cumulative 605); hubs 4, lessons 27, conclusions 3, discoveries 13, references 8. Themes: TP1, TP3, TP2, PF3, TT3, TE1. Hubs: TP2-00 Emotions and Decision-Making Under Risk: The Complete Guide; PF3-00 Trading Journals and Performance Review: The Complete Guide; TT3-00 Trading Journals, Screeners and Analytics Platforms: The Complete Guide; SE3-00 Short Selling: The Complete Guide
- **Month 9: Global Markets and Macroeconomics** (2027-07-18 to 2027-08-16): 55 (cumulative 660); hubs 5, lessons 27, conclusions 2, discoveries 13, references 8. Themes: EA3, EA2, FX1, FX2, EA1, ME1, CM1, CM2, ME3, FX3, CM3. Hubs: FX2-00 Currency Valuation and Exchange Rates: The Complete Guide; EA1-00 Macroeconomics for Traders: The Complete Guide; FA3-00 Business Valuation and Intrinsic Value: The Complete Guide; CR3-00 Tokenomics and On-Chain Analysis: The Complete Guide; CM2-00 Precious and Industrial Metals: The Complete Guide
- **Month 10: Market History and Original Research** (2027-08-17 to 2027-09-15): 55 (cumulative 715); hubs 5, lessons 28, conclusions 1, discoveries 13, references 8. Themes: MH2, MH3, MH4, TE2, MH1, RS3. Hubs: MH3-00 Financial Crashes and Panics: The Complete Guide; MH4-00 Famous Traders: Methods and Mindsets; CM3-00 Agricultural Commodities and Seasonality: The Complete Guide; IX2-00 Index Futures, Arbitrage and Market Breadth: The Complete Guide; BE2-00 How Stock and Futures Exchanges Operate: The Complete Guide
- **Month 11: Risk and Systematic Analysis** (2027-09-16 to 2027-10-15): 55 (cumulative 770); hubs 6, lessons 25, conclusions 3, discoveries 13, references 8. Themes: RM1, RM2, RM3, TS3, AL2, AL3. Hubs: RM2-00 Portfolio Risk and Drawdowns: The Complete Guide; RM3-00 Hedging and Advanced Risk Management: The Complete Guide; ME3-00 Trading Around Major Market Events: The Complete Guide; MH1-00 The Evolution of Financial Markets: The Complete History; TE1-00 Developing a Professional Trading Process: The Complete Guide; RS2-00 Understanding Financial Research: The Complete Guide
- **Month 12: Library Completion and Improvement** (2027-10-16 to 2027-11-19): 50 (cumulative 820); hubs 4, lessons 20, conclusions 7, discoveries 12, references 7. Themes: all remaining paths (open every unopened path, then finish the shortest). Hubs: RS3-00 Market Anomalies and Empirical Evidence: The Complete Guide; AL3-00 Quantitative Models and Machine Learning: The Complete Guide; FX3-00 Carry, Crosses and Global Capital Flows: The Complete Guide; TS2-00 Swing Trading Strategies: The Complete Guide
- **Year 2 backlog**: 305 articles, planned and unscheduled.

## Data

The full inventory (1,125 article records with category, path position, role, level, prerequisites, learning objective, central question, sources, visual requirements, related ids, risk, priority and target date) is mirrored in Cloudflare KV namespace mot-hq, key editorial/inventory-v1.json. The 90-day queue is at editorial/queue-90d-v1.csv in the same namespace. Notion Posts rows carry the 270 queued items; the Series DB carries the 74 surviving path rows with ordered Parts outlines.

## Results

Completed 2026-11-19 by MOT. Failures: none. No retries were needed.

- **Posts**: 270 rows created. SQL check: 270 rows with Notes "REBUILD ...", 270 distinct slugs, no collision with existing slugs (the 15 older rows with an empty slug are unchanged). TE0-00 is In production with Handoff note "PRODUCING: first article, staged in mot-content-staging"; the other 269 are Idea.
- **Series**: 93 rows updated, Last touched by MOT on all 93. 74 kept or renamed rows carry Site category, Planned parts, Parts outline, Description, Level range and Priority (Launch 11, Next 15, Later 48). 19 merged rows have a Description that starts "MERGED into {target} (editorial rebuild 2026-11-19).", with the old description kept after it, and Handoff note "Superseded by merge; Founder to approve a Superseded status option". Status was not changed, and nothing was deleted or archived.
- **KV mot-hq (non-production)**: editorial/inventory-v1.json (1,125 articles, 1,357,226 bytes, SHA-256 5450bc55...21b5, verified on read-back) and editorial/queue-90d-v1.csv (270 rows, 48,902 bytes, SHA-256 verified on read-back). The upload was staged as 6 temporary keys under editorial/_staging/, which were deleted after verification. No part keys or index key were needed.
- **Activity Log**: 3 entries (Work Order created, Posts bulk write 270, Series bulk write 93).
- **Not touched**: production KV mot-content, Worker mot-footer-xlink, Pages project mindoverticks, routes and DNS. Nothing was published.

**For Founder**

- Approve a "Superseded" status option for Series, then move the 19 merged rows to it. They keep their current Status until then.
- Two merged rows already had Founder handoff notes: Market Sessions (closed 2026-11-08) and Research Desk (Barber & Odean part removed 2026-11-05). Those notes were kept after the new Superseded text, not overwritten.
- LIVE AUTHORIZATION is still not given. No deployment follows from this order.

## Go-live build changes (carry into production at PUBLISH LIVE)

Tested in staging (Worker mot-staging, KV mot-content-staging). Apply on top of whatever mot-footer-xlink version is live at go-live time, with that version recorded as the rollback.

- Worker: baked post data emptied (HIER_DATA posts, recent, featured, search index; HIER_HOME_POSTS); HIER_HOME_MOST_VISITED = the new hub; /posts/ slugs not in index.json return 410 for the 25 retired URLs (url-retirement-plan) and 404 otherwise; links to unpublished slugs stripped; llms.txt post lines filtered.
- Worker: "In this guide" table of contents collapsed by default (no open attribute; hint text is just "N sections"). Founder 2026-11-19.
- KV templates/post.css: RC v2 block (recovery curve with a drag-to-read marker; the post carries a 0.5 KB inline script; replaces REC v3, whose copy stays at mot-content-staging history/templates/rec-v3.css), followed in this order by EQ v1 (running-total chart), the OT block (OT v3 order-types panel, BK v1 quote panel, OB v2 order-book squares figure), PS v1 (code-drawn Psychology illustration, a placeholder pending FLUX.2), SK v2 (skill-building stages table, built to the CMP standard), H2-BULLET v1.1 (8px blue dot before every post H2, green on the Sources H2, none on H3), LIST-WHITE v1.1 (white list bullets and list numbers) and SURFACE-STD v1.1 (--vis-surface #08090c, hover #0d0f13; it must stay the last block in post.css). Staged 2026-11-19 by replacing everything from the REC v3 comment to the end of the file; the pre-change file is at mot-content-staging history/templates/rc-v2-pre.css, and the source of truth for the new tail is staging templates/post.css from the RC v2 comment to the end. Retired from the post and not to be carried over: the four-rungs evidence-ladder figure and the old vertical five-stage SVG. VIS-SPACE v1 block (consistent visual margins and padding; copy at mot-content-staging history/templates/vis-space-v1.css). CMP v2 block (comparison table component with impact meters; copy at mot-content-staging history/templates/cmp-v2.css). TABLE-STD r1, r2 and r3 (table layout and padding; r3: tables of 3 columns or fewer fit the column on phones) LINK-COLOR r1 (in-text links #a9c8e6) TOC-ARROW r1 (chevron on In this guide, down when closed, up when open) and the EPIGRAPH-STD v1 block (opening book quote, Founder standard for every post; it replaces EPIGRAPH r1 to r11, so copy only the consolidated block; source copy at mot-content-staging history/templates/epigraph-std-v1.css; final look: marks, text, rule and body share one left edge; quote 28px max, source 10px; marks matched to cap height; tighter kerning and source spacing), copied in order (opening book quote, blockquote.epi; current style r7: larger light italic line with a white-to-silver-blue gradient, brand-blue hanging opening quote (span.q), source as a fading blue rule then author (span.a, bright) / title (cite, dim), soft fade-up entrance that is off under reduced motion). Post markup: `<p><span class="q">“</span>Quote.<span class="q qc">”</span></p><p class="epi-src"><span class="a">Author</span> <span class="sep">/</span> <cite>Title</cite></p>`. Founder 2026-11-19.
- KV content: 25 old posts copied to history/retired-20261119/ and removed from posts/; index.json rebuilt with the new hub; cover v9 (assets/img/covers/complete-trading-learning-path-v9.webp, staged 2026-11-19 at Founder direction; it replaces cover v2) and the post copied from staging.

## Open follow-ups

- Psychology illustration: replace the code-drawn PS v1 placeholder with FLUX.2 artwork (same concept: storm of red candles outside, calm trader with a written plan inside), under the Image Provider FLUX.2 rules (ledger, cap, no text in the art; PLAN/Entry/Exit/Size added programmatically). Founder 2026-11-19: revisit later; not scheduled.
