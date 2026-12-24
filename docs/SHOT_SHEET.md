# The shot sheet

A story is one JSON file. `onerule check` explains anything it does not understand.

## Top level

| Field | Meaning |
|---|---|
| `title`, `rule` | Name of the story and its one rule |
| `cast` | Role name to `{"model": "edd", "size": 1}`. Models: `fay`, `kit`, `bruno`, `edd`, `ivy`, and `dog`. Use size 0.7 for a child. A dog also takes `color` and `collar`, six hex digits like `"4a4452"` |
| `places` | Place name to `{"world": "street", "x": 0, "y": 13.6}`. Worlds: `street`, `garden`, `sea`, `sky` |
| `shots` | The shots, in order |

## A shot

| Field | Values |
|---|---|
| `id`, `what` | Unique id, and what the viewer sees in one sentence |
| `world`, `light` | A world; `day`, `dusk`, `night` or a number from 0 to 1. Night only works in `street` |
| `darkness` | 0 to 1, or `[start, end]`: the light goes away except for a pool around whoever the camera looks at. Best with `"light": "night"` in `street`; in the other worlds it reads as a spotlight, because their sky stays blue |
| `framing` | `wide`, `group`, `medium`, `close`, `detail` |
| `angle` | `front`, `three_quarter_left`, `three_quarter_right`, `side_left`, `side_right` |
| `camera_height` | `eye`, `high`, `low` |
| `camera_move` | `still`, `push_in`, `pull_back`, `follow`, `rise` |
| `arc` | How far the camera circles during the shot, so the scenery slides behind the subject. 1 by default, 0 to hold still, up to 3, negative for the other way. `follow` shots have their own movement |
| `motion_blur` | Fast moments (`run`, `flee`, `fall`) are blurred by themselves. `true` blurs the whole shot, `false` none of it. A blurred frame takes up to eight times longer to draw |
| `focus`, `aim_height` | Role or place the camera looks at, and the height in metres |
| `emotion` | One emotion, or a sequence: `[["surprised", 0], ["happy", 1.2]]` |
| `say` | The exact narrated words. They also become the captions, with the spoken word in yellow |
| `caption_height` | From 0.1 (top) to 0.9 (bottom), when the caption would cover something that matters. Usual: 0.735 upright, 0.838 in 16:9 |
| `seconds` | Length when there is no narration. Estimated from `say` if missing |
| `actors`, `props`, `sounds` | See below |
| `wide_adjust` | Small camera fixes for 16:9 only: `span`, `dz`, `angle` |

Emotions: `neutral`, `happy`, `tender`, `laughing`, `proud`, `sad`, `crying`, `worried`, `surprised`, `idea`, `nervous`,
`straining`, `suspicious`, `sly`, `ironic`, `smug`, `wink`, `doubtful`.

## Actors

| `does` | Needs | Also accepts |
|---|---|---|
| `stand` (default) | `at` | `reach` |
| `walk`, `run`, `flee` | `from`, `to` | `begin`, `end` in seconds: stands still before and after. `flee` is a scared run: high knees, arms flailing |
| `fall` | `at` | `facing` (where the feet shoot to), `begin`. Slips and lands sitting, in 0.9 s |
| `sit` | `at` | `facing`, `change` (`sit` or `stand`), `begin`, `bench` |
| `float` | `at` | `lift` in metres, one number or `[start, end]`, `begin`, `reach` |
| `hug` | `at`, `with` | `their_emotion`, `begin` |

A **dog** can `stand`, `sit`, `walk` and `run`, with `facing`, `look`, `change`, `begin` and `end` like a person. Its tail wags with happy
emotions and hangs with sad ones. It has no hands: it cannot hug, hold or reach. Do not put it closer than 0.55 to a person's feet.

Every actor takes `who`, `emotion`, `look` (a role, a place, `camera`, `up`, `down`, `left`, `right`), `dx` and `dy`.
`look` can also change during the shot: `[["camera", 0], ["door", 1.2]]`. The eyes arrive first and the head follows.
`reach` raises a hand: `{"hand": "right", "begin": 0.5, "up": 1.7, "side": 0.5}`. `hand` can be `left`, `right` or `both`.

## Props

`{"kind": "hat", "at": "corner", "height": [2.5, 1.84], "size": 1.6, "bob": true, "color": "3f6fb5"}`

Kinds: `key`, `hat`, `shoe`, `ball`, `suitcase`, `light`, `box`, `table`. `height` is one number or `[start, end]`.

## Sounds and narration

`"sounds": [{"file": "bell.wav", "at": 0.4, "gain": -12}]`, with paths relative to the sheet.

```bash
./story align SHEET.json voice.mp3 words.json
./story render SHEET.json out.mp4 --voice voice.mp3 --words words.json --music song.mp3
```

`./story voice SHEET.json voice.wav words.json --voice pm_alex` speaks the story with Kokoro (run `./setup.sh voice` once). Its word
times are estimates inside each sentence, off by about 0.1 s on average in our English test; in English, run `align` on the result for closer ones.
`seconds` in a shot then means the least it lasts.

`align` works offline and in English. For another language, write `words.json` from your voice tool: `[{"text": "In", "start": 0.0, "end": 0.18}, ...]`. The words must match `say`.
Music steps back while the voice speaks and returns in the pauses; `--music-db` sets its level (-12 by default).
The final mix aims for -14 LUFS; the narrated test of the example measured -15.
