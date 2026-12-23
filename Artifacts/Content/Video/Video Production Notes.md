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

## Production system (Founder approved 2026-12-21, "always")

After five revisions of the first short, the Founder asked for outputs that are physically accurate, informationally accurate and consistent, at a much lower credit cost. He approved these as the standing way of working:

1. **The video model never draws the chart.** Charts are animated in code (`livechart.py`: only the newest candle moves, tick by tick, leaving wicks) and added in the edit.
2. **Nothing informational is acted.** Counts, lists, numbers and written words are coded inserts or overlays. Characters talk, react and emote; they do not count on fingers or write.
3. **Scripts avoid precision contact.** No hands a centimetre from a button, no grabbing wrists over props. Block with bodies and distance instead.
4. **One line, one shot, one action per render.** A failed beat is then cheap to redo.
5. **Every shot is checked against a checklist before the Founder sees it** (finger counts, prop state, positions, screen), at several frames a second.
6. **Drafts at the lowest resolution; the final is an upscale of the approved draft**, not a fresh render, because a fresh render is a new performance with new errors.

### Green-screen monitor test (2026-12-21): failed

A room image with the monitor painted flat green was given to Intone for one 9-second beat (27 credits). The model did not keep the green: it turned the screen into a dark opening and staged the characters inside the monitor frame. A green screen inside the location image is not usable with Intone.

Alternative mocked up for free from the same footage: the coded chart sits in its own panel above the characters, so nothing can cover it or redraw it. Awaiting the Founder's decision on that layout.

## TradingView-accurate coded chart (2026-12-21)

`tvchart.py` (drawing) with `livechart2.py` (price path) replaces the earlier chart scripts. The Founder asked for a chart nearly identical to TradingView: sharp candles, thin borders, correct spacing and proportions.

- Geometry follows the published TradingView Lightweight Charts rules: 6 px bar spacing, body width from its candle-width formula, 1 px wick and border per device pixel, wick and body kept the same parity, everything snapped to whole pixels, autoscale on the visible bars.
- Checked against the Founder's 5-minute screenshot: at his zoom the bodies are 3 px with 1 px borders and wicks, falling candles are hollow with the wick outside the body.
- Colours sampled from that screenshot: up `41,98,255`; down `219,219,219`; volume `36,86,223` and `83,13,37`; axis text about `4,62,136`; axis line `6,48,108`; price tag `255,152,0` with near-black text; background `0,1,2` at the top to `9,19,45` at the bottom.
- Rendered directly at the output pixel size (never scaled afterwards), so it stays sharp.
- For the first short the Founder asked for no green or red dashed horizontal lines on the chart.
- Text is Inter; TradingView's own font is not available here.

## Exact chart on the monitor: the method that works (2026-12-21)

The Founder wants the monitor visible in the room, with an accurate chart on it. Tested in this order:

1. **Intone with a green monitor in the room image: failed.** It removed the screen and staged the characters inside the frame.
2. **Seedance 2.6 video edit, asked to put the chart on the monitor: failed for accuracy.** The first second matched the reference chart, then it redrew the candles (a falling white line, glowing candles). It did keep the characters, room and lip movement unchanged. It also ignored requests to change acting (button press, finger count). Video edit accepts one video only; the chart can only be given as still images.
3. **Hybrid: works.** Seedance video edit turns the monitor into flat pure green in footage that already exists, keeping everything else. `screen-replace.py` then finds the green per shot, fits the screen edges, and lays the coded chart (`tvchart.py`, `full.py` for the continuous price path) onto it. Characters stay in front because only pixels that are green in that frame take the chart.

Cost: the Seedance edits ran on the account's unmetered allowance (720p and 1080p, up to 30 seconds a clip, until 2026-12-27), one job at a time, roughly 9 to 18 minutes each. No credits.

Limits: in close-ups part of the screen is out of frame, so how much the chart is magnified there is an estimate. Where a character hides the screen edge all shot, the chart is fitted to the visible part.

