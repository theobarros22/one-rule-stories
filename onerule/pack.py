"""Collects what a person needs to post a finished video, and refuses to call it ready while a check fails.
It never logs in anywhere and never posts."""
import json
import math
import re
import shutil
import subprocess
from pathlib import Path

from . import study


def srt(cues):
    def clock(t):
        ms = round(t * 1000)
        return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
    return "\n".join(f"{i}\n{clock(c['start'])} --> {clock(c['end'])}\n{c['text']}\n" for i, c in enumerate(cues, 1))


def stuck(video, what):
    """Seconds of black or frozen picture."""
    black = "blackdetect=d=0.1:pix_th=0.06", r"black_duration:([\d.]+)"
    frozen = "freezedetect=n=-60dB:d=0.7", r"freeze_duration: ([\d.]+)"
    chain, pattern = black if what == "black" else frozen
    log = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(video), "-an", "-vf", chain, "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return round(sum(map(float, re.findall(pattern, log))), 2)


def sound_offset(video, mix):
    """(likeness, seconds) between the sound inside the video and the mix it was made from."""
    import numpy as np

    def samples(path):
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
                             capture_output=True).stdout
        return np.frombuffer(raw, np.float32)
    a, b, most = samples(video), samples(mix), 2000  # looks a quarter of a second each way
    n = min(len(a), len(b)) - 2 * most
    if n < 4000:
        return 0.0, 0.0
    size = 2 ** math.ceil(math.log2(n + 2 * most))
    likeness = np.fft.irfft(np.fft.rfft(b[:n + 2 * most], size) * np.conj(np.fft.rfft(a[most:most + n], size)), size)[:2 * most + 1]
    best = int(likeness.argmax())
    pair = np.corrcoef(a[most:most + n], b[best:best + n])[0, 1]
    return round(float(np.nan_to_num(pair)), 3), round((most - best) / 8000, 3)


def checks(video, expected_seconds, approved, mix=None):
    info = study.probe(video)
    level, peak = study.loudness(video) if info["sound"] else (None, None)
    size = (info["width"], info["height"])
    like, late = sound_offset(video, mix) if mix and level is not None else (0.0, 0.0)
    return [
        ("the sheet is approved as it stands", approved, "yes" if approved else "no"),
        ("full size", size in ((1080, 1920), (1920, 1080)), "%d x %d" % size),
        ("h264, yuv420p", info["codec"] == "h264" and info["pixels"] == "yuv420p", f"{info['codec']}, {info['pixels']}"),
        ("as long as the sheet says", abs(info["seconds"] - expected_seconds) < 0.15, f"{info['seconds']:.2f} s, expected {expected_seconds:.2f} s"),
        ("no black picture", (dark := stuck(video, "black")) == 0, f"{dark} s"),
        ("no frozen picture", (still := stuck(video, "frozen")) == 0, f"{still} s"),
        ("loudness between -16 and -13 LUFS", level is not None and -16 <= level <= -13, "silent" if level is None else f"{level} LUFS"),
        ("peak under -1 dB", peak is not None and peak <= -1, "silent" if peak is None else f"{peak} dB"),
        ("the sound is the one that was mixed, in time", like > 0.95 and abs(late) <= 1 / 30, f"likeness {like}, off by {late * 1000:.0f} ms")]


def pack(sheet, video, project, folder, approved, cover=None, text=None):
    if not (project / "captions.json").is_file():
        raise SystemExit("Render the sheet first: the caption times come from the render.")
    shots = json.loads((project / "shots.json").read_text(encoding="utf-8"))["shots"]
    seconds = json.loads((project / "project.json").read_text(encoding="utf-8"))["duration"]
    ids = [s["id"] for s in sheet["shots"]]
    if cover and cover not in ids:
        raise SystemExit(f"no shot '{cover}'; use one of {', '.join(ids)}")
    results = checks(video, seconds, approved, project / "mix.wav")
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(video, folder / "video.mp4")
    i = ids.index(cover) if cover else 0
    ends = [s["start"] for s in shots[1:]] + [seconds]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{(shots[i]['start'] + ends[i]) / 2:.3f}", "-i", str(video),
                    "-frames:v", "1", "-q:v", "2", str(folder / "cover.jpg")], check=True)
    (folder / "captions.srt").write_text(srt(json.loads((project / "captions.json").read_text(encoding="utf-8"))), encoding="utf-8")
    words = Path(text).read_text(encoding="utf-8").strip() if text else f"{sheet['title']}\n\n{sheet['rule']}"
    (folder / "post.txt").write_text(words + "\n", encoding="utf-8")
    report = [f"{'ok  ' if good else 'FAIL'}  {name}: {found}" for name, good, found in results]
    ready = all(good for _, good, _ in results)
    (folder / "checks.txt").write_text("\n".join(report + ["", "READY" if ready else "NOT READY"]) + "\n", encoding="utf-8")
    return report, ready
