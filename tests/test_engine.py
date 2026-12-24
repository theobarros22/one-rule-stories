"""Run with: .venv/bin/python -m unittest discover tests   (no GPU needed)"""
import copy
import importlib.util
import json
import math
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np
from PIL import Image

from onerule import library, pack, pets, render, rig, scene, sheet as sh, sound, study, voice
from onerule.paths import STUDIO

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = sorted(ROOT.glob("examples/*/sheet.json"))
RIGHT = [1.0, 0.0, 0.0]


def value(x, t):
    return x if isinstance(x, (int, float, list)) else 0.0


class Library(unittest.TestCase):
    @unittest.skipUnless((STUDIO / "src").is_dir(), "needs ./setup.sh")
    def test_every_change_to_upstream_still_applies(self):
        for name, old, _, times in library.CHANGES:
            self.assertGreaterEqual((STUDIO / "src" / name).read_text(encoding="utf-8").count(old), times, name)


class Skeleton(unittest.TestCase):
    def rigs(self):
        for who in ("edd", "fay"):
            for action in ("walk", "run", "flee"):
                yield dict(rig=who, action=action, start=[-1, 13], end=[1.5, 13], t0=0, t1=3.2 if action == "walk" else 1.6, ground="street")
            yield dict(rig=who, action="fall", start=[0, 0], t0=0.2)
            yield dict(rig=who, action="stand", start=[0, 0])
            yield dict(rig=who, action="sit", start=[0, 0], change="sit", t0=0.5)
            yield dict(rig=who, action="float", start=[0, 0], lift=0.8)

    def test_bones_keep_their_length(self):
        for o in self.rigs():
            legs = rig.leg_scale(o["rig"])
            for i in range(45):
                for name, pair in rig.bone_lengths(rig.pose(o, i / 30, RIGHT, value)).items():
                    want = {"thigh": .36 * legs, "shin": .36 * legs, "upper_arm": .27, "forearm": .25}[name]
                    for got in pair:
                        self.assertAlmostEqual(got, want, places=4, msg=f"{o['rig']} {o['action']} {name}")

    def test_planted_foot_does_not_slide(self):
        for action in ("walk", "run", "flee"):
            o = dict(rig="edd", action=action, start=[-1, 13], end=[1.5, 13], t0=0, t1=3.2 if action == "walk" else 1.6, ground="street")
            gait, checked = rig.Gait(o), 0
            for i in range(1, 44):
                for k in (0, 1):
                    a, b = gait.phase((i - 1) / 30, k), gait.phase(i / 30, k)
                    if math.floor(a) == math.floor(b) and b % 1 < 0.5 * gait.g["contact"]:
                        p, q = (rig.pose(o, t / 30, RIGHT, value)[3 * (6 + k):3 * (7 + k)] for t in (i - 1, i))
                        self.assertLess(math.dist(p[:2], q[:2]), 0.02, f"{action} frame {i}")
                        checked += 1
            self.assertGreater(checked, 3)


    def test_starts_and_stops_without_a_jump(self):
        for who in ("edd", "fay"):
            for action, way in ((a, w) for a in ("walk", "run", "flee") for w in (1, -1)):
                o = dict(rig=who, action=action, start=[0, 0], end=[1.2 * way, 0], t0=1.0, t1=2.0, waits=True)
                self.assertEqual(rig.pose(o, 0.0, RIGHT, value)[0], 0.0)  # it waits where it starts
                legs = rig.leg_scale(who)
                for i in range(25, 75):
                    a, b = (rig.pose(o, t / 30, RIGHT, value) for t in (i - 1, i))
                    for joint in range(16):
                        moved = math.dist(a[3 * joint:3 * joint + 3], b[3 * joint:3 * joint + 3])
                        self.assertLess(moved, 0.25, f"{who} {action} joint {joint} at frame {i}")
                    for name, pair in rig.bone_lengths(b).items():
                        want = {"thigh": .36 * legs, "shin": .36 * legs, "upper_arm": .27, "forearm": .25}[name]
                        for got in pair:
                            self.assertAlmostEqual(got, want, places=4, msg=f"{who} {action} {name} at frame {i}")

    def test_a_fall_ends_on_the_ground(self):
        for who in ("edd", "fay"):
            end = rig.pose(dict(rig=who, action="fall", start=[0, 0], t0=0.2), 2.0, RIGHT, value)
            points = [end[3 * i:3 * i + 3] for i in range(16)]
            self.assertLess(points[0][2], 0.15)
            self.assertGreaterEqual(min(p[2] for p in points), 0)

    def test_the_head_turns_after_the_eyes(self):
        look = lambda x, t: float(t >= 1.0) if x == "turning" else value(x, t)
        eyes, head = zip(*[(p[49], p[53]) for p in (rig.pose(dict(rig="edd", start=[0, 0], look="turning"), i / 30, RIGHT, look) for i in range(60))])
        self.assertEqual((eyes.index(1.0), head.index(1.0)), (30, 35))


