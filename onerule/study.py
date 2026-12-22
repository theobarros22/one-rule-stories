"""Measures the format of a video: where it cuts, how long shots last, how much the camera and the subjects move, how loud
it is. It keeps numbers and small stills for private study. It does not copy the story, the drawings or the sound."""
import json
import re
import subprocess
from pathlib import Path

W, H = 180, 320  # everything is measured at this size, so any two videos can be compared
RATE = 30


def _tools():
    try:
        import cv2
        return cv2
    except ImportError:
        raise SystemExit("Studying a video needs one more package. Run: ./setup.sh studio")


def probe(video):
    if not Path(video).is_file():
        raise SystemExit(f"video not found: {video}")
    data = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt:format=duration,size",
         "-of", "json", str(video)], capture_output=True, text=True, check=True).stdout)
    picture = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    if not picture:
        raise SystemExit(f"no picture in {video}")
    top, bottom = picture["r_frame_rate"].split("/")
    return dict(width=picture["width"], height=picture["height"], fps=round(int(top) / int(bottom), 3), codec=picture["codec_name"],
                pixels=picture.get("pix_fmt"), sound=any(s["codec_type"] == "audio" for s in data["streams"]),
                seconds=round(float(data["format"]["duration"]), 3), bytes=int(data["format"]["size"]))


def loudness(video):
    """(LUFS, true peak in dB), or (None, None) for a silent file."""
    log = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(video), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    level, peak = re.findall(r"I:\s+(-?[\d.]+) LUFS", log), re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", log)
    if not level or not peak or peak[-1] == "-inf":
        return None, None
    return float(level[-1]), float(peak[-1])


def frames(video):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(video), "-vf",
                          f"fps={RATE},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def same_camera(before, after, tile=20, reach=8):
    """True when most of the detail is still where it was, give or take a few pixels. Each tile is compared by its pattern, not its
    brightness, so a light going out, a flash or a sudden pose does not count as a new shot."""
    cv2 = _tools()
    a, b = (cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in (before, after))
    kept = []
    for y in range(reach, H - tile - reach + 1, tile):
        for x in range(reach, W - tile - reach + 1, tile):
            patch = a[y:y + tile, x:x + tile]
            if patch.std() >= 6:  # a flat tile matches anything
                around = b[y - reach:y + tile + reach, x - reach:x + tile + reach]
                kept.append(cv2.matchTemplate(around, patch, cv2.TM_CCOEFF_NORMED).max() > 0.8)
    return bool(kept) and sum(kept) / len(kept) > 0.5


def cuts(video):
    """Frame numbers where a new shot starts. A cut changes the picture far more than the frames around it do, and moves the camera.
    A slow fade or dissolve is not a cut."""
    import numpy as np
    small = video[:, ::5, ::5].astype(np.int16)
    change = np.abs(np.diff(small, axis=0)).mean((1, 2, 3))
    found = [0]
    for i, value in enumerate(change):
        around = np.concatenate([change[max(0, i - 6):i], change[i + 1:i + 7]])
        if len(around) and value > 9 and value > 3 * np.median(around) + 4 and value >= change[max(0, i - 3):i + 4].max() and i + 1 - found[-1] >= 6 \
                and not same_camera(video[i], video[i + 1]):
            found.append(i + 1)
    return found


def movement(video, start, end):
    """Median pixels per frame, at 180 x 320: the camera's own move, and what moves on top of it."""
    import numpy as np
    cv2 = _tools()
    flow = cv2.DISOpticalFlow_create(1)
    grid = np.stack(np.meshgrid(np.arange(0, W, 6), np.arange(0, H, 6)), -1).reshape(-1, 2)
    grey = [cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in video[start:end]]
    camera, subject = [], []
    for a, b in zip(grey[1:-2], grey[2:-1]):
        shift = flow.calc(a, b, None)[grid[:, 1], grid[:, 0]]
        fit, _ = cv2.estimateAffinePartial2D(grid.astype(np.float32), (grid + shift).astype(np.float32), ransacReprojThreshold=.3)
        whole = grid @ fit[:, :2].T + fit[:, 2] - grid if fit is not None else np.zeros_like(shift)
        camera.append(np.linalg.norm(whole, axis=1).mean())
        rest = np.sort(np.linalg.norm(shift - whole, axis=1))
        subject.append(rest[-(len(rest) // 10):].mean())
    if not camera:
        return 0.0, 0.0
    return round(float(np.mean(camera)), 2), round(float(np.mean(subject)), 2)


def study(path, folder):
    import numpy as np
    _tools()
    from PIL import Image, ImageDraw
    info, video = probe(path), frames(path)
    starts = cuts(video)
    ends = starts[1:] + [len(video)]
    shots = []
    for n, (a, b) in enumerate(zip(starts, ends), 1):
        camera, subject = movement(video, a, b)
        shots.append(dict(n=n, start=round(a / RATE, 2), seconds=round((b - a) / RATE, 2), camera=camera, subject=subject))
    lengths = [s["seconds"] for s in shots]
    level, peak = loudness(path) if info["sound"] else (None, None)
    result = dict(seconds=round(len(video) / RATE, 2), width=info["width"], height=info["height"], shots=len(shots),
                  shot_seconds=dict(median=round(float(np.median(lengths)), 2), shortest=min(lengths), longest=max(lengths)),
                  opening_shot=lengths[0], cuts_in_first_10_s=sum(0 < s["start"] <= 10 for s in shots),
                  movement=dict(camera=round(float(np.median([s["camera"] for s in shots])), 2),
                                subject=round(float(np.median([s["subject"] for s in shots])), 2)),
                  loudness=dict(lufs=level, peak_db=peak), shot_list=shots)
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "format.json").write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    columns, tw, th = 9, 120, 213
    sheet = Image.new("RGB", (columns * tw, -(-len(shots) * 3 // columns) * th))
    for i, (a, b) in enumerate(zip(starts, ends)):
        for k, part in enumerate((0.1, 0.5, 0.9)):
            tile = Image.fromarray(video[a + int((b - a - 1) * part)]).resize((tw, th))
            ImageDraw.Draw(tile).text((4, 3), f"{i + 1}  {(a + (b - a) * part) / RATE:.1f}s", fill="white", stroke_width=2, stroke_fill="black")
            j = i * 3 + k
            sheet.paste(tile, (j % columns * tw, j // columns * th))
    sheet.save(folder / "contact.jpg", quality=85)
    return result


def compare(reference, ours):
    """A table of the numbers that make up the format."""
    rows = [("length in seconds", lambda f: f["seconds"]), ("shots", lambda f: f["shots"]),
            ("median shot, seconds", lambda f: f["shot_seconds"]["median"]), ("opening shot, seconds", lambda f: f["opening_shot"]),
            ("cuts in the first 10 s", lambda f: f["cuts_in_first_10_s"]), ("camera movement", lambda f: f["movement"]["camera"]),
            ("subject movement", lambda f: f["movement"]["subject"]), ("loudness, LUFS", lambda f: f["loudness"]["lufs"])]
    out = [f"{'':24}{'reference':>10}{'ours':>10}"]
    return "\n".join(out + [f"{name:24}{str(get(reference)):>10}{str(get(ours)):>10}" for name, get in rows])
