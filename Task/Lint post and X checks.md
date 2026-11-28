---
title: "Lint: post and X checks"
notion_id: "4120ab4c57238169ae44e19c5ce6aeee"
---

# Lint: post and X checks

> **Cutover 2026-11-28.** Notion is retired. Every Notion read or write in this runbook now means the matching note or folder in this repo (`AGENTS.md`, Notion → vault translation), committed to GitHub. Images and video: Fal only. Code: OpenCode only.

## BLOG-BOT quality-gate alignment — 2026-11-15

[[MOT Universal Article Writing Standard — 50 Principles v1.1]] is the governing editorial source for BLOG-BOT articles. Preserve existing deterministic post lint checks, but evaluate newer expressive style and educational roadmaps under the independent editorial review rather than blindly rejecting them as slop. An educational roadmap does not require the literal phrase 'in this article'; avoid generic filler and preserve the production system's existing parser and metadata conventions. Add manual review checks for meaningful marginal value of each section; completed and accurate visuals (not merely briefs); real distinction between independent source/fact checks and literary/teaching review; and bounded evidence claims about reader analytics. Do not change lint code in this documentation-only update without running regression tests against current post files.

`tool` for the daily jobs. Deterministic checks a script can do, so reviewers spend their attention on judgment, not counting. A lint PASS is required but is never a ship decision: the two independent reviews still decide ([[Content]], Ship gate). Any lint FAIL is fixed before review. WARN items go to the editing reviewer to judge.

Change a check only through the HQ Change Log, and bump the version in the first comment line. Rule IDs match Content.

## Post lint (blog)

Run inside `mcp__cloudflare__execute` after writing `staged/<slug>.md`: copy the code below exactly, set `KEYS` to `["staged/<slug>.md"]`, and record the JSON result in the row's Review section. It reads the staged file and cover straight from KV, so nothing passes through the conversation. Tested 2026-11-08 on the live expectancy, options-theta and options-delta posts (all PASS).

Checks: header fields and formats (title 60, description 140 to 160, one-sentence dek, 3 to 5 tags, exact site Category in the pillar field (v6, Founder 2026-11-12), level, ISO time, preview_token), slug matches file, cover exists and is 1200×630 WebP, read time vs word count, Sources section, E1, E2 (em dashes, "not X but Y"), E7, E9, the Brand Never-write list, emoji, paragraphs over 4 sentences (warn), plain-text URLs, internal link count (warn), Amazon tag, rel, Amazon statement and disclosure, alt text, green uses in the body (warn over 8), cashtags, B4, B10 (warn), D2, D3.

Not checked here (reviewer or other step): whether claims are true, whether material limits need explanation or are already clear inline, whether a separate limits section or closing implication adds value (ES 1.2), revenue method count and fit, link status codes (deploy verify), 375px overflow (preview step), cover lockup position and conditional semantic green-use check (render metrics step); a zero-green cover passes.