class Sheets(unittest.TestCase):
    def setUp(self):
        self.sheet = sh.load(EXAMPLES[0])

    def test_examples_are_valid(self):
        for path in EXAMPLES:
            self.assertEqual(sh.problems(sh.load(path)), [])

    def test_both_ratios_build(self):
        for path in EXAMPLES:
            stage, starts, duration, _ = scene.build(sh.load(path))
            self.assertEqual(len(stage.data("9:16")["shots"]), len(stage.data("16:9")["shots"]))
            json.dumps(stage.data("16:9"), allow_nan=False)
            self.assertLess(starts[-1], duration)

    def test_bad_sheet_lists_every_problem(self):
        bad = copy.deepcopy(self.sheet)
        bad["shots"][0].update(framing="huge", colour="red")
        bad["shots"][1]["actors"][0]["who"] = "nobody"
        found = "\n".join(sh.problems(bad))
        for text in ("framing", "colour", "nobody"):
            self.assertIn(text, found)

    def test_only_fast_moments_are_blurred(self):
        sheet = copy.deepcopy(self.sheet)
        shot = sheet["shots"][0]
        shot["actors"] = [dict(who=next(iter(sheet["cast"])), does="fall", at="corner", begin=0.5, look=[["camera", 0], ["left", 1.0]])]
        self.assertEqual(sh.problems(sheet), [])
        self.assertEqual(scene.build(sheet)[0].blurred, [[0.5, 0.5 + rig.FALL_SECONDS]])
        shot["motion_blur"] = False
        self.assertEqual(scene.build(sheet)[0].blurred, [])
        shot["actors"][0]["look"] = [["camera", 0], ["left", 0.1]]
        self.assertIn("looks", "".join(sh.problems(sheet)))

    def test_the_dark_leaves_a_pool_of_light(self):
        sheet = copy.deepcopy(self.sheet)
        sheet["shots"][1]["darkness"] = [0, 0.9]
        self.assertEqual(sh.problems(sheet), [])
        stage, starts, _, _ = scene.build(sheet)
        self.assertEqual(len(stage.dark), 1)
        moment = stage.dark[0]
        for ratio, size in (("9:16", (180, 320)), ("16:9", (320, 180))):
            white = Image.new("RGBA", size, "white")
            self.assertEqual(render._darken(white, moment, starts[1], ratio).getextrema()[0], (255, 255))
            end = render._darken(white, moment, starts[2], ratio)
            self.assertGreater(end.getpixel((size[0] // 2, size[1] // 2))[0], 250)
            corner = end.getpixel((0, 0))
            self.assertLess(corner[0], 60)
            self.assertGreater(corner[2], corner[0])  # the dark leans to blue
        sheet["shots"][1]["darkness"] = 2
        self.assertIn("darkness", "".join(sh.problems(sheet)))

    def test_captions_move_only_where_asked(self):
        shots = copy.deepcopy(self.sheet["shots"])
        shots[1]["caption_height"] = 0.2
        starts, _, words = sh.timing(self.sheet)
        for cue in sh.place_captions(sh.captions(words), shots, starts):
            self.assertEqual(cue.get("height"), 0.2 if starts[1] <= cue["start"] < starts[2] else None)
        self.assertIn("caption_height", "".join(sh.problems(dict(self.sheet, shots=[dict(shots[0], caption_height=5)]))))

    def test_edit_cancels_approval(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sheet.json"
            sh.approve(path, self.sheet, "a person")
            self.assertIsNone(sh.pending(path, self.sheet))
            changed = copy.deepcopy(self.sheet)
            changed["shots"][2]["say"] += " Always."
            self.assertIn(changed["shots"][2]["id"], sh.pending(path, changed))
            moved = copy.deepcopy(self.sheet)
            moved["shots"].reverse()
            self.assertIsNotNone(sh.pending(path, moved))

    def test_voice_drives_the_cuts(self):
        words, t = [], 0.3
        for shot in self.sheet["shots"]:
            for w in shot["say"].split():
                words.append(dict(text=w, start=t, end=t + 0.3))
                t += 0.4
        starts, _, _ = sh.timing(self.sheet, words)
        n = len(self.sheet["shots"][0]["say"].split())
        self.assertAlmostEqual(starts[1], words[n]["start"] - 0.12, delta=1 / 60)
        with self.assertRaises(SystemExit):
            sh.timing(self.sheet, words[:-1])

    def test_captions_never_overlap(self):
        cues = sh.captions(sh.timing(self.sheet)[2])
        self.assertTrue(all(a["end"] <= b["start"] + 1e-9 for a, b in zip(cues, cues[1:])))

    def test_free_voice_word_times(self):
        self.assertEqual(voice.sentences("Keys. Hats. One left shoe."), [["Keys."], ["Hats."], ["One", "left", "shoe."]])
        times = voice.spread(["One", "left", "shoe."], [2, 4, 2], 1.0, 2.0)
        self.assertEqual([w["start"] for w in times] + [times[-1]["end"]], [1.0, 1.25, 1.75, 2.0])

    def test_sound_covers_the_picture(self):
        with tempfile.TemporaryDirectory() as folder:
            for length in (5.93, 6.4):  # a voice that ends before the picture, and one that ends after it
                spoken, out = Path(folder) / "voice.wav", Path(folder) / "mix.wav"
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"sine=300:r=24000:d={length}", str(spoken)], check=True)
                sound.mix(dict(shots=[]), folder, [], 6.0, out, voice=spoken)
                with wave.open(str(out)) as f:
                    self.assertAlmostEqual(f.getnframes() / f.getframerate(), 6.0, delta=1 / 30)


    def test_music_steps_back_for_the_voice(self):
        with tempfile.TemporaryDirectory() as folder:
            spoken, music, out = (Path(folder) / n for n in ("voice.wav", "music.wav", "mix.wav"))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=300:r=48000:d=4", str(spoken)], check=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=3000:r=48000:d=3", str(music)], check=True)
            sound.mix(dict(shots=[]), folder, [], 9.0, out, voice=spoken, music=music, music_db=-12)
            with wave.open(str(out)) as f:
                heard = np.frombuffer(f.readframes(-1), np.int16)[::2].astype(float)
            tone = np.exp(-2j * np.pi * 3000 * np.arange(48000) / 48000)
            during, after = (abs(heard[t * 48000:(t + 1) * 48000] @ tone) for t in (2, 5))
            self.assertGreater(after, 2 * during)
            self.assertEqual(pack.sound_offset(out, out), (1.0, 0.0))


