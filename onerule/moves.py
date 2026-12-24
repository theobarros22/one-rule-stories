"""Emotions, life-like idling, actions and props. Turns sheet entries into renderer objects.

Nothing here decides what happens in the story. The sheet does.
"""
import math
import random

from . import rig
from .paths import SKILL  # noqa: F401  (puts upstream's stage.py on the path)
from stage import blink, ground, hold, key, lin

STOCK_FACES = "caught doubt dry flat gasp grin idea laugh proud sly smile strain teeth tip wink".split()
RIG_FACES = ["sad", "worried", "crying"]
EMOTIONS = {
    "neutral": "flat", "happy": "smile", "tender": "tip", "laughing": "laugh", "proud": "proud",
    "sad": "sad", "crying": "crying", "worried": "worried", "surprised": "gasp", "idea": "idea",
    "nervous": "teeth", "straining": "strain", "suspicious": "caught", "sly": "sly", "ironic": "dry",
    "smug": "grin", "wink": "wink", "doubtful": "doubt",
}


def face(spec, t0):
    """'sad' or [["sad", 0], ["surprised", 1.2]] with times relative to the start of the shot."""
    def one(name):
        if name in EMOTIONS:
            return EMOTIONS[name]
        if name in STOCK_FACES:
            return name
        raise ValueError(f"unknown emotion {name!r}; use one of {sorted(EMOTIONS)}")
    if isinstance(spec, str):
        return one(spec)
    if len(spec) == 1:
        return one(spec[0][0])
    return hold(*[v for name, dt in spec for v in (round(t0 + dt, 3), one(name))])


# ---------------------------------------------------------------- screen geometry
def screen_right(az):
    return [math.cos(az), math.sin(az), 0.0]


def screen_side(az, a, b):
    """+1 if b is to the right of a on screen, -1 if left, 0 if nearly straight in depth."""
    r = screen_right(az)
    d, n = r[0] * (b[0] - a[0]) + r[1] * (b[1] - a[1]), math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    return 0 if abs(d) / n < 0.25 else (1 if d > 0 else -1)


def on_ground(world, x, y, h=0.0):
    return ground(x, y, h) if world == "street" else [x, y, h]


# ---------------------------------------------------------------- idle life
def wave(t0, t1, base, amount, period, phase):
    n = max(1, math.ceil((t1 - t0) / (period / 4)))
    return key(*[v for i in range(n + 1) for v in (
        round(t0 + i * period / 4, 3), base + amount * math.sin(math.pi * i / 2 + phase))])


def life(seed, t0, t1, gaze):
    """Irregular blinks and small gaze drift, repeatable for the same shot and character. A directed gaze is left as it is."""
    rnd = random.Random(seed)
    times, t = [], t0 + rnd.uniform(0.4, 1.8)
    while t < t1 + 0.5:
        times.append(round(t, 2))
        t += rnd.uniform(2.2, 4.6)
    return dict(blink=blink(*times) if times else 0, gaze=gaze if isinstance(gaze, dict) else wave(t0, t1, gaze, 0.08, rnd.uniform(4.5, 6.5), rnd.uniform(0, 6.28)))


# ---------------------------------------------------------------- actions
class Shot:
    """What one action needs to know about its shot."""

    def __init__(self, stage, id, world, t0, t1, az):
        self.stage, self.id, self.world, self.t0, self.t1, self.az = stage, id, world, t0, t1, az
        self.ground = "street" if world == "street" else "flat"

    def look(self, at, target):
        """(sideways, up or down) for the eyes. A sequence of targets becomes two channels; rig.py makes the head follow the eyes."""
        if isinstance(target, list) and target and isinstance(target[0], (tuple, list)):
            spots = [(self.t0 + dt, self._look(at, where)) for where, dt in target]
            if len(spots) == 1:
                return spots[0][1]

            def channel(i):
                rows = [spots[0][0], spots[0][1][i]]
                for (_, before), (t, after) in zip(spots, spots[1:]):
                    rows += [round(t, 3), before[i], round(t + 0.13, 3), after[i]]
                return key(*rows)
            return channel(0), channel(1)
        return self._look(at, target)

    def _look(self, at, target):
        if target in (None, "camera"):
            return 0.0, 0.0
        if target == "up":
            return 0.15, -0.9
        if target == "down":
            return 0.15, 0.8
        if target in ("left", "right"):
            side = 1 if target == "right" else -1
        else:
            side = screen_side(self.az, at, target)
        return 0.65 * side, 0.0

    def rig(self, who, model, expression, size, look, gaze, **kw):
        self.stage.add(rig=model, face=face(expression, self.t0), size=size, ground=self.ground, look=look,
                       **life(f"{self.id}/{who}", self.t0, self.t1, gaze), **kw)


def stand(s, who, model, at, expression, size=1.0, look=None, reach=None):
    side, gaze = s.look(at, look)
    s.rig(who, model, expression, size, side, gaze, action="stand", start=at[:2], t0=s.t0,
          **({"reach": reach} if reach else {}))


