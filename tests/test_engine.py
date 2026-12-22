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

from onerule import pack, rig, scene, sheet as sh, sound, study, voice

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = sorted(ROOT.glob("examples/*/sheet.json"))
RIGHT = [1.0, 0.0, 0.0]


def value(x, t):
    return x if isinstance(x, (int, float, list)) else 0.0


class Skeleton(unittest.TestCase):
    def rigs(self):
        for who in ("edd", "fay"):
            for action in ("walk", "run"):
                yield dict(rig=who, action=action, start=[-1, 13], end=[1.5, 13], t0=0, t1=1.6 if action == "run" else 3.2, ground="street")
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
        for action in ("walk", "run"):
            o = dict(rig="edd", action=action, start=[-1, 13], end=[1.5, 13], t0=0, t1=1.6 if action == "run" else 3.2, ground="street")
            gait, checked = rig.Gait(o), 0
            for i in range(1, 44):
                for k in (0, 1):
                    a, b = gait.phase((i - 1) / 30, k), gait.phase(i / 30, k)
                    if math.floor(a) == math.floor(b) and b % 1 < 0.5 * gait.g["contact"]:
                        p, q = (rig.pose(o, t / 30, RIGHT, value)[3 * (6 + k):3 * (7 + k)] for t in (i - 1, i))
                        self.assertLess(math.dist(p[:2], q[:2]), 0.02, f"{action} frame {i}")
                        checked += 1
            self.assertGreater(checked, 3)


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


if __name__ == "__main__":
    unittest.main()