## First short, v7 (2026-12-21): the full pipeline

Founder's changes for this video: the Buy button is never clicked; the Buy button is green; Mot says "Hands off the buy button" (not "the mouse"); the end card has no handle and no disclaimer line.

Pipeline that produced v7:

1. **One line, one shot, one action** on Intone at 480p (`prompts.py` builds each prompt from shared blocks). Anything that must not be touched is kept out of frame or the characters are kept a step away from it.
2. **Tighten** (`tighten.py`): trim each shot to its speech and play long pauses faster. Intone stretches single-line renders by about a third; without this the short ran about 70 seconds.
3. **Key the screen** with Seedance 2.6 video edit: flat magenta on the monitor, nothing else changed. Magenta, not green, once the button is green. Clips must be 30 seconds or less.
4. **Re-align** (`retime.py`): Seedance returns clips about 1% short with cuts a few frames early, so each shot is stretched back to its original frame count before audio is added.
5. **Lay the chart on** (`screen-replace.py` + `tvchart.py`): the newest candle is placed in the right-most part of the screen that nobody stands in front of.
6. **Assemble** (`build.py`): coded lesson chips (1 Entry, 2 Stop, 3 Target, "No plan, no click."), the journal page insert, logo, end card, and the rebuilt "Mot" for Tick's first word.

Things Intone still did despite the prompt: staged two close shots with the characters behind the desk (cropped out in the edit), and made the green button glow in the last shot.

## First short, v8 (2026-12-21)

Founder's notes on v7: likes the green button glow in the last shot (keep it); pauses are fine as they are; Tick's first word is fine; no sounds or music; remove the journal close-up scene; make the orange price tag on the chart smaller; make Tick more dramatic, in voice pace and intensity and in gesture, when he is alarmed about price moving, without changing the voice, words or script. Everything else was approved and must not change.

What v8 did:

- Only three shots were re-rendered (the "hands off" shot, the reversal, "can I click now?"). The five approved shots were reused from their keyed footage untouched.
- The two close shots used a room image with the desk painted out, so the model could not stage the characters behind a desk. No cropping needed.
- Tick's alarmed line was re-recorded as three takes with lower stability and emphasis in the text; the take with the widest pitch and loudness range was used, then raised one semitone as usual.
- The chart's price tag is now one line, the height of an axis label, with no countdown.
- The compositor is given exact cut points; automatic cut detection missed a cut between two dark shots.

## First short, final (2026-12-21)

Founder's notes that shaped the final: Tick was still not dramatic enough and sounded deeper; he chose "Take C" of Tick's opening line by ear from four takes; Tick must point at the monitor, not away from it; final at maximum resolution.

What was learned:

- **Why Tick fell flat:** Intone re-voices each line about a third slower than the recording and adds pauses. It can also flatten the high peaks of a voice.
- **The recording is the audio** (`warp.py`): for Tick's lines the original recording is used untouched, and the picture is retimed phrase by phrase to match it. His voice can no longer drift, and he moves at his real pace.
- **Delivery directions work in Eleven v4:** bracketed directions such as "[frantic, shouting]" change the performance and are not spoken. Stability near 0 gives the most expressive takes. Send the Founder several takes to pick by ear.
- **Pointing:** state the direction explicitly (up and to the right, at the tall candle on the monitor behind him) and forbid the wrong ones.
- **Full resolution:** the Seedance keying pass can output 1080p on the unmetered allowance, so the 480p Intone shots are keyed and enlarged in one free step. The chart, chips, logo and end card are then drawn natively at 1080 by 1920. Process one shot at a time at this size to stay within memory (`split.py`).

## First short, refinement pass r2 (2026-12-21)

Founder's notes on the 1080p final: the desk disappears, a red border around Tick's hair, lip sync off, the chart fitted to the monitor oddly in some moments. Fix what is there, change little.

What was wrong and what fixed it:

- **Lip sync (lines 3, 5, 7).** A bug in the phrase detector (`bursts`): a phrase still open at the end of the file was dropped, so the last phrase of those three lines had no timing anchor. The picture for that phrase was never shown; the mouth idled while the voice spoke. `rewarp.py` closes the open phrase, and also snaps each phrase start to where the rendered mouth starts (the envelope match alone started two lines up to 0.6 s early). The audio is unchanged.
- **Desk missing (shots 2 and 7).** They were rendered with the desk-free room. Seedance video edit added the desk back (text only for shot 7; a desk reference frame for shot 2). Giving a close-up frame as reference made it copy that frame's monitor size too, so describe the desk in words instead.
- **Red border.** Key-colour fringe. Despill now covers a wider band and catches dark red, not only bright magenta.
- **Chart fit.** The chart was fitted to the biggest visible piece of screen, so when Mot split the screen it was squeezed into one side and the rest stayed blank. It now spans every piece of the monitor, and the newest candle sits at the right end of the widest clear stretch.
- **Lighting.** Tell Seedance the key colour is paint, not light, and that rim light, desk and floor stay blue. Without that line one pass tinted the whole room purple.
- Pass exact cut counts to the compositor for single shots; motion inside a shot can be read as a cut.

All Seedance passes were on the unmetered allowance. No credits used.

## Path episode 1 short: "Set Up a Clean TradingView Chart" (2026-12-22)

Hybrid format chosen by the Founder: Mot and Tick open and close on camera, the three steps are real TradingView captures with Mot's voice. Scripts in `ep01-short/`.

- **Character shots:** four single-line Intone shots at 480p (89 credits with the voice lines), retimed or tightened as before, then one free Seedance pass that keys the monitor and enlarges to 1080p. That pass is the "maximum resolution" step; no native 1080p Intone render was made.
- **Brand chart style in TradingView:** set from the page with `TradingViewApi.activeChart().applyOverrides(...)`: up candles #2962FF, down candles hollow with #DBDBDB border and wick, background gradient #000102 to #09132D, price line #FF9800, volume #2456DF / #530D25. `setTimezone`, `createStudy` and `removeEntity` set each step's state without hunting for buttons.
- **Capturing the browser pane:** a plain screenshot returned a cropped view once the pane's pixel ratio changed. The `zoom` action over the whole page, with no scale, returned the full page (1211 by 757). Click positions are in page pixels, not capture pixels.
- **Screen steps (`screens.py`):** captures only, with a moving camera, cursor, click rings, highlights and step chips. Nothing in the app is drawn.
- **Monitor prop (`wide.py`):** the captured chart re-laid to each monitor's shape by widening only the candle area; legend, price scale, time labels and watermark keep their proportions. Cropping the capture to fit cut off the legend and time axis and the Founder called the fit odd. Tick's nine indicators are computed from the captured candles.
- **Not shown:** the layout naming box (TradingView was not signed in). Intone swapped the characters' sides in the last shot.

## Path episode 1 full video (draft v1, 22 Dec 2026)

"How to Start Day Trading: A First-Year Plan for Beginners", 1920×1080, 7:19. Scripts in `ep01-video/`.

- **Shape:** 8 on-camera shots (about 45 s) open, interrupt and close; 12 narrated sections are drawn in code (`lib.py` slide engine, `scenes.py`), and the chart setup (`n10.py`) is real TradingView captures of NQ1! with a moving camera, cursor and highlights.
- **Build timing:** each on-screen build is timed from a transcript of the narration split at its pauses (`lib.cue_times`), so text appears when it is said.
- **Cost:** 237 credits (20 voice lines, one 16:9 room image, eight 480p Intone shots). The three Seedance key passes were free.
- **Fixes found on the way:**
  - One Intone shot came back with a white background. A free Seedance edit pass repainted the room dark and keyed the monitor in the same pass; a thin pink line it left around the screen was painted out in code.
  - Intone swapped the characters' sides in the closing shot. The shot was mirrored, and the BUY lettering un-mirrored with a small patch.
  - Seedance prompt that held: screen "painted flat magenta #FF00FF like a sticker; paint, not light; rim light stays BLUE; everything else identical".