class Studio(unittest.TestCase):
    @unittest.skipUnless(importlib.util.find_spec("cv2"), "needs ./setup.sh studio")
    def test_cuts_are_found_and_movement_is_not_a_cut(self):
        noise = np.random.default_rng(1).integers(0, 255, (3, 40, 90, 3), np.uint8).repeat(8, 1).repeat(4, 2)
        shots = [np.stack([np.roll(noise[k], i, 1)[:study.H, :study.W] for i in range(n)]) for k, n in enumerate((20, 31, 12))]
        self.assertEqual(study.cuts(np.concatenate(shots)), [0, 20, 51])

    @unittest.skipUnless(importlib.util.find_spec("cv2"), "needs ./setup.sh studio")
    def test_light_and_pose_are_not_cuts(self):
        noise = np.random.default_rng(2).integers(60, 255, (2, 40, 45, 3), np.uint8).repeat(8, 1).repeat(4, 2)
        dark = (noise[0] * 0.4).astype(np.uint8)
        pose = dark.copy()
        pose[120:260, 50:130] = 250
        shots = [np.stack([picture] * 15) for picture in (noise[0], dark, pose, noise[1])]
        self.assertEqual(study.cuts(np.concatenate(shots)), [0, 45])

    def test_subtitles(self):
        self.assertEqual(pack.srt([dict(text="Hi.", start=0.5, end=61.25)]), "1\n00:00:00,500 --> 00:01:01,250\nHi.\n")

    def test_every_agent_has_a_name_and_a_place_in_the_docs(self):
        guide = (ROOT / "docs/CLONE_A_FORMAT.md").read_text(encoding="utf-8")
        agents = sorted((ROOT / ".claude/agents").glob("*.md"))
        self.assertEqual(len(agents), 8)
        for path in agents:
            self.assertIn(f"\nname: {path.stem}\n", path.read_text(encoding="utf-8"))
            self.assertIn(path.stem, guide)