```jsx
async () => {
  // MOT post lint v6 (2026-11-12, Founder: the header "pillar" field now holds the site Category, one of the 25 on /categories/; it is the cover kicker and card label. v5 2026-11-10: material limits are a reviewer judgment; no mandatory Limits or What to keep section, per ES 1.1-1.2; v4: paragraph length WARN; v3: Terms box removed). Set KEYS to the file(s) to check, e.g. "staged/<slug>.md" or "posts/<slug>.md".
  const KEYS = ["staged/<slug>.md"];
  const ACCT = "2e20daef9e755e01542c710478b88f73", NS = "316851d8299e460cac1ddf8030fa5288";
  const base = `/accounts/${ACCT}/storage/kv/namespaces/${NS}`;
  const lint = async (KEY) => {
  const fail = [], warn = [], stats = {};
  const F = (id, msg) => fail.push(`${id}: ${msg}`), W = (id, msg) => warn.push(`${id}: ${msg}`);

  let raw = await cloudflare.request({ method: "GET", path: `${base}/values/${encodeURIComponent(KEY)}` });
  if (raw instanceof Uint8Array) raw = new TextDecoder().decode(raw);
  if (typeof raw !== "string") raw = JSON.stringify(raw);

  // Header
  const m = raw.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if (!m) return { pass: false, fail: ["H0: no header block"], warn, stats };
  const h = {};
  for (const line of m[1].split("\n")) {
    const i = line.indexOf(":"); if (i < 0) continue;
    const k = line.slice(0, i).trim(), v = line.slice(i + 1).trim();
    try { h[k] = JSON.parse(v); } catch { F("H1", `header field ${k} is not JSON`); h[k] = v; }
  }
  const body = m[2];
  const CATEGORIES = ["Trading Fundamentals","Technical Analysis","Fundamental Analysis","Trading Strategies","Risk Management","Trading Psychology","Market Structure","Price Action","Market News & Events","Economic Analysis","Stocks & Equities","Forex","Futures","Options","Cryptocurrency","Commodities","Indices","Algorithmic Trading","Trading Tools & Platforms","Trading Education","Market History","Research & Statistics","Trading Performance","Brokerages & Exchanges","Regulations & Market Mechanics"];
  for (const k of ["title","slug","tags","description","dek","pillar","level","published","read_minutes","cover","cover_alt","format"]) if (h[k] === undefined || h[k] === "") F("H2", `missing ${k}`);
  if (h.title && h.title.length > 60) F("H3", `title ${h.title.length} chars (max 60)`);
  if (h.description && (h.description.length < 140 || h.description.length > 160)) F("H4", `description ${h.description.length} chars (140-160)`);
  if (h.dek && (h.dek.replace(/\d\.\d/g, "").match(/[.!?](\s|$)/g) || []).length > 1) F("H5", "dek is more than one sentence");
  if (!Array.isArray(h.tags) || h.tags.length < 3 || h.tags.length > 5) F("H6", "tags must be a list of 3 to 5");
  if (h.pillar && !CATEGORIES.includes(h.pillar)) F("H7", `pillar "${h.pillar}" is not one of the 25 site Categories`);
  if (h.level && !["Basics","Core","Advanced"].includes(h.level)) F("H8", `level "${h.level}" invalid`);
  if (h.format !== "markdown") F("H9", `format is "${h.format}", must be markdown`);
  if (h.published && !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[-+]\d\d:\d\d$/.test(h.published)) F("H10", "published needs ISO time with offset");
  if (KEY.startsWith("staged/") && !(h.preview_token && h.preview_token.length >= 20)) F("H11", "staged file needs preview_token of 20+ chars");
  if (KEY.startsWith("posts/") && h.preview_token) F("H11", "published file still has preview_token");
  if (h.slug && !KEY.endsWith(`/${h.slug}.md`)) F("H12", "slug does not match file name");

  // Cover: exists, WebP, 1200x630
  if (h.cover) {
    const p = "assets" + h.cover.split("?")[0];
    try {
      let b = await cloudflare.request({ method: "GET", path: `${base}/values/${encodeURIComponent(p)}` });
      if (!(b instanceof Uint8Array)) b = new Uint8Array(b);
      const s = String.fromCharCode(...b.slice(0, 16));
      let w = 0, ht = 0;
      if (s.startsWith("RIFF") && s.slice(8, 12) === "WEBP") {
        const t = s.slice(12, 16);
        if (t === "VP8X") { w = 1 + (b[24] | b[25] << 8 | b[26] << 16); ht = 1 + (b[27] | b[28] << 8 | b[29] << 16); }
        else if (t === "VP8 ") { w = (b[26] | b[27] << 8) & 0x3fff; ht = (b[28] | b[29] << 8) & 0x3fff; }
        else if (t === "VP8L") { const v = b[21] | b[22] << 8 | b[23] << 16 | b[24] << 24; w = (v & 0x3fff) + 1; ht = ((v >> 14) & 0x3fff) + 1; }
        if (w !== 1200 || ht !== 630) F("V1", `cover is ${w}x${ht}, must be 1200x630`);
      } else W("V2", "cover is not WebP; size not checked");
      stats.cover = `${w}x${ht}`;
    } catch (e) { F("V0", `cover ${p} not readable in KV`); }
  }

  // Body text without :::html blocks for prose checks
  const prose = body.replace(/^:::html[\s\S]*?^:::\s*$/gm, "").replace(/`{3}[\s\S]*?`{3}/g, "");
  const text = prose.replace(/<[^>]+>/g, " ");
  const words = (body.replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<style[\s\S]*?<\/style>/g, " ").replace(/<[^>]+>/g, " ").match(/[A-Za-z0-9][\w'’.-]*/g) || []).length;
  stats.words = words; stats.read_minutes_est = Math.round(words / 230);
  if (h.read_minutes && Math.abs(h.read_minutes - words / 230) > Math.max(2, 0.2 * words / 230)) W("H13", `read_minutes ${h.read_minutes} vs about ${stats.read_minutes_est} from word count`);

  const h2 = [...body.matchAll(/^##\s+(.+?)\s*$/gm)].map(x => x[1]);
  stats.h2 = h2.length;
  const ids = h2.map(t => (t.match(/\{#([\w-]+)\}/) || [])[1]).filter(Boolean);
  if (new Set(ids).size !== ids.length) F("S1", "duplicate heading ids");
  const has = re => h2.some(t => re.test(t));
  if (!has(/^Sources/i)) F("S2", "no Sources section");
  // Material limits, inline treatment and any need for a separate section are reviewer checks (Content test 7; ES 1.2).
  // What to keep is optional; do not warn merely because a recap is absent.
  if (h2.some(t => /^conclusion\b/i.test(t))) F("E1", "Conclusion section");
  if (/(^|[.!?]\s+)in this (article|post|guide),? (we|you|I)\b/im.test(text)) F("E1", '"In this article we..." intro');
  if (/whether you.re a beginner or (a )?(pro|expert)/i.test(text)) F("E2", '"whether you\'re a beginner or a pro"');
  const notX = (text.match(/\bit.s not [^.]{1,40}, it.s\b|\bnot just [^.]{1,40} but\b/gi) || []); if (notX.length) W("E2", `"not X, it's Y" pattern x${notX.length}`);
  const em = (body.match(/—/g) || []).length; stats.em_dashes = em; if (em > 2) F("E2", `${em} em dashes (max 2)`);
  if (/\b(newsletter|subscribe|sign up for|join (our|the) community|comment below|leave a comment)\b/i.test(text)) F("E7", "newsletter, subscribe, community or comment CTA");
  if (!/@MOT_HQ/.test(body)) W("E7", "no Follow @MOT_HQ");
  if (/\b(ultimate|everything you need to know)\b/i.test(h.title || "") || /\b(best|secret)\b/i.test(h.title || "")) F("E9", "superlative or clickbait word in title");

  // Brand Never write list (precise technical terms allowed: guaranteed stop, risk-free rate)
  const BANNED = ["in today's fast-paced markets","delve","unlock","game-changer","game changer","navigate the complexities","it's important to note","in conclusion","elevate","landscape","realm","harness","embark","let's dive in","the secret","guaranteed","to the moon","can't lose","passive income","easy money","foolproof","tapestry","pivotal","ever-evolving","buckle up","dive deeper","stay ahead of the curve","at the end of the day","supercharge"];
  const norm = (h.title + " " + h.dek + " " + text).toLowerCase().replace(/[’‘]/g, "'");
  for (const p of BANNED) {
    const re = new RegExp(`\\b${p.replace(/[-']/g, c => "\\" + c)}\\w*`, "g");
    const hits = [...norm.matchAll(re)].filter(x => !(p === "guaranteed" && /^guaranteed\w*\s+stop/.test(norm.slice(x.index, x.index + 30))));
    if (hits.length) F("BRAND", `"${p}" x${hits.length}`);
  }
  if (/\p{Extended_Pictographic}/u.test(text)) F("BRAND", "emoji in body");
  const bangs = (text.match(/!(\s|$)/g) || []).length; if (bangs) W("BRAND", `${bangs} exclamation marks; check none are hype`);
  if (/\?\s+[^.?!]{0,80}\?\s+[^.?!]{0,80}\?/.test(text)) W("BRAND", "possible stacked rhetorical questions");

  // Paragraph length (WARN over 4 sentences; the editing reviewer judges it)
  const paras = prose.split(/\n\s*\n/).map(p => p.trim()).filter(p => p && !/^(#|\||-|\d+\.|>|<|!\[|\[\[)/.test(p));
  const long = paras.filter(p => (p.replace(/\d\.\d/g, "").replace(/\b(e\.g|i\.e|vs|U\.S|Dr|Mr|Ms)\./g, "").match(/[.!?](\s|$)/g) || []).length > 4);
  if (long.length) W("T8", `${long.length} paragraph(s) over 4 sentences: "${long[0].slice(0, 60)}..."`);

  // Links
  const bare = prose.replace(/\]\([^)]*\)/g, "").replace(/href="[^"]*"/g, "").replace(/src="[^"]*"/g, "").match(/\bhttps?:\/\/\S+/g) || [];
  if (bare.length) F("LINK", `${bare.length} plain-text URL(s), e.g. ${bare[0].slice(0, 60)}`);
  const links = [...body.matchAll(/\]\((https?:\/\/[^)\s]+|\/[^)\s]*)\)|href="([^"]+)"/g)].map(x => x[1] || x[2]);
  stats.links = links.length;
  const internal = new Set(links.filter(u => /^\/(posts|glossary)\/|mindoverticks\.com\/(posts|glossary)\//.test(u)).map(u => u.replace(/^https?:\/\/(www\.)?mindoverticks\.com/, "").split("#")[0]));
  stats.internal_links = internal.size; if (internal.size < 3) W("LINK", `${internal.size} distinct internal links (target 3+ where genuine)`);

  // Monetization disclosures (count of methods stays a reviewer check)
  const amazon = links.filter(u => /amazon\.|amzn\.to/.test(u));
  if (amazon.some(u => /amzn\.to/.test(u))) F("MON", "shortened Amazon link");
  if (amazon.some(u => !/tag=mindovertic0e-20/.test(u))) F("MON", "Amazon link without tag=mindovertic0e-20");
  if (amazon.length && !/As an Amazon Associate/i.test(body)) F("MON", "Amazon statement missing");
  const anchors = [...body.matchAll(/<a\s[^>]*href="[^"]*(amazon\.|amzn)[^"]*"[^>]*>/g)].map(x => x[0]);
  if (anchors.some(a => !/rel="[^"]*sponsored[^"]*nofollow|rel="[^"]*nofollow[^"]*sponsored/.test(a))) F("MON", 'affiliate anchor without rel="sponsored nofollow"');
  if (amazon.length && !/Some links are affiliate links/i.test(body)) F("MON", "website affiliate disclosure missing");
  if (/\$\d[\d,.]*\s*(\/|per)?\s*(mo|month|year)\b/i.test(text) && amazon.length) W("MON", "possible hardcoded price");

  // Images
  const mdImgs = [...body.matchAll(/!\[([^\]]*)\]\(/g)]; if (mdImgs.some(x => !x[1].trim())) F("F11", "markdown image without alt text");
  const htmlImgs = [...body.matchAll(/<img\b[^>]*>/g)].map(x => x[0]); if (htmlImgs.some(t => !/alt="[^"]+"/.test(t))) F("F11", "<img> without alt text");
  const greenUses = (body.match(/#3EEB24/gi) || []).length + (body.match(/class="[^"]*\b(gain|grade s|gchecks)\b/g) || []).length; stats.green_uses = greenUses;
  if (greenUses > 8) W("F13", `${greenUses} green uses in the body; green is selective (Visual, Green in post bodies)`);

  // Trading rule tells (reviewer confirms)
  if (/(^|\s)\$[A-Z]{1,5}\b/.test(text)) F("G5", "cashtag in body");
  if (/\b(9\d|8\d)% of (day )?traders (lose|fail)/i.test(text)) W("B10", "trader-loss statistic; confirm study, sample, period and measure");
  if (/\b(80|90)% psychology\b/i.test(text)) F("D3", '"X% psychology" claim');
  if (/(?<!\b(the|these|those|both|two|three|its|their)\s)\b(studies|research) (shows?|suggests?|finds?)\b|\bexperts say\b/i.test(text)) F("D2", 'unattributed "studies show" or "experts say"');
  if (/\byou should (buy|sell|short|go long|enter|size|risk)\b/i.test(text)) F("B4", '"you should" about a trade');

  return { file: KEY, pass: fail.length === 0, fail, warn, stats };
  };
  return Promise.all(KEYS.map(lint));
}
```

## X lint

Run locally on the final rendered text: save the code as `x_lint.py`, then `python3 x_lint.py <style> "<text>"`. Exit code 0 = PASS. Record the JSON in the row's Notes. Tested 2026-11-08 on three posted rows (PASS) and a bad sample (6 fails caught).

Checks: X-weighted length (URL = 23, wide characters = 2) against 279, or 150 for Styles 4 and 5; active style; Brand Never-write list; G8 bait phrases and emoji; cashtags; more than one hashtag; shorteners; affiliate link without the X disclosure; forecast language. Warns: all-caps words, exclamation marks.

```python
#!/usr/bin/env python3
"""MOT X post lint v1. Usage: python3 x_lint.py <style 1|2|4|5> "<final post text>"
Prints JSON {pass, length, limit, fail, warn}. Exit code 1 on any fail."""
import json, re, sys, unicodedata

URL = re.compile(r"https?://\S+|\b[\w-]+\.(com|org|net|io|gov|edu)(/\S*)?", re.I)
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]")
BANNED = ["in today's fast-paced markets", "delve", "unlock", "game-changer", "game changer",
          "navigate the complexities", "it's important to note", "in conclusion", "elevate",
          "landscape", "realm", "harness", "embark", "let's dive in", "the secret", "guaranteed",
          "to the moon", "can't lose", "passive income", "easy money", "foolproof", "tapestry",
          "pivotal", "ever-evolving", "buckle up", "dive deeper", "stay ahead of the curve",
          "at the end of the day", "supercharge"]
G8 = ["nobody tells you", "no one tells you", "stop doing this", "unpopular opinion", "secrets",
      "like if you agree", "rt for part", "follow for follow", "giveaway", "breaking"]

def weighted_length(text):
    """twitter-text v3 weighting: each URL counts 23; code points in the light ranges count 1, others 2."""
    text = unicodedata.normalize("NFC", text)
    n, pos = 0, 0
    for m in URL.finditer(text):
        n += _chars(text[pos:m.start()]) + 23
        pos = m.end()
    return n + _chars(text[pos:])

def _chars(s):
    light = [(0, 4351), (8192, 8205), (8208, 8223), (8242, 8247)]
    return sum(1 if any(a <= ord(c) <= b for a, b in light) else 2 for c in s)

def lint(style, text):
    fail, warn = [], []
    limit = 150 if style in (4, 5) else 279
    if style not in (1, 2, 4, 5):
        fail.append(f"STYLE: {style} is not an active style (1, 2, 4, 5)")
    length = weighted_length(text)
    if length > limit:
        fail.append(f"LEN: {length} weighted chars, limit {limit}")
    low = text.lower().replace("\u2019", "'").replace("\u2018", "'")
    for p in BANNED:
        if re.search(r"\b" + re.escape(p), low) and not (p == "guaranteed" and "guaranteed stop" in low):
            fail.append(f'BRAND: "{p}"')
    for p in G8:
        if p in low:
            fail.append(f'G8: "{p}"')
    if EMOJI.search(text):
        fail.append("G8: emoji")
    if re.search(r"(^|\s)\$[A-Za-z]{1,5}\b", text):
        fail.append("G5: cashtag")
    tags = re.findall(r"(^|\s)#\w+", text)
    if len(tags) > 1:
        fail.append(f"HASHTAG: {len(tags)} hashtags (max 1)")
    caps = [w for w in re.findall(r"\b[A-Z]{4,}\b", text) if w not in {"NYSE", "NASDAQ", "FINRA", "CFTC", "VWAP", "TWAP", "FOMC", "NFIB", "OPEC", "COMEX", "NYMEX"}]
    if caps:
        warn.append(f"G8: all-caps words {caps[:3]}; acronyms are fine, shouting is not")
    if "!" in text:
        warn.append("G8: exclamation mark; check it is not hype")
    if re.search(r"\b(bit\.ly|t\.co|tinyurl|ow\.ly|buff\.ly)/", low):
        fail.append("LINK: shortener or redirect")
    if re.search(r"amazon\.|amzn", low) and "ad \u2014 i may earn a commission" not in low and "ad - i may earn a commission" not in low:
        fail.append("MON: affiliate link without the X disclosure")
    if re.search(r"\b(will|going to) (rally|drop|crash|break out|bounce)\b|\bprice target\b|\bnext move\b", low):
        fail.append("C2: forecast language")
    return {"pass": not fail, "length": length, "limit": limit, "fail": fail, "warn": warn}

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    out = lint(int(sys.argv[1]), sys.argv[2])
    print(json.dumps(out, ensure_ascii=False))
    sys.exit(0 if out["pass"] else 1)
```

## Readability amendment — 2026-11-14

All future drafts and reviews must follow the [[MOT Editorial Standard — Comprehension, Continuity & Technical Depth]], especially its 2026-11-14 readability and narrative continuity amendment. Check coherent idea progression, reader context, concrete explanation, natural rhythm, no repetitive filler, and a meaningful reader reward. This is a human editorial gate, not a word-count or automatic-lint pass. Preserve the existing format, evidence, publishing and safety requirements.
