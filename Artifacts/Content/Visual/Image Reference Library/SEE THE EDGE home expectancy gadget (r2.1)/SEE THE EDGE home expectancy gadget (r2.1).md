---
title: "SEE THE EDGE: home expectancy gadget (r2.1)"
type: "Image Reference Library"
Avoid: "Turning a gadget into a tool: no extra outputs, simulations, grids or explanatory sentences. No coloured glows, gradient card backgrounds, coloured borders or text-shadow. The card must match the site's other cards. No numbers beyond the hero result and the two slider readouts. Don't reuse this exact card for every widget: keep the theme, change the form."
Canvas: "Live HTML widget on the home page (Worker mot-footer-xlink, version a63a893f). 320px column beside the Most visited carousel at ≥1200px; full width (max 420px) below it on smaller screens. Reference image: three states at 1104px wide."
Date: "2026-11-18"
Elements: "Hero number, Reference line"
Fonts: "Inter"
Format: "Other"
Founder feedback: "r1 was a full calculator (dot grid, 'Roll 100 trades', break-even line, verdict sentences): \"Apply much better visual features and simplify this way further. We want this to be a catchy gadget on the home page, not an extensive tool.\" r2 added a coloured glow card: \"Remove the green glow, I just want it to fit with the surrounding page.\" r2.1 (plain card) shipped, and he asked to save it as a reference, 2026-11-18."
Image: "SEE%20THE%20EDGE%20home%20expectancy%20gadget%20(r2%201)/see-the-edge-r2-1.webp"
Palette: "Bear red, Black, Brand blue, Cover green, White"
Ref ID: "IMGREF-9"
Remix ideas: "Other one-glance home or sidebar gadgets, each with one hero output, one visual, and one or two sliders: a position-size gadget (account × risk% ÷ stop = size), a risk-of-ruin meter, a 'how many losses in a row' streak gadget, or a session clock. Keep the hero number + status tag + single visual + plain card system, and pick the visual that matches the maths (tug bar for a balance of two forces, a single fill bar for a ratio, a ring for time)."
Status: "Approved"
Style: "Illustrated interface"
Topic: "Risk management"
What works: "One idea, one glance: a big per-trade R number is the hero, and a status tag (EDGE / NO EDGE / BREAK-EVEN) says it in words. The wins-vs-losses tug bar makes the maths visible without equations: green = win rate × win size, red = loss rate, and a white centre mark is break-even, so whichever side crosses the middle wins. Colour carries meaning only (green good, red bad, blue neutral), and the card itself is a plain site card, so it sits with the page instead of shouting. Two sliders are the only controls, and moving one updates everything live, with a small pop when the state flips."
notion_id: "41d0ab4c57238193a1ffc07f3c5cf0f3"
---

# SEE THE EDGE: home expectancy gadget (r2.1)

![SEE THE EDGE in its three states: +0.35R EDGE (45% win rate, 2.0×), −0.25R NO EDGE (25%, 2.0×), 0.00R BREAK-EVEN (40%, 1.5×)](SEE%20THE%20EDGE%20home%20expectancy%20gadget%20(r2%201)/see-the-edge-r2-1%201.webp)

SEE THE EDGE in its three states: +0.35R EDGE (45% win rate, 2.0×), −0.25R NO EDGE (25%, 2.0×), 0.00R BREAK-EVEN (40%, 1.5×)

## Theme spec (reuse the system, not the layout)

- **Card:** site card, background #080a0d, 1px #1e222d border, 14px radius, padding 20/20/16, 16px gap between rows. No shadow, glow or gradient.
- **Hierarchy:** 1) hero R number, Inter 800 at 3.1rem, tracking −0.03em, tabular figures; 2) tug bar; 3) slider labels and values; 4) kicker and link.
- **Kicker:** "SEE THE EDGE", Inter 800, 0.8rem, tracking +0.16em, brand blue #1d9bf0. The status tag sits top-right: a pill in the state colour at 16% fill with a 40% border.
- **Colour by meaning:** green #00ba7c = edge, red #f4212e = no edge, blue #1d9bf0 = break-even. Text #e7e9ea, secondary #8b939c, tracks #2a2f36.
- **Tug bar:** 14px tall, fully rounded, green gradient #00845a→#00ba7c and red gradient #f4212e→#b3141f. A 2px white centre mark (break-even) with a 2px #080a0d ring. WINS / LOSSES labels below in the matching colours, 0.72rem uppercase.
- **Sliders:** 6px track with a brand-blue fill up to the handle, and a 20px white handle with a soft blue ring that grows on drag or focus.
- **Motion:** the number counts to its new value in 200ms, the bar width eases in 300ms, and the number pops 1.08× once when the state flips. All motion is off under reduced motion.

## Maths (checked)

Expectancy per trade in R, with the average loss = 1R: E = win% × (avg win ÷ avg loss) − loss%. Green share of the bar = (win% × ratio) ÷ (win% × ratio + loss%). Break-even sits at exactly 50%. Checks: 45% at 2.0× = +0.35R (bar 62%); 25% at 2.0× = −0.25R (bar 40%); 40% at 1.5× = 0.00R (bar 50%).

## Iteration path

1. r1: a full calculator with a 100-dot grid, a random 100-trade roll, a break-even line and sentences. Rejected as too much.
2. r2: a one-glance gadget (hero number, tag, tug bar, two sliders) in a glowing state-coloured card. The glow was rejected.
3. r2.1: the same gadget on a plain site card. Shipped and approved.

The live source is the HIER_EDGE_CSS / HIER_EDGE_HTML / HIER_EDGE_JS constants in Worker mot-footer-xlink (version a63a893f).