- **Always NQ1!** for chart captures (needs a signed-in TradingView session for intraday).

## Path episode 1 full video, draft v2 (22 Dec 2026)

Scripts in `ep01-video/v2/`. 1920×1080, 7:17.

- **Script:** opens on Tick drowning in fourteen indicators; no calendar anywhere (four phases passed by test, no months); added "Spend most of your time learning, backtesting, and observing. Not trading."; no "Mind over ticks" sign-off.
- **Set:** Tick's messy bedroom with a cheap wooden PC desk, flat monitor, PC tower. No BUY button. Mitch rejected a TV-and-console version: the screen must be a computer.
- **Set change without re-rendering:** the shots were rendered in an earlier room; a free Seedance `video_edit` pass with the new room as `image_references` swapped the desk and monitor and keyed the screen in one go, consistently across shots.
- **Lip sync (Tick):** the phrase-level retime left syllables up to 5 frames off. `dtw.py` aligns the shot's own audio to the approved recording syllable by syllable and re-orders frames; envelope match rose from about 0.74 to about 0.90 on three shots. It is applied only where the score improves.
- **Mirroring a shot mirrors the room.** When the lip-sync model swaps the characters' sides in an asymmetric room, crop to a single instead of flipping.
- **Design system (`ds.py`):** Space Grotesk headings with tight tracking, Inter body, JetBrains Mono labels; 128 px margins; hairline rules instead of boxes; section counter in the footer. On-screen builds are timed from a transcript of the narration.
- **Ask before rendering when the set is new.** Nine shots (about 190 credits) were sent before Mitch saw the room, and he then asked for a different setup.

## Path episode 1 full video, draft v3 (22 Dec 2026)

- **No glow on the characters.** Mitch does not want the bright blue rim halo. A free Seedance edit pass removed it ("only the normal thin dark ink outline, no glow, halo, aura or bloom"). That pass also erased Tick's blue-gray forehead band; `band.py` puts it back from the pre-pass frames. For new renders, ask for no glow in the shot prompt.
- **Background music came from the lip-sync model.** Intone's output audio for some of Mot's shots carried music. Never use the shot's own audio: `dtw.direct` plays the clean recording and picks frames by aligning it to the shot's audio.
- **Graphics restyled from the sites Mitch likes (see Brand):** pure black background, brand blue #1d9bf0, Lexend headings, Manrope body, Sometype Mono labels, square corners, thin rules, and a footer drawn like a chart's time axis with one tick per section. No gradients, glows or pill shapes. Mitch found Inter, Space Grotesk and JetBrains Mono "too commonly used by AI".
- **Diagram margins:** keep 50–60 px inside every card, right-align numeric columns to their header, and check each diagram at full size before assembly.

## Path episode 1 full video, draft v4 (22 Dec 2026)

- **Art style drifts with every edit pass.** Two Seedance edits (set swap, then de-glow) left the characters flat with heavy ink lines; Mitch asked for the look of the earlier videos back. One pass from the pre-de-glow clips, with the two approved character stills as `image_references` and the style spelled out ("stylized 3D animated-film look, soft toon shading, thin outlines, only a thin soft blue rim light, no halo"), restored it and removed the glow in the same step. Give every edit pass the character stills and the style paragraph, and do as few passes as possible.
- **Voices drift with the acting direction.** Measure the median pitch of every take before using it. Approved ranges: Mot about 120–150 Hz, Tick (after the +1 semitone shift) about 240–285 Hz. Directions such as "sheepish", "grumbling" or "amused" pushed takes well outside those ranges (Tick down to 100 Hz, Mot up to 177 Hz). Re-record with "high-pitched, energetic" for Tick and "low and steady" for Mot until the take lands in range.
- A one-word line cannot be aligned by DTW; line up the word's onset instead (`dtw.offset`).
