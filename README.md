<div align="center">

<img src="docs/assets/branding/one-rule-logo.jpg" alt="one-rule-stories — Official Logo" width="180" />

# one-rule-stories

**🇺🇸 English** · [🇧🇷 Português](README.pt-BR.md) · [🇨🇳 简体中文](README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
![Claude Opus 5.6 Ready](https://img.shields.io/badge/Claude_Opus_5.6-Ready-FFB830.svg)
![Zero API Cost](https://img.shields.io/badge/Render_Cost-%240_Per_Video-00E5FF.svg)
![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)

**One strange rule in. A viral 3D animated short out — $0 per render.**

</div>

![one-rule-stories — Ride Opus 5.6. Build Viral 3D Shorts.](docs/assets/showcase/en/hero-en.png)

<p align="center"><i>The four pictures above are from shorts by other creators, as examples of the format. What this engine draws is right below.</i></p>

### 🎬 Animated Project Tour

![Animated Project Tour — one-rule-stories](docs/assets/showcase/one-rule-presentation.gif)

---

*In this town, whatever gets lost floats into the air until someone comes back for it.*

<p align="center"><img src="docs/images/example.gif" width="260" alt="The example story: lost things float over a street, and then the narrator starts to float too"></p>
<p align="center"><i>Real 3D short included in this repository, rendered 100% locally by this engine. Its shot sheet was written with <b>Claude Opus 5.6</b>.</i></p>
<p align="center"><b><a href="docs/videos/lost-things-float.mp4">▶ Watch the full story with sound (33 s)</a></b></p>

[The shot sheet](docs/SHOT_SHEET.md) · [Contributing](CONTRIBUTING.md) · [Credits](THIRD_PARTY.md) · [Interactive Architecture ↗](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

---

## 🎬 Clone the format of a viral short

**Give it a video you admire. Get an original one with the same rhythm.** Eight Claude Code agents take it from the reference to a folder
that is ready to post, and stop for your answer three times on the way.

```bash
./setup.sh studio
claude
> /clone-format reference.mp4
```

| | |
|---|---|
| 1. **Measure** | Where it cuts, the length of every shot, the movement, the loudness |
| 2. **Write** | Three new ideas with the same structure. You choose one |
| 3. **Stage** | Shots, acting and camera, with two frames of each. Nothing renders before your yes |
| 4. **Render** | On your computer, then compared with the reference, number by number |
| 5. **Pack** | Video, cover, subtitles, post text and a list of checks. You post it |

It clones the **format**: rhythm, structure, movement. The story, characters, lines, voice and music are new, because the old ones belong
to someone. Meet the agents and see how it measures in **[Clone a format](docs/CLONE_A_FORMAT.md)**.

## ✍️ Or write an original story, with no reference

**You do not need a video to start from.** Open this folder in Claude Code and ask for a story. If you have no idea yet, it offers three
strange rules and you choose one:

> *Make a sad story with a funny start. I have no idea what about.*

It writes a story of 25 to 60 seconds: the rule, how people live with it, and the moment it turns on the narrator. Then it plans the shots,
shows you the script and two frames of each shot, and renders only after your yes. The three stories below are original.
More in [Make your own story](#-make-your-own-story-with-claude-opus-56).

### 📸 Coming in the Studio Skill: Turn Yourself, Family, Friends & Pets into Characters (`Photo → Cast`)

A signature differentiator planned for the interactive studio skill: whenever you launch the workflow, the agent will ask whether you want to **turn yourself — or your family, friends, or pet — into a character in the story**. **This does not work yet.** [See the plan](#planned-become-a-character-in-the-story):

- **A reference photo will be enough:** you will send a photo of yourself, a family member, a friend, or your dog, pick any character style available in the repository, and the skill will map key visual traits (hair, glasses, beard, outfit, pet markings) into a reusable cast member for your shot sheets.
- **Your photo stays out of Git and out of the video.** It is only a reference. Your AI assistant has to look at it, so its privacy terms apply to the photo.

### Made with this engine

| **Lost things float** | **Every lie makes you shorter** | **A mala do segredo** (Portuguese) |
|:---:|:---:|:---:|
| [<img src="docs/videos/lost-things-float.gif" width="220" alt="Objects float over a street and then the narrator floats too">](docs/videos/lost-things-float.mp4) | [<img src="docs/videos/lies-make-you-shorter.gif" width="220" alt="A tiny mayor beside a neighbor, and a tiny narrator reaching for a key">](docs/videos/lies-make-you-shorter.mp4) | [<img src="docs/videos/a-mala-do-segredo.gif" width="220" alt="A man beside a suitcase taller than he is">](docs/videos/a-mala-do-segredo.mp4) |

Original stories, with narration. Click one to watch it in full HD. The sheets are in [`examples/`](examples), so you can make them again.

### If you came from our evolution video (Open Base vs. Private Studio)

The first scenes on the left, with the painted garden and street, show **the style this repository makes**: the five characters and four
painted worlds in the three stories above. The rooms on the left and everything on the right come from our own private studio engine, with sets built
in 3D, fabric, food and new faces. **That private studio engine is not in this repository** — we intentionally share the **clean open-source base engine** here so you have a complete, working foundation to run, learn, and build your own extensions on top of it:

| Capability | Included in `one-rule-stories` (Free Open Base) | Build & Extend From Here (Your Own Evolution) |
| :--- | :---: | :--- |
| **Shot Sheet → Full HD 9:16 Video (`$0` to render)** | ✅ Included | Extend with custom camera rigs, transitions & lenses |
| **5 Starter Characters + 4 Painted Worlds** | ✅ Included | Plug in custom characters (`Photo → Cast` is planned), outfits & 3D sets |
| **8-Agent Claude Code Workflow (`/clone-format` & Original)** | ✅ Included | Customize agent prompts, voices & brand style rules |
| **Pre-Render Approval Gate + Shot Cache** | ✅ Included | Add your own automated visual/audio QA checks |
| **Word-Level Timing, Captions & `-14 LUFS` Mix** | ✅ Included | Integrate your own SFX library, music & multi-channel publisher |

The last column is not in this code. Those are ideas for you to build. Rendering is free, but writing with Claude uses your own Claude plan.

### What got better

<p align="center"><img src="docs/videos/before-and-now.gif" width="440" alt="The same two lines before and now: the character runs in fear and slips, instead of jogging and standing still"></p>

Characters now flee, slip and fall, with motion blur on the fast moments. Their eyes move before the head. Music steps back for the voice,
and captions stay clear of the buttons in the apps. New: `darkness` turns the light off around a character, and `caption_height`
moves a caption that would cover something.

**Movement on top of the camera's own: 0.42 in the first version, 0.90 now**, for the same story (pixels per frame at 180 x 320). Three
popular shorts by other people measured 0.85, 1.42 and 1.84, so there is still ground to cover.

---

## 🔥 Why One-Rule Stories? Real Format Proof (20.5M+ Real Views)

> **Ride the new Claude Opus 5.6 release and monetize viral 3D Shorts, Reels & TikTok — without paying per-video AI video API fees.**
> Below are **real view counts from actual one-rule animations** (translated to English captions for the global Shorts/Reels audience):

![Real Viral Proof — 20.5M+ Real Views Across One-Rule Shorts](docs/assets/showcase/en/viral-proof-en.png)

*These shorts were made by other creators, not with this engine. They show that the format gets views. They do not promise yours will.*

`one-rule-stories` turns a **shot sheet** (a short JSON file) into a vertical (`1080×1920`) or horizontal (`16:9`) 3D short, with characters who walk, run, sit, float, cry, and hug. Write the sheet yourself or let **Claude Opus 5.6** (via the built-in `.claude/skills/one-rule-story` skill) write and refine it with you:

- **Runs 100% on your computer ($0 per video).** Every frame is drawn by code (WebGPU + C++ rig). No video generator API key, no credit burn, no per-video cost.
- **You approve before it renders.** The engine refuses a sheet nobody approved, or one that changed afterwards.
- **Fixing one shot costs one shot.** Everything you did not touch comes straight from the per-shot cache.
- **Your voice sets the cuts.** Give it a narration and it aligns every word, cuts on the voice, and lights up each word in the captions as it is spoken.
- **The camera is never dead.** It circles slowly in every shot, so the scenery slides behind the characters.
- **Feet stay on the ground.** Bones have a fixed length and a planted foot does not slide. Automated tests verify both.

---

## ⚙️ How it works & Interactive Architecture (Archify)

![How one-rule-stories works — From One Strange Rule to 3D Viral Short](docs/assets/showcase/en/how-it-works-en.png)

### 🗺️ Interactive Architecture & Guided Story (Archify)

> Click below to open the **live interactive architecture & 60s guided Story player** (zoom, module search, clickable *Semantic Passport*, and one-click **1080p60 MP4/WebM export**):
>
> [![Explore Interactive Architecture](https://img.shields.io/badge/🗺️_Explore_Interactive_Architecture-Archify_Story_Live-FFB830?style=for-the-badge)](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

[![one-rule-stories Animated Architecture Story (Archify)](docs/interactive/story.svg)](https://theobarros22.github.io/one-rule-stories/interactive/architecture.html)

### 📊 Animated Performance & Cost Telemetry (affectUI)

> [![Open Interactive Telemetry](https://img.shields.io/badge/📊_Open_Interactive_Telemetry-affectUI_Live-FFB830?style=for-the-badge)](https://theobarros22.github.io/one-rule-stories/interactive/telemetry.html)

[![Measured Windows RTX 3050 Trace Waterfall — $0 Per Video](docs/assets/showcase/one-rule-telemetry.gif)](https://theobarros22.github.io/one-rule-stories/interactive/telemetry.html)

1. The **sheet** says who does what, where, with which emotion, and how the camera sees it.
2. The engine turns it into a scene. A deterministic C++ skeleton solver places every joint, for every frame.
3. The renderer from [Stickman Video Director](https://github.com/doorlessai/stickman-video-director) paints it with WebGPU.
4. FFmpeg joins the shots, the captions, and your sound.

---

## 🎭 Characters, Worlds & Verified Engine Guarantees

![Cast, Worlds & Verified Engine Guarantees](docs/assets/showcase/en/cast-and-tests-en.png)

---

## 🎨 How to Build a Motion Design Studio with Opus 5.6 (Full Visual Guide)

> **Claude Opus 5.6** is a massive leap in visual and 3D spatial reasoning over Opus 5.5 — run a complete 7-agent animation studio (**Director, Animator, 3D Artist, Camera & Light, Sound, Editor, Reviewer**) from a single machine.

![How to Build a Motion Design Studio with Opus 5.6 — Full Guide](docs/assets/opus-studio-guide/01-opus-5-6-motion-studio-cover.jpg)

| Opus 5.6 vs Opus 5.5 (`91.4%` vs `65.3%`) | 7 Agents, One Studio |
| :---: | :---: |
| ![Opus 5.6 vs Opus 5.5](docs/assets/opus-studio-guide/02-opus-5-6-vs-5-5-benchmark.jpg) | ![7 Agents, One Studio](docs/assets/opus-studio-guide/03-seven-agents-one-studio.jpg) |

| Bounce & Squash Physics (`damping 0.5` / `squash 0.88` vs `0.70`) | One Script, Four Sides (`0° · 35° · 90° · 180°`) |
| :---: | :---: |
| ![Bounce Settings](docs/assets/opus-studio-guide/04-bounce-settings.jpg) | ![One Script, Four Sides](docs/assets/opus-studio-guide/05-one-script-four-sides.jpg) |

| 3 Lights, 3 Lenses (`35mm · 50mm · 85mm`) | How the Sound Works (`-14 LUFS` & `timing.json`) |
| :---: | :---: |
| ![3 Lights, 3 Lenses](docs/assets/opus-studio-guide/06-three-lights-three-lenses.jpg) | ![How the Sound Works](docs/assets/opus-studio-guide/07-how-the-sound-works.jpg) |

![5 Checks Before the Final — Sheet, Ghosts, Contact, Seam, Squint](docs/assets/opus-studio-guide/08-five-checks-before-the-final.jpg)

`fay`, `kit`, `bruno`, `edd`, and `ivy`, from Stickman Video Director. Any of them can be a child with `"size": 0.7`.

---

## ⚡ Make your first video

You need Git, FFmpeg and Python 3.12 or newer ([uv](https://docs.astral.sh/uv/) is used if you have it).
Python 3.12 or 3.13 is best: the narration step has no package for 3.14 on Windows yet. On Linux you also need a Vulkan driver.

**On Windows, run every command below in Git Bash**, which comes with Git, not in PowerShell.
The first setup builds a small library and takes three to five minutes there.

```bash
git clone https://github.com/theobarros22/one-rule-stories
cd one-rule-stories
./setup.sh
```

Read the example, look at two frames from each shot, approve it, and render it:

```bash
./story table   examples/lost-things-float/sheet.json
./story frames  examples/lost-things-float/sheet.json frames.jpg
./story approve examples/lost-things-float/sheet.json --by "Your name"
./story render  examples/lost-things-float/sheet.json example.mp4 --short 540
```

Drop `--short 540` for the final `1080 × 1920`. Add `--ratio 16:9` for a horizontal version of the same story.

No graphics card? On Ubuntu, `sudo apt install mesa-vulkan-drivers` draws on the processor. It works, only slower: the 33-second example took 5 min 5 s at 540p on a 4-core cloud machine.
On a Windows laptop with an RTX 3050 (6 GB), the same story took 2 min 34 s in full 1080 x 1920.

## The example stories

| Sheet | The rule | Voice used |
|---|---|---|
| [lost-things-float](examples/lost-things-float/sheet.json) | Whatever gets lost floats until someone comes back for it | `am_michael` |
| [lies-make-you-shorter](examples/lies-make-you-shorter/sheet.json) | Every lie makes the liar a little shorter | `am_michael`, `--speed 0.95` |
| [a-mala-do-segredo](examples/a-mala-do-segredo/sheet.json) (Portuguese) | Whoever keeps a secret carries a suitcase as big as the secret | `pm_alex`, `--speed 0.95` |

## 🤖 Make your own story with Claude Opus 5.6

**With Claude Code (Opus 5.6).** Open this folder and say what you want. The skill in `.claude/skills/one-rule-story` teaches it the entire process:

> *Make a story where, in this town, every lie makes it rain on the liar.*

It writes the sheet, inspects the preview frames, fixes what does not read, and waits for your approval before rendering.

**By hand.** Copy `examples/lost-things-float/sheet.json` and edit it. A shot looks like this:

```json
{"id": "S03", "what": "The hat comes down to him because he came back for it",
 "framing": "medium", "focus": "grocer", "world": "street",
 "emotion": [["surprised", 0], ["happy", 1.2]],
 "say": "They wait up there until someone comes back for them.",
 "actors": [{"who": "grocer", "at": "corner", "look": "camera"}],
 "props": [{"kind": "hat", "at": "corner", "size": 1.6, "height": [2.5, 1.84]}]}
```

`./story check` lists every problem in plain words. All fields are in [docs/SHOT_SHEET.md](docs/SHOT_SHEET.md).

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

## Planned: become a character in the story

**This does not work yet.** It is the next thing we want the Claude Code skill to do, and this is how it should feel:

1. You ask for a story, and the skill asks: *do you want to be a character in it?* If you say no, it goes on with the characters that exist.
2. You choose one of the styles this repository has. Today there is one, the painted stickman, and more can come.
3. You confirm that you may use the photo, and send it. It can be you, your family, a friend or your dog.
4. It lists what it saw, such as hair, glasses, clothes or fur, and you correct it.
5. It draws the character and shows it to you. It joins the cast only after your yes, before any video is made.

Two rules come with it:

- **The photo is only a reference.** It never goes into the repository or the video. Your AI assistant has to look at it, so its privacy
  terms apply to the photo.
- **Ask first.** For a photo of someone else, you need that person's permission. For a child, you need a parent's or guardian's.
  Without an answer, the skill stops there. A child always gets everyday clothes and the same simple doll body.

What is missing in the engine: a way to add your own hair, skin tone and clothes to a character, and your own dog's breed and markings. If you want to
build one of these with us, [start here](CONTRIBUTING.md).

## What it cannot do yet

- Five characters, one dog and four worlds. The dog stands, sits, walks and runs, and nothing else. Only the street has a real night.
- No 3D rooms, fabric textures or detailed props. The worlds are painted.
- No characters made from photos. [It is planned](#planned-become-a-character-in-the-story).
- No lip sync. Characters act with face and body while a narrator speaks.
- Setup and a short render are tested on Linux, macOS and Windows at every change, on machines without a real graphics card.
  The whole README was also followed on a Windows laptop with an RTX 3050. Reports from other cards are welcome.
- `align` understands English only.

If one of these bothers you, [help is welcome](CONTRIBUTING.md).

## Use it fairly

Tell your own stories. Do not copy another creator's plot, characters, voice, or look, and only add audio you may publish.

## Credits and license

MIT, see [LICENSE](LICENSE). The characters, worlds, and renderer come from Stickman Video Director, also MIT, by its contributors. Details in [THIRD_PARTY.md](THIRD_PARTY.md).

Claude and Claude Code are products of Anthropic. This is an independent project, not affiliated with, sponsored, or endorsed by Anthropic.
