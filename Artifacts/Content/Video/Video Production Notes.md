---
title: "Video Production Notes"
---

# Video Production Notes

What has been learned making Mot and Tick videos in Higgsfield, and the Founder's standing choices. Started 2026-12-21.

## Founder's standing choices

- **Draft resolution:** render at the lowest resolution until the Founder says a render is the final revision (2026-12-21).
- **Charts:** any chart on screen looks like the Founder's own TradingView charts (2026-12-21). References: `tradingview-reference-monthly.png`, `tradingview-reference-5min.png`.
- **No intro card:** shorts open straight on the action to catch people scrolling; the logo stays small at the top and there is an end card (2026-12-20).
- **Visual style:** see [[Brand]], Visual style.
- **Characters, voices, pronunciation:** see [[Mot and Tick]].

## The Founder's chart look

Read from the two reference screenshots:

- Background: near black at the top fading to deep navy at the bottom.
- Up candles solid blue; down candles white and hollow, with white wicks.
- Volume bars along the bottom, blue for up and dark red for down.
- Thin vertical session lines in grey, red and green; dotted horizontal levels; faint green and red zones.
- Price scale on the right with an orange tag for the current price and a green tag for a marked level.
- Small ticker line at the top left (for example "NQ1! · 5 · CME").

`chart.py` draws a clean chart in this look (`chart-example-drawn.png`). Drawing the chart and handing it to the image model as a reference gave a far more faithful screen than describing it in words.

## How a talking scene is built

1. Speaker stills on Nano Banana 3, using the saved characters, full body.
2. A room image with the screen already showing the drawn chart.
3. Voice lines on Eleven v4: Callan for Mot, Dylan for Tick. Tick's lines are raised one semitone afterwards.
4. Higgsfield Intone turns two character images, a location image and up to six recordings into a scene of 4 to 30 seconds. A 60-second short is two renders joined.
5. Branding, joins and audio fixes are done in the edit afterwards.

## Things Intone does that cause errors

- **It re-voices the recordings.** The audio in the result is a new performance, and words drift: "ticks" became "tricks", "Mot" became "Matt". Transcribe every result and patch drifted words from the original recording.
- **Long prose prompts get misread.** Characters ended up behind the desk, inside the monitor, missing legs, or in front of the key candle.
- **Waist-up character stills lose the legs** in wide shots. Use full-body stills.
- **It fails with only a generic error** on some prompts. A shorter, plainer prompt went through.

## Prompt structure that works better

One block per subject, in this order, short sentences, the same wording for the same thing every time:

- `FORMAT`: aspect ratio, one location, number of shots.
- `STYLE`: the locked look and lighting.
- `SET`: "exactly the location image", plus where each prop stays.
- `SCREEN`: what the chart looks like and how it moves.
- `CAST`: one line per character with fixed features; Tick's height stated against Mot.
- `BLOCKING`: who stands where, full bodies, heads below the monitor, nobody behind or through furniture.
- `VOICES`: which recording belongs to which character.
- `SHOTS`: a numbered list, one or two actions per shot, tied to a recording.
- `RULES`: the short list of things that must not appear.

## Tick saying "Mot"

Dylan's voice reads the name with a short vowel that sounds like "Mutt", whatever the spelling, and Intone then pushes it toward "Matt". The name was rebuilt from his own voice: the start of "mop" joined to the end of "pot", which gives the "ah" of bot, trot and pot. That clip is patched over the name in the finished audio.

## Charts that behave like real charts (2026-12-21)

The Founder flagged that the model's own chart animation is wrong: it invented a stray candle and a red arrow. Reference: `live-chart-reference-1min.jpg`, a live 1-minute chart captured from TradingView.

How a live chart actually moves: only the newest candle changes. Its body stretches and shrinks with price and leaves a wick where price has been. When it closes, the next candle opens at that close, one slot to the right. Nothing else on the chart is redrawn, and there are no arrows.

What works: do not ask the model to animate the chart. Paint each chart state onto the room image in code (`chart-states.py`), give each story beat its own render with the matching room image, and tell the model the screen is a fixed picture with only the last candle and price tag twitching. The cut between renders carries the change.

## Writing on screen (2026-12-21)

The model would not write three lines in the journal on request; it scribbled two. Readable text is made as a separate still and cut in as an insert, with the words revealed in time with the voice.
