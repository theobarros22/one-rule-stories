# Clone a format

A short that works usually has a **format**: how fast it states its idea, when it cuts, where the turn comes, how much moves on the
screen. A format can be measured and used again. The story, characters, lines, voice and music belong to whoever made them, and this
studio writes new ones.

## Start

You need [Claude Code](https://code.claude.com/docs), and this repository with the studio tools:

```bash
./setup.sh studio
claude
```

The agents ask for the newest Opus your Claude Code knows. Opus 5.6 needs version 2.1.354 or later: check with `claude --version` and
update with `claude update`. Older versions use an older Opus.

Put the reference video on your computer and write:

> /clone-format reference.mp4

Or start with the lead agent directly: `claude --agent format-cloner`.

## Who does what

| Agent | Does | Owns |
|---|---|---|
| **format-cloner** | Leads: studies the reference, calls the others, stops for your answers | `format.md` |
| writer | Three ideas, then the lines | `brief.md` |
| director | Shots, framing, camera, length | `sheet.json` |
| actor | Actions, emotions, looks, timing | the acting fields of `sheet.json`, after the director |
| artist | A new prop, when the story needs one | the props in `onerule/moves.py` |
| sound | Voice, word times, rights to every sound | `voice.wav`, `words.json`, `sound.md` |
| editor | Renders, comparison, package | the videos, `post.txt` and `ready/` |
| reviewer | Looks for mistakes in work it did not make | nothing |

Everything goes into `stories/<name>/`, which Git ignores.

## Where you decide

1. **The idea.** You choose one of three.
2. **The sheet.** You see a table and two frames per shot. Nothing renders before your yes, and any later edit asks again.
3. **The preview.** You watch and listen. The agents cannot hear, so the voice is yours to judge.

Then you get a folder that is ready to post. You post it yourself: the studio has no access to your accounts.

## The two tools behind it

They also work without any agent.

```bash
./story study reference.mp4 study/                                  # format.json and contact.jpg
./story study mine.mp4 mine/ --against study/format.json            # the two side by side
./story pack sheet.json final.mp4 ready/ --cover S08 --text post.txt
```

`study` measures the length, the cuts, the loudness and two kinds of movement, in pixels per frame at 180 x 320: the camera's, and what
moves on top of it. On four videos where we knew the 66 shots, it found every cut and no false one, but those were all made with
this renderer. On three animated shorts by other people, checked by eye, an earlier version took ten changes of light or pose for cuts
and missed one of 141. It was corrected on those same three videos and now gets them right, so expect some mistakes on yours. Fades and
dissolves are not counted as cuts. Always look at `contact.jpg`.

`pack` writes `video.mp4`, `cover.jpg`, `captions.srt`, `post.txt` and `checks.txt`. It says "ready to post" only when the sheet is
approved, the size is full HD, the length is right, no picture is black or frozen, the loudness is between -16 and -13 LUFS, and the
sound in the file is the one that was mixed, in time with the picture.

## Numbers from our own examples

Measured on the three example stories. Use them when you have no reference.

| | Example stories |
|---|---|
| Length | 31 to 33 s |
| Shots | 10 or 11 |
| Median shot | 3.1 to 3.5 s |
| Opening shot | 2.8 to 3.7 s |
| Camera movement | 0.60 to 0.65 |
| Subject movement | 0.90 to 1.12 |

## What it cannot promise

- **Views.** A format is a structure, not an audience.
- **The look of the reference.** You get this engine's characters and worlds, not the ones in the video.
- **Permission.** Use a reference to learn from. Do not upload it, its frames or its sound again.