class Dog(unittest.TestCase):
    def walk(self, action="walk", distance=1.5, begin=0.0):
        return dict(pet="dog", face="smile", action=action, start=[0, 0], end=[distance, 0], t0=begin, t1=2.0, ground="flat", waits=begin > 0)

    def test_paws_stay_where_they_land(self):
        o = self.walk()
        for paw, (_, _, shift) in enumerate(pets.PAWS):
            g = pets.Gait(o, [1.0, 0.0, 0.0], [0.0, 1.0, 0.0])
            down = [t / 60 for t in range(120) if (g.rate * t / 60 + shift) % 1 < g.g["contact"] and int(g.rate * t / 60 + shift) == 1]
            spots = [g.pose(t)[2][paw] for t in down]
            self.assertGreater(len(spots), 5)
            for spot in spots:
                self.assertLess(math.dist(spot, spots[0]), 1e-6)

    def test_never_jumps(self):
        for o in (self.walk(), self.walk(distance=-1.5), self.walk("run", 3), self.walk("walk", 1.2, 0.6), self.walk("run", -2, 0.6)):
            frames = [pets.pose(o, i / 30, RIGHT) for i in range(80)]
            for a, b in zip(frames, frames[1:]):
                for p, q in zip([a[0], a[1], *a[2]], [b[0], b[1], *b[2]]):
                    self.assertLess(math.dist(p, q), 0.16)

    def test_what_a_dog_cannot_do_is_explained(self):
        def told(actor, member=None):
            data = json.loads(EXAMPLES[0].read_text(encoding="utf-8"))
            data["cast"]["rex"] = {"model": "dog", **(member or {})}
            shot = data["shots"][0]
            shot["actors"] = [dict(at=next(iter(data["places"])), who="rex", **actor)]
            return " ".join(sh.problems(data))
        self.assertIn("a dog can only", told({"does": "hug", "with": "rex"}))
        self.assertIn("'reach' does not work with a dog", told({"reach": [0, 0, 1]}))
        self.assertIn("six hex digits", told({}, {"color": "brown"}))
        self.assertNotIn("dog", told({"does": "sit"}, {"color": "4a4452"}))


if __name__ == "__main__":
    unittest.main()
