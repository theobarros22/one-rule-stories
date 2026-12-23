---
name: one-rule-story
description: Write, stage and render a short animated story built on one strange rule, using the one-rule-stories engine. Use when someone wants a new story, a shot sheet, or changes to an existing one.
---

# One-rule story

You write the shot sheet. The person approves it. The engine draws exactly what the sheet says.

## Steps

1. **Rule.** One sentence, one strange rule, stated in the first shot. Offer three if the person has none. Use original ideas,
   never another channel's story, characters or wording.
2. **Story.** 25 to 60 seconds. Show the rule working, show how the narrator lives with it, then let the rule turn on them.
   The ending must follow from the rule. Short spoken sentences, one per shot.
3. **Sheet.** Write `stories/<name>/sheet.json`. Copy the shape of `examples/lost-things-float/sheet.json`; the fields are in
   `docs/SHOT_SHEET.md`. Every shot needs something visible that the words do not already say.
4. **Check.** `./story check SHEET`. Fix everything it lists.
5. **Look.** `./story frames SHEET frames.jpg`, then open the picture. For every shot ask: can I tell who it is,
   what they feel and what is happening, at phone size? Fix props that are too small, hands hidden behind heads, and people
   standing too close to the edge. Repeat until it reads.
6. **Approval.** Show the person `onerule table SHEET` and the frames. Wait for a clear yes. Only then run
   `onerule approve SHEET --by "<their name>"`. Never approve on their behalf: any later edit cancels the approval, so ask again.
7. **Render.** Preview with `--short 540`, then the final at 1080. Only changed shots are rendered again.

## Staging facts

- The camera circles a little in every shot. If a pole or wall enters the frame, set `"arc"` to a negative or smaller number.
- Characters always face the camera like paper dolls; `look` turns them left or right **on screen**.
- In the `street` world keep people between x -1.5 and 1.5 and y 13 to 15. Only the street gets dark at night.
- For fear or loneliness at night add `"darkness": 0.8`: only a pool of light stays around the focus. `[0, 0.8]` turns the light off during the shot.
- If a caption covers a hand, a face or a prop, move it with `"caption_height"` (0.2 is near the top).
- `fay` turns blue in the street world. Use her in the garden.
- Floating props read well at heights 2.0 to 2.6 with `"size": 1.6` in wide shots.
- A shot under 1.5 seconds rarely has time to show an action and a reaction.

## Sound

With no recording, `./setup.sh voice` once and then `./story voice SHEET voice.wav words.json --voice am_michael` (Portuguese: `pm_alex`)
speaks the story for free. The engine adds no sound of its own. When the person has a narration file whose words match `say`:

1. `./story align SHEET voice.mp3 words.json` finds the time of every word (English). Other languages need word times from the voice tool.
2. Pass `--voice voice.mp3 --words words.json` to `frames` and `render`. Cuts and captions then follow the voice.
3. Changing `say` after recording means recording again.

Use only audio the person has the right to publish.