def floating(s, who, model, at, expression, size=1.0, look=None, lift=(0.0, 1.0), begin=0.0, reach=None):
    """The character leaves (or returns to) the ground: lift goes from lift[0] to lift[1] metres."""
    side, gaze = s.look(at, look)
    channel = key(s.t0 + begin, lift[0], s.t1, lift[1]) if lift[0] != lift[1] else lift[0]
    s.rig(who, model, expression, size, side, gaze, action="float", start=at[:2], t0=s.t0, lift=channel,
          tilt=wave(s.t0, s.t1, 0.0, 0.06, 3.4, 0.0), **({"reach": reach} if reach else {}))


def travel_on_foot(s, who, model, a, b, expression, action, size=1.0, begin=0.0, end=None, look=None):
    t0, t1 = s.t0 + begin, s.t0 + end if end else s.t1
    side = 0.7 * (screen_side(s.az, a, b) or 1)
    gaze = 0.0
    if look:
        side, gaze = s.look(a, look)
    s.rig(who, model, expression, size, side, gaze, action=action, start=a[:2], end=b[:2], t0=t0, t1=t1,
          **({"waits": True} if begin else {}))
    return s.stage.track(f"{s.id}_{who}", lin(t0, a, t1, b))


def sit(s, who, model, at, expression, size=1.0, look=None, facing="right", change=None, begin=0.0, bench=True):
    side, gaze = s.look(at, look)
    side = side or (0.45 if facing == "right" else -0.45)
    s.rig(who, model, expression, size, side, gaze, action="sit", start=at[:2], facing=facing, t0=s.t0 + begin,
          **({"change": change} if change else {}))
    if bench:
        right = screen_right(s.az)
        forward = right if facing == "right" else rig.mul(right, -1.0)
        x, y, z = rig.seat(model, at, forward, size, rig.ground_height(s.ground))
        floor, top = at[2], z - 0.05 * size
        yaw, across = math.atan2(forward[1], forward[0]), rig.cross(rig.Z, forward)
        s.stage.box([x, y, top - 0.025], [0.36 * size, 0.8 * size, 0.05], "8a5528", "wood", yaw=yaw)
        for d in (-0.33, 0.33):
            s.stage.box([x + across[0] * d * size, y + across[1] * d * size, (floor + top) / 2 - 0.02],
                        [0.3 * size, 0.06, max(0.04, top - floor - 0.05)], "5a3a22", "wood", yaw=yaw)


def pet(s, who, member, a, b, expression, action, look=None, facing="right", change=None, begin=0.0, end=None):
    """A dog. b is where it goes, for walk and run."""
    channels = {}
    if look is not None:
        channels["look"], gaze = s.look(a, look)
    else:
        gaze = 0.0
    t0, t1 = s.t0 + begin, s.t0 + end if end else s.t1
    s.stage.add(pet=member["model"], face=face(expression, s.t0), size=member.get("size", 1.0), ground=s.ground, action=action,
                start=a[:2], t0=t0, facing=facing, **life(f"{s.id}/{who}", s.t0, s.t1, gaze), **channels,
                **{k: member[k] for k in ("color", "collar") if k in member}, **({"change": change} if change else {}),
                **({"end": b[:2], "t1": t1, "waits": begin > 0} if b else {}))
    return s.stage.track(f"{s.id}_{who}", lin(t0, a, t1, b)) if b else None


def fall(s, who, model, at, expression, size=1.0, look=None, facing="right", begin=0.0):
    """Slips and lands sitting. `facing` is where the feet shoot to."""
    side, gaze = s.look(at, look)
    s.rig(who, model, expression, size, side, gaze, action="fall", start=at[:2], facing=facing, t0=s.t0 + begin)


def hug(s, a, b, center, face_a, face_b, size_a=1.0, size_b=1.0, begin=0.0):
    """a = (name, model) on the left of the screen, b on the right."""
    right = screen_right(s.az)
    camera = rig.cross(right, rig.Z)
    height = rig.ground_height(s.ground)

    def point(dx, toward, base):
        x, y = (base[i] + right[i] * dx + camera[i] * toward for i in (0, 1))
        return [x, y, height(y)]
    gap = 0.21 * (size_a + size_b) / 2
    pa, pb = point(-gap, 0, center), point(gap, -0.06, center)
    people = ((a, face_a, size_a, pa, b, size_b, pb, 1), (b, face_b, size_b, pb, a, size_a, pa, -1))
    for (who, model), expression, size, at, (_, other), other_size, other_at, side in people:
        chest = other_at[2] + (rig.STAND_HIP * rig.leg_scale(other) + 0.45 * rig.torso(other)) * other_size
        near = point(side * 0.15 * other_size, -0.16, other_at)
        far = point(side * 0.08 * other_size, -0.22, other_at)
        near[2], far[2] = chest + 0.10, chest - 0.02
        s.rig(who, model, expression, size, 0.5 * side, 0.0, action="hug", start=at[:2], t0=s.t0 + begin,
              face_dir=[right[0] * side, right[1] * side], hands=[far, near] if side > 0 else [near, far], tilt=0.14 * side)


