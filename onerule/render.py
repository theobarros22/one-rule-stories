"""Scene -> pictures. Draws through upstream's Screen, adds the rigs, and re-renders only the shots that changed."""
import ctypes as ct
import json
import math
import os
import subprocess
import time
from pathlib import Path

from . import library, pets, rig
from .paths import HERE, STUDIO, require_upstream
from .sheet import FPS, digest


def _upstream():
    """Upstream's modules read art/ and src/ relative to the working directory."""
    require_upstream()
    import sys
    sys.path.insert(0, str(STUDIO))
    os.chdir(STUDIO)
    import director
    import studio

    def load():
        lib = ct.CDLL(str(library.build() if library.stale() else library.target()))
        lib.texture_id.argtypes, lib.texture_id.restype = (ct.c_char_p, ct.c_int), None
        lib.prepare.argtypes = (ct.c_int, ct.c_float)
        lib.camera.restype = lib.geometry.restype = ct.c_void_p
        lib.rigShot.argtypes, lib.rigShot.restype = (ct.c_int, ct.c_char_p, ct.POINTER(ct.c_float)), None
        return lib
    director.library = studio.library = load
    return director, studio


BLUR_PICTURES, SHUTTER = 8, 0.5  # a blurred frame is the average of 8 moments while a 180 degree shutter is open
SPOKEN, WAITING, OUTLINE = "#ffd21f", "#ffffff", "#171319"


