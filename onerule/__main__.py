"""one-rule-stories: turn an approved shot sheet into an animated short.

  python -m onerule check   SHEET.json                 list every problem in the sheet
  python -m onerule table   SHEET.json                 print the sheet as a readable table
  python -m onerule frames  SHEET.json OUT.jpg         two frames per shot, to judge the staging before rendering
  python -m onerule approve SHEET.json --by NAME       record a person's approval; any later edit cancels it
  python -m onerule align   SHEET.json VOICE WORDS     find the time of every word in your narration (English)
  python -m onerule voice   SHEET.json VOICE.wav WORDS --voice am_michael     speak the story with a free offline voice
  python -m onerule render  SHEET.json OUT.mp4         render (only the shots that changed since last time)
  python -m onerule study   VIDEO.mp4 FOLDER           measure the format of a video: cuts, rhythm, movement, loudness
  python -m onerule pack    SHEET.json VIDEO FOLDER    check a finished video and collect what you need to post it
"""
import argparse
import json
from functools import partial
from pathlib import Path

from .paths import require_upstream


def main():
    ap = argparse.ArgumentParser(prog="onerule", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("align")
    p.add_argument("sheet", type=Path)
    p.add_argument("voice", type=Path)
    p.add_argument("words", type=Path)
    p = sub.add_parser("study")
    p.add_argument("video", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument("--against", type=Path, help="format.json of the reference, to compare")
    p = sub.add_parser("pack")
    p.add_argument("sheet", type=Path)
    p.add_argument("video", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument("--ratio", choices=["9:16", "16:9"], default="9:16")
    p.add_argument("--cover", help="id of the shot to use as the cover")
    p.add_argument("--text", type=Path, help="text file with the caption of the post")
    p = sub.add_parser("voice")
    p.add_argument("sheet", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("words", type=Path)
    p.add_argument("--voice", default="am_michael", help="am_michael, af_heart (English), pm_alex, pf_dora (Portuguese), ...")
    p.add_argument("--speed", type=float, default=1.0)
    for name in ("check", "table", "approve", "frames", "render"):
        p = sub.add_parser(name)
        p.add_argument("sheet", type=Path)
        if name == "approve":
            p.add_argument("--by", required=True, help="who approved it")
        if name in ("frames", "render"):
            p.add_argument("out", type=Path)
            p.add_argument("--ratio", choices=["9:16", "16:9"], default="9:16")
            p.add_argument("--voice", type=Path, help="narration audio")
            p.add_argument("--words", type=Path, help='word times: [{"text": "In", "start": 0.0, "end": 0.2}, ...]')
        if name == "render":
            p.add_argument("--music", type=Path)
            p.add_argument("--music-db", type=float, default=-12.0, help="level of the music before it steps back for the voice")
            p.add_argument("--short", type=int, default=1080, help="shorter side in pixels (540 for a quick preview)")
            p.add_argument("--aa", type=int, choices=[1, 2], default=1, help="2 = smoother edges, slower")
    a = ap.parse_args()
    if a.command == "study":
        from . import study
        result = study.study(a.video, a.folder)
        if a.against:
            print(study.compare(json.loads(a.against.read_text(encoding="utf-8")), result))
        else:
            print(json.dumps({k: v for k, v in result.items() if k != "shot_list"}, indent=1))
        return
    require_upstream()
    from . import sheet as sh
    sheet = sh.load(a.sheet)
    found = sh.problems(sheet)
    if found:
        raise SystemExit("The sheet has problems:\n  " + "\n  ".join(found))
    waiting = sh.pending(a.sheet, sheet)
    if a.command == "check":
        print(f"ok: {len(sheet['shots'])} shots; " + (waiting or "approved"))
    elif a.command == "table":
        print(sh.table(a.sheet, sheet), end="")
    elif a.command == "approve":
        sh.approve(a.sheet, sheet, a.by)
        print(f"approved by {a.by}")
    elif a.command == "pack":
        from .pack import pack
        project = a.sheet.resolve().parent / ".onerule" / f"{a.sheet.stem}-{a.ratio.replace(':', 'x')}"
        report, ready = pack(sheet, a.video, project, a.folder, not waiting, a.cover, a.text)
        print("\n".join(report))
        if not ready:
            raise SystemExit("Not ready to post: fix what failed and pack again.")
        print(f"ready to post: {a.folder}")
    elif a.command == "voice":
        from .voice import narrate
        words = narrate(sheet, a.out, a.voice, a.speed)
        a.words.write_text(json.dumps(words, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{a.out}: {len(words)} words, last one ends at {words[-1]['end']:.2f} s")
    elif a.command == "align":
        from .align import align
        if not a.voice.is_file():
            raise SystemExit(f"audio file not found: {a.voice}")
        words = align(sheet, a.voice)
        a.words.write_text(json.dumps(words, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{len(words)} words, last one ends at {words[-1]['end']:.2f} s")
    else:
        if a.command == "render" and waiting:
            raise SystemExit(f"Not rendering: {waiting}. Look at 'table' and 'frames', then run 'approve'.")
        if bool(a.voice) != bool(a.words):
            raise SystemExit("--voice and --words go together")
        from . import render, scene, sound
        out = a.out.resolve()
        stage, starts, duration, words = scene.build(sheet, sh.load(a.words) if a.words else None)
        work = a.sheet.resolve().parent / ".onerule"
        project = work / f"{a.sheet.stem}-{a.ratio.replace(':', 'x')}"
        mix = partial(sound.mix, sheet, a.sheet.resolve().parent, starts, duration, voice=a.voice,
                      music=getattr(a, "music", None), music_db=getattr(a, "music_db", 0.0))
        render.write_project(project, stage, a.ratio, duration, sh.place_captions(sh.captions(words), sheet["shots"], starts), mix)
        if a.command == "frames":
            render.contact_sheet(project, starts, [s["id"] for s in sheet["shots"]], duration, out)
            print(out)
        else:
            render.film(project, out, work / "cache", a.short, a.aa)


if __name__ == "__main__":
    main()
