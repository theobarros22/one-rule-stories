<!-- COVER: when docs/images/cover.png exists, put it here:
<p align="center"><img src="docs/images/cover.png" alt="one-rule-stories" width="100%"></p>
-->

# one-rule-stories

**One strange rule in. An animated short out.**

*In this town, whatever gets lost floats into the air until someone comes back for it.*

<!-- DEMO VIDEO: the full demo with narration goes here, linked from docs/images/demo-poster.png -->
<p align="center"><img src="docs/images/example.gif" width="250" alt="The example story: lost things float over a street, and then the narrator starts to float too"></p>
<p align="center"><i>The example in this repository, rendered by this engine. Its shot sheet was written with Claude Opus 5.6.</i></p>

[Português](README.pt-BR.md) · [The shot sheet](docs/SHOT_SHEET.md) · [Contributing](CONTRIBUTING.md) · [Credits](THIRD_PARTY.md)

one-rule-stories turns a **shot sheet** (a short JSON file) into a vertical or horizontal 3D short, with characters who walk,
run, sit, float, cry and hug. Write the sheet yourself or let an AI coding agent such as Claude Code write it with you.

- **Runs on your computer.** Every frame is drawn by code. No video generator, no API key, no cost per video.
- **You approve before it renders.** The engine refuses a sheet nobody approved, or one that changed afterwards.
- **Fixing one shot costs one shot.** Everything you did not touch comes from the cache.
- **Your voice sets the cuts.** Give it a narration and it finds each word, cuts on the voice and lights up
  each word in the captions as it is spoken.
- **The camera is never dead.** It circles slowly in every shot, so the scenery slides behind the characters.
- **Feet stay on the ground.** Bones have a fixed length and a planted foot does not slide. The tests check both.

## Make your first video

You need Git, FFmpeg and Python 3.12 or newer ([uv](https://docs.astral.sh/uv/) is used if you have it).
Python 3.12 or 3.13 is best: the narration step has no package for 3.14 on Windows yet. On Linux you also need a Vulkan driver.

**On Windows, run every command below in Git Bash**, which comes with Git, not in PowerShell.
The first setup builds a small library and takes about three minutes there.

```bash
git clone https://github.com/theobarros22/one-rule-stories
cd one-rule-stories
./setup.sh
```

Read the example, look at two frames from each shot, approve it and render it:

```bash
./story table   examples/lost-things-float/sheet.json
./story frames  examples/lost-things-float/sheet.json frames.jpg
./story approve examples/lost-things-float/sheet.json --by "Your name"
./story render  examples/lost-things-float/sheet.json example.mp4 --short 540
```

Drop `--short 540` for the final 1080 x 1920. Add `--ratio 16:9` for a horizontal version of the same story.

No graphics card? On Ubuntu, `sudo apt install mesa-vulkan-drivers` draws on the processor. It works, only slower:
the 33-second example took 5 min 5 s at 540p on a 4-core cloud machine.

## The example stories

| Sheet | The rule | Voice used |
|---|---|---|
| [lost-things-float](examples/lost-things-float/sheet.json) | Whatever gets lost floats until someone comes back for it | `am_michael` |
| [lies-make-you-shorter](examples/lies-make-you-shorter/sheet.json) | Every lie makes the liar a little shorter | `am_michael`, `--speed 0.95` |
| [a-mala-do-segredo](examples/a-mala-do-segredo/sheet.json) (Portuguese) | Whoever keeps a secret carries a suitcase as big as the secret | `pm_alex`, `--speed 0.95` |

## Make your own story

**With Claude Code.** Open this folder and say what you want. The skill in `.claude/skills` teaches it the whole process:

> Make a story where, in this town, every lie makes it rain on the liar.

It writes the sheet, looks at the frames, fixes what does not read, and waits for your yes before rendering.

**By hand.** Copy `examples/lost-things-float/sheet.json` and change it. A shot looks like this:

```json
{"id": "S03", "what": "The hat comes down to him because he came back for it",
 "framing": "medium", "focus": "grocer", "world": "street",
 "emotion": [["surprised", 0], ["happy", 1.2]],
 "say": "They wait up there until someone comes back for them.",
 "actors": [{"who": "grocer", "at": "corner", "look": "camera"}],
 "props": [{"kind": "hat", "at": "corner", "size": 1.6, "height": [2.5, 1.84]}]}
```

`onerule check` lists every problem in plain words. All fields are in [docs/SHOT_SHEET.md](docs/SHOT_SHEET.md).

### Add your narration

Record the words in `say`, use any voice tool whose license lets you publish the result, or let the free voice read it.
[Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0) runs on your computer, after one 200 MB download:

```bash
./setup.sh voice     # once
./story voice  sheet.json voice.wav words.json --voice am_michael     # pm_alex or pf_dora for Portuguese
./story render sheet.json video.mp4 --voice voice.wav --words words.json
```

With your own recording, `align` finds the words:

```bash
./story align  sheet.json voice.mp3 words.json     # English; see the docs for other languages
./story render sheet.json video.mp4 --voice voice.mp3 --words words.json --music song.mp3
```

## How it works

<!-- IMAGE: docs/images/how-it-works.png -->

1. The **sheet** says who does what, where, with which emotion, and how the camera sees it.
2. The engine turns it into a scene. A small skeleton solver places every joint, for every frame.
3. The renderer from [Stickman Video Director](https://github.com/doorlessai/stickman-video-director) paints it with WebGPU.
4. FFmpeg joins the shots, the captions and your sound.

## Characters

<!-- IMAGE: docs/images/cast.png -->

`fay`, `kit`, `bruno`, `edd` and `ivy`, from Stickman Video Director. Any of them can be a child with `"size": 0.7`.

## What it cannot do yet

- Five characters and four worlds. Only the street gets dark at night.
- No lip sync. Characters act with face and body while a narrator speaks.
- Setup and a short render are tested on Linux, macOS and Windows at every change, on machines without a real graphics card.
  Reports from computers with one are welcome.
- `align` understands English only.

If one of these bothers you, [help is welcome](CONTRIBUTING.md).

## Use it fairly

Tell your own stories. Do not copy another creator's plot, characters, voice or look, and only add audio you may publish.

## Credits and license

MIT, see [LICENSE](LICENSE). The characters, worlds and renderer come from Stickman Video Director, also MIT, by its contributors.
Details in [THIRD_PARTY.md](THIRD_PARTY.md).

Claude and Claude Code are products of Anthropic. This is an independent project, not affiliated with, sponsored or endorsed by
Anthropic.