# ---------------------------------------------------------------- props
class Drawer:
    """Draws a prop's parts around one point, scaled and moved together."""

    def __init__(self, stage, at, motion, scale):
        self.stage, self.at, self.motion, self.scale = stage, at, motion, scale

    def _point(self, offset):
        p = [a + o * self.scale for a, o in zip(self.at, offset)]
        return p if self.motion is None else {"base": p, "offset": self.motion}

    def ball(self, at, size, color, material="cel"):
        self.stage.ball(self._point(at), [v * self.scale for v in (size if isinstance(size, list) else [size] * 3)], color, material)

    def box(self, at, size, color, material="cel"):
        self.stage.box(self._point(at), [v * self.scale for v in size], color, material)

    def rod(self, a, b, radius, color, material="cel", r2=None):
        self.stage.rod(self._point(a), self._point(b), radius * self.scale, color, material, r2=r2 and r2 * self.scale)


def prop_key(d, color):
    d.rod((0, -0.02, 0.10), (0, 0.02, 0.10), 0.085, color)
    d.rod((0, -0.03, 0.10), (0, 0.03, 0.10), 0.04, "241b32", "cel")
    d.box((0, 0, -0.08), [0.035, 0.03, 0.22], color)
    d.box((0.045, 0, -0.16), [0.07, 0.03, 0.03], color)
    d.box((0.04, 0, -0.10), [0.05, 0.03, 0.03], color)


def prop_hat(d, color):
    d.rod((0, 0, 0), (0, 0, 0.03), 0.24, color, "cel")
    d.rod((0, 0, 0.03), (0, 0, 0.21), 0.14, color, "cel", r2=0.12)
    d.rod((0, 0, 0.03), (0, 0, 0.075), 0.145, "241b32", "cel")


def prop_shoe(d, color):
    d.ball((0.08, 0, 0.05), [0.12, 0.07, 0.06], color)
    d.box((-0.06, 0, 0.09), [0.13, 0.12, 0.16], color)
    d.box((0.02, 0, -0.01), [0.32, 0.14, 0.035], "fffdfa")


def prop_ball(d, color):
    d.ball((0, 0, 0), 0.16, color)
    d.ball((-0.05, -0.12, 0.06), [0.04, 0.03, 0.04], "fffdfa")


def prop_suitcase(d, color):
    d.box((0, 0, 0.14), [0.38, 0.14, 0.27], color)
    for dx in (-0.11, 0.11):
        d.box((dx, -0.075, 0.14), [0.03, 0.01, 0.27], "5a3a22")
    d.box((0, 0, 0.29), [0.13, 0.03, 0.05], "241b32")


def prop_light(d, color):
    d.ball((0, 0, 0), 0.11, color, "glow")


def prop_box(d, color):
    d.box((0, 0, 0.2), [0.4, 0.4, 0.4], color, "wood")


def prop_table(d, color):
    d.box((0, 0, 0.62), [0.7, 0.45, 0.04], color, "wood")
    for dx in (-0.3, 0.3):
        for dy in (-0.17, 0.17):
            d.rod((dx, dy, 0), (dx, dy, 0.6), 0.025, "5a3a22", "wood")


PROPS = {"key": (prop_key, "ffbb19"), "hat": (prop_hat, "3f6fb5"), "shoe": (prop_shoe, "d94a3a"),
         "ball": (prop_ball, "ff6035"), "suitcase": (prop_suitcase, "b5763d"), "light": (prop_light, "ffd76a"),
         "box": (prop_box, "b5763d"), "table": (prop_table, "8a5528")}


def place_prop(s, index, kind, at, height=(0.0, 0.0), color=None, bob=False, begin=0.0, size=1.0):
    """height = metres above the ground at the start and end of the shot."""
    draw, default = PROPS[kind]
    rnd = random.Random(f"{s.id}/{kind}/{index}")
    motion = None
    if bob or height[0] != height[1]:
        steps = max(2, math.ceil((s.t1 - s.t0) / 0.25))
        phase, rows = rnd.uniform(0, 6.28), []
        for i in range(steps + 1):
            t = s.t0 + (s.t1 - s.t0) * i / steps
            h = height[0] + (height[1] - height[0]) * rig.ease(s.t0 + begin, s.t1, t)
            swing = 0.06 if bob else 0.0
            rows += [round(t, 4), [0.5 * swing * math.sin(1.1 * t + phase), 0.0, h + swing * math.sin(1.8 * t + phase)]]
        motion = lin(*rows)
    elif height[0]:
        at = [at[0], at[1], at[2] + height[0]]
    draw(Drawer(s.stage, at, motion, size), color or default)