def _labels(plan):
    """{frame: (picture, position)}. Captions in capitals, with the word being spoken in yellow."""
    from PIL import Image, ImageDraw, ImageFont
    big, out = 3, {}  # drawn three times larger, then reduced, for clean edges
    font_file = os.environ.get("B6_FONT", "src/ArchivoBlack.ttf")
    for cue in plan.cues:
        words = [w["text"].rstrip(",:;").upper() for w in cue["words"]]
        size = plan.width * (0.045 if plan.wide else 0.064)
        while True:
            font = ImageFont.truetype(font_file, round(size * big))
            widths, gap, edge = [font.getlength(w) for w in words], font.getlength(" ") * 1.1, round(0.1 * font.size)
            total = sum(widths) + gap * (len(words) - 1)
            if total <= plan.width * big * (0.86 if plan.wide else 0.76):  # upright, the right edge belongs to the buttons of the apps
                break
            size *= 0.94
        ascent, descent = font.getmetrics()
        first, last = round(cue["start"] * FPS), min(round(cue["end"] * FPS), plan.n)
        begins = [first] + [round(w["start"] * FPS) for w in cue["words"][1:]] + [last]
        for i in range(len(words)):
            tile = Image.new("RGBA", (round(total) + 2 * edge + 12, ascent + descent + 2 * edge + 12))
            draw, x = ImageDraw.Draw(tile), edge + 6
            for j, word in enumerate(words):
                draw.text((x, edge + 6), word, font=font, fill=SPOKEN if i == j else WAITING, stroke_width=edge, stroke_fill=OUTLINE)
                x += widths[j] + gap
            tile = tile.resize((tile.width // big, tile.height // big), Image.Resampling.LANCZOS)
            place = (plan.width - tile.width) // 2, round(plan.height * cue.get("height", 0.838 if plan.wide else 0.735) - tile.height / 2)
            for f in range(begins[i], min(begins[i + 1], last)):
                out[f] = tile, place
    return out


def _darken(image, moment, t, ratio):
    """Takes the light away, except for a pool around the middle of the picture, where the camera keeps its subject.
    The dark leans to blue. Drawn at a quarter of the size: it has no detail."""
    import numpy as np
    from PIL import Image, ImageChops
    q = min(1.0, max(0.0, (t - moment["start"]) / (moment["end"] - moment["start"])))
    darkness, span = (a + (b - a) * q for a, b in (moment["darkness"], moment["span"][ratio]))
    if darkness < 0.005:
        return image
    width, height = image.size
    w, h = max(1, width // 4), max(1, height // 4)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    radius = moment["radius"] / span * w
    away = np.hypot((x + 0.5 - w / 2) / radius, (y + 0.5 - h / 2) / (1.35 * radius))
    near = 1 - np.clip((away - 0.75) / 0.75, 0, 1)
    light = 1 - darkness * (1 - near * near * (3 - 2 * near))
    mask = np.stack([light ** 1.12, light ** 1.05, light ** 0.86, np.ones_like(light)], -1)
    mask = Image.fromarray((mask * 255).round().astype(np.uint8), "RGBA").resize(image.size, Image.Resampling.BICUBIC)
    return ImageChops.multiply(image, mask)


def _rig_plan(studio):
    hidden = {"shape": "ball", "at": [0, 0, -50], "size": [0.001] * 3, "color": "#000000"}

    class Finish:
        """Passes calls through to the library, but draws the rigs just before the frame closes."""

        def __init__(self, lib, draw):
            self._lib, self._draw = lib, draw

        def __getattr__(self, name):
            return getattr(self._lib, name)

        def finishShot(self):
            self._draw()
            return self._lib.finishShot()

    class RigPlan(studio.Plan):
        def __init__(self, folder, short, *args, **options):
            super().__init__(folder, short, *args, **options)
            self.labels = _labels(self)

        def frame(self, lib, t):
            shot = next(s for s in reversed(self.shots) if s["start"] <= t)
            rigs = [o for o in shot["objects"] if "rig" in o]
            others = [o for o in shot["objects"] if "rig" not in o and "pet" not in o]
            az = studio.fields(shot["camera"], studio.CAMS, t, self.tracks)[4]
            right = [math.cos(az), math.sin(az), 0.0]

            def value(x, when):
                return studio.value(x, when, self.tracks)

            for o in shot["objects"]:
                if "pet" in o:
                    others = others + pets.shapes(o, t, right, value)

            def draw():
                for o in rigs:
                    joints = rig.pose(o, t, right, value)
                    if lib:
                        lib.rigShot(studio.CAST.index(o["rig"]), value(o["face"], t).encode("ascii"), studio.buf(joints))
            whole = self.shots
            self.shots = [dict(shot, objects=others + [hidden])]
            try:
                count = super().frame(Finish(lib, draw) if lib else None, t)
            finally:
                self.shots = whole
            if not lib:
                draw()
            return count
    return RigPlan


class Film:
    def __init__(self, project, short, aa=1):
        self.director, self.studio = _upstream()
        self.plan = _rig_plan(self.studio)(Path(project), short)
        self.size = (self.plan.width, self.plan.height)
        self.aa, self.screen = aa, None
        meta = json.loads((Path(project) / "project.json").read_text(encoding="utf-8"))
        self.blurred, self.dark, self.ratio = meta.get("blurred", []), meta.get("dark", []), meta["ratio"]

    def picture(self, i):
        if self.screen is None:
            self.screen = self.director.Screen("rock", self.plan.width, self.aa, self.plan)
        if any(a - 1e-3 <= i / FPS < b - 1e-3 for a, b in self.blurred):
            raw = self._blurred(i)
        else:
            raw = self.screen.render(i / FPS)
        image = self.director.Image.frombuffer("RGBA", self.size, raw, "raw", "RGBA", 0, 1)
        for moment in self.dark:
            if moment["start"] - 1e-3 <= i / FPS < moment["end"] - 1e-3:
                image = _darken(image, moment, i / FPS, self.ratio)
        if i in self.plan.labels:
            image.alpha_composite(*self.plan.labels[i])
        return image


    def _blurred(self, i):
        """The shutter closes before the next frame opens, so two shots never mix at a cut."""
        import numpy as np
        total = np.zeros(self.size[0] * self.size[1] * 4, np.uint16)
        for k in range(BLUR_PICTURES):
            total += np.frombuffer(self.screen.render((i + SHUTTER * k / BLUR_PICTURES) / FPS), np.uint8)
        return ((total + BLUR_PICTURES // 2) // BLUR_PICTURES).astype(np.uint8).tobytes()


def write_project(folder, stage, ratio, duration, captions, mix):
    folder.mkdir(parents=True, exist_ok=True)

    def save(name, data):
        (folder / name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    save("project.json", dict(style="B6", renderer="b6-studio-62", ratio=ratio, duration=duration, scene="shots.json", blurred=stage.blurred, dark=stage.dark))
    save("shots.json", stage.data(ratio))
    save("captions.json", captions)
    mix(folder / "mix.wav")


def contact_sheet(project, starts, ids, duration, out, short=360):
    from PIL import Image, ImageDraw
    film = Film(project, short)
    tiles = []
    for name, a, b in zip(ids, starts, starts[1:] + [duration]):
        for t in (a + 0.15 * (b - a), a + 0.85 * (b - a)):
            image = film.picture(round(t * FPS)).convert("RGB")
            image = image.resize((image.width * 240 // min(image.size), image.height * 240 // min(image.size)))
            draw = ImageDraw.Draw(image)
            draw.rectangle([0, 0, 90, 16], fill="black")
            draw.text((4, 2), f"{name}  {t:.1f}s", fill="white")
            tiles.append(image)
    columns = 8 if film.size[1] > film.size[0] else 4
    w, h = tiles[0].size
    sheet = Image.new("RGB", (w * min(columns, len(tiles)), h * math.ceil(len(tiles) / columns)))
    for i, tile in enumerate(tiles):
        sheet.paste(tile, (w * (i % columns), h * (i // columns)))
    sheet.save(out, quality=88)


def _references(x, found):
    if isinstance(x, str) and x.startswith("@"):
        found.add(x[1:])
    elif isinstance(x, (dict, list, tuple)):
        for v in x.values() if isinstance(x, dict) else x:
            _references(v, found)
    return found


def film(project, out, cache, short=1080, aa=1):
    """Render shot by shot. A finished shot is reused until something that affects it changes."""
    project, out, cache = Path(project), Path(out), Path(cache)
    doc = json.loads((project / "shots.json").read_text(encoding="utf-8"))
    meta = json.loads((project / "project.json").read_text(encoding="utf-8"))
    cues = json.loads((project / "captions.json").read_text(encoding="utf-8"))
    code = digest([(HERE / n).read_text(encoding="utf-8") for n in ("rig.py", "pets.py", "render.py", "library.py", "native/rig.h", "native/body.h")]
                  + [(STUDIO / "studio.py").read_text(encoding="utf-8")])
    cuts = [round(s["start"] * FPS) for s in doc["shots"]] + [round(meta["duration"] * FPS)]
    cache.mkdir(parents=True, exist_ok=True)
    parts, todo = [], []
    for i, shot in enumerate(doc["shots"]):
        a, b = cuts[i], cuts[i + 1]
        tracks = {k: doc["tracks"][k] for k in sorted(_references(shot, set()))}
        text = [c for c in cues if c["end"] * FPS > a and c["start"] * FPS < b]
        blurred = [m for m in meta["blurred"] if m[1] * FPS > a and m[0] * FPS < b]
        dark = [m for m in meta["dark"] if m["end"] * FPS > a and m["start"] * FPS < b]
        name = digest([{k: v for k, v in shot.items() if k != "beat"}, tracks, text, blurred, dark, a, b, short, aa, meta["ratio"], code])
        parts.append(cache / f"{name}.mp4")
        if not parts[-1].exists():
            todo.append((i, a, b, parts[-1]))
    print(f"{len(todo)} of {len(parts)} shots to render", flush=True)
    began, frames = time.time(), 0
    drawer = Film(project, short, aa) if todo else None
    for i, a, b, part in todo:
        partial = part.with_suffix(".partial.mp4")
        command = ["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "%dx%d" % drawer.size,
                   "-r", str(FPS), "-i", "pipe:0", "-vf", "scale=out_color_matrix=bt709,format=yuv420p", "-color_primaries", "bt709",
                   "-color_trc", "bt709", "-colorspace", "bt709", "-c:v", "libx264", "-crf", "16", "-preset", "fast", str(partial)]
        with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
            for k in range(a, b):
                encoder.stdin.write(drawer.picture(k).tobytes())
        if encoder.returncode:
            raise SystemExit("ffmpeg failed")
        partial.replace(part)
        frames += b - a
        print(f"  {doc['shots'][i]['beat']}  ({b - a} frames)", flush=True)
    listing = cache / "concat.txt"
    listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-i", str(project / "mix.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    print(f"{out}: {frames} new frames in {time.time() - began:.0f} s", flush=True)
