"""The dog: a body made of balls and rods, so it reads the same from every angle. It stands, sits, walks and runs.

A "pet" object in the shot list describes an ACTION, like a "rig" does. shapes() turns it into the renderer's shapes for any time t:

  {"pet": "dog", "face": "smile", "action": "walk", "start": [x, y], "end": [x, y], "t0": 0, "t1": 3, "ground": "street",
   "size": 1, "color": "d9a05c", "collar": "3f86c9", "look": 0.7, "gaze": 0, "blink": {...}}

A size-1 dog is about 0.75 m tall with its head up. Feet stay where they land, as in rig.py.
"""
import math

from .rig import SETTLE, Z, add, cross, ease, ground_height, lerp, mul, norm, two_bone

PETS = ("dog",)
ACTIONS = ("stand", "sit", "walk", "run")
SCALE = 0.42  # how high the camera aims, compared with a person of the same size
HAPPY = {"smile", "laugh", "proud", "grin", "idea", "wink", "tip"}
SAD = {"sad", "crying", "worried", "doubt", "strain", "teeth", "caught"}
CREAM, DARK, TONGUE, TAG = "fff0d4", "241b32", "f0708a", "ffcf4a"
LEG = 0.19  # each of the two bones
# stride in metres for one full cycle, share of the cycle a paw is on the ground, how high it lifts, bounce of the body
GAITS = {"walk": dict(stride=0.62, contact=0.6, lift=0.06, bounce=0.008), "run": dict(stride=1.15, contact=0.38, lift=0.13, bounce=0.035)}
# front left, front right, back left, back right: where on the body, which side, when in the cycle (opposite corners move together)
PAWS = ((0.17, -1, 0.0), (0.17, 1, 0.5), (-0.19, -1, 0.5), (-0.19, 1, 0.0))


def _shade(color, k):
    return "".join(f"{round(int(color[i:i + 2], 16) * k):02x}" for i in (0, 2, 4))


def _still(o, t, forward, side, at, down):
    """(hips, chest, paws), standing or sitting; down goes from 0 to 1."""
    s, height = o.get("size", 1.0), ground_height(o.get("ground"))

    def spot(along, across, up):
        x, y = (at[i] + (forward[i] * along + side[i] * across) * s for i in (0, 1))
        return [x, y, height(y) + up * s]
    breath = 0.005 * math.sin(2.6 * t + at[0])
    hips = lerp(spot(-0.19, 0, 0.35), spot(-0.13, 0, 0.15), down)
    chest = lerp(spot(0.17, 0, 0.36 + breath), spot(0.09, 0, 0.38 + breath), down)
    paws = [lerp(spot(along, 0.075 * k, 0.035), spot(0.14 if along > 0 else 0.03, (0.07 if along > 0 else 0.15) * k, 0.035), down)
            for along, k, _ in PAWS]
    return hips, chest, paws


class Gait:
    def __init__(self, o, forward, side):
        self.g, self.s, self.forward, self.side = GAITS[o["action"]], o.get("size", 1.0), forward, side
        self.start, self.end, self.t0, self.t1 = o["start"], o["end"], o["t0"], o["t1"]
        self.height = ground_height(o.get("ground"))
        distance = math.hypot(self.end[0] - self.start[0], self.end[1] - self.start[1])
        # at least one step every 0.7 s: a very slow dog takes shorter steps instead of floating
        self.rate = max(distance / (self.t1 - self.t0) / (self.g["stride"] * self.s), 0.7)

    def xy(self, t):
        f = (t - self.t0) / (self.t1 - self.t0)
        return [self.start[i] + (self.end[i] - self.start[i]) * f for i in (0, 1)]

    def _print(self, step, along, across, shift):
        """Where a paw is during its whole contact: under the leg at the middle of it."""
        x, y = self.xy(self.t0 + (step - shift + self.g["contact"] / 2) / self.rate)
        x, y = (v + (self.forward[i] * along + self.side[i] * across) * self.s for i, v in enumerate((x, y)))
        return [x, y, self.height(y) + 0.035 * self.s]

    def pose(self, t):
        x, y = self.xy(t)
        beat = self.rate * (t - self.t0)
        rise = self.g["bounce"] * math.cos(4 * math.pi * beat)
        rock = 0.6 * self.g["bounce"] * math.sin(4 * math.pi * beat)
        hips, chest = ([x + self.forward[0] * a * self.s, y + self.forward[1] * a * self.s, self.height(y) + h * self.s]
                       for a, h in ((-0.19, 0.34 + rise - rock), (0.17, 0.355 + rise + rock)))
        paws = []
        for along, k, shift in PAWS:
            phase = beat + shift
            step = math.floor(phase)
            f, contact = phase - step, self.g["contact"]
            here = self._print(step, along, 0.075 * k, shift)
            if f >= contact:
                u = (f - contact) / (1 - contact)
                here = add(lerp(here, self._print(step + 1, along, 0.075 * k, shift), ease(0, 1, u)),
                           mul(Z, self.g["lift"] * self.s * math.sin(math.pi * u)))
            paws.append(here)
        return hips, chest, paws


def pose(o, t, right):
    """(hips, chest, four paws, forward, across the body, how much it sits, how much it moves)"""
    s, camera = o.get("size", 1.0), cross(right, Z)
    if o["action"] in GAITS:
        forward = norm([o["end"][0] - o["start"][0], o["end"][1] - o["start"][1], 0.0])
        side = cross(Z, forward)
        moving = ease(o["t0"], o["t0"] + SETTLE, t) if o.get("waits") else 1.0
        moving *= 1 - ease(o["t1"], o["t1"] + SETTLE, t)
        going = Gait(o, forward, side).pose(min(max(t, o["t0"]), o["t1"]))
        if moving == 1:
            return *going, forward, side, 0.0, 1.0
        rest = _still(o, t, forward, side, o["start"] if t < (o["t0"] + o["t1"]) / 2 else o["end"], 0.0)
        paws = [add(lerp(a, b, moving), mul(Z, min(0.05 * s, 0.3 * math.dist(a, b)) * math.sin(math.pi * moving))) for a, b in zip(rest[2], going[2])]
        return lerp(rest[0], going[0], moving), lerp(rest[1], going[1], moving), paws, forward, side, 0.0, moving
    turn = -1.0 if o.get("facing") == "left" else 1.0
    down = 0.0
    if o["action"] == "sit":
        rise = ease(o["t0"], o["t0"] + 0.6, t)
        down = {None: 1.0, "sit": rise, "stand": 1 - rise}[o.get("change")]
    # sitting, it turns its chest to the viewer; standing, it shows its side
    forward = norm(add(mul(right, turn * (1 - 0.45 * down)), mul(camera, 0.25 + 0.6 * down)))
    side = cross(Z, forward)
    return *_still(o, t, forward, side, o["start"], down), forward, side, down, 0.0


def shapes(o, t, right, value):
    s, camera = o.get("size", 1.0), cross(right, Z)
    coat, collar = o.get("color", "d9a05c"), o.get("collar", "3f86c9")
    dark = _shade(coat, 0.62)
    mood = value(o["face"], t)
    glad, low = mood in HAPPY, 1.0 if mood in SAD else 0.0
    hips, chest, paws, forward, side, down, moving = pose(o, t, right)
    out = []

    def ball(at, r, color, material="cel"):
        out.append(dict(shape="ball", at=at, size=[r * s] * 3, color="#" + color, material=material))

    def rod(a, b, r, color, r2=None):
        out.append(dict(shape="cylinder", at=a, end=b, size=[r * s, (r if r2 is None else r2) * s, 0.01], color="#" + color, material="cel"))

    # body
    rod(hips, chest, 0.125, coat, 0.135)
    ball(hips, 0.128, coat)
    ball(chest, 0.138, coat)
    ball(add(chest, mul(forward, 0.055 * s), mul(Z, -0.03 * s)), 0.105, CREAM)
    # legs: the front ones bend back at the knee, the back ones bend forward
    for (along, k, _), paw in zip(PAWS, paws):
        front = along > 0
        root = add(chest if front else hips, mul(side, 0.07 * k * s), mul(Z, (-0.05 if front else -0.02) * s))
        knee, end = two_bone(root, paw, LEG * s, LEG * s, add(mul(forward, -1.0 if front else 1.0), mul(side, 0.6 * k * down)))
        if not front:
            ball(lerp(root, knee, 0.35), 0.085, coat)
        rod(root, knee, 0.052, coat, 0.043)
        ball(knee, 0.043, coat)
        rod(knee, end, 0.043, coat, 0.036)
        ball(add(end, mul(forward, 0.018 * s)), 0.048, CREAM)
    # tail: wags when it is glad, hangs when it is sad
    base = add(hips, mul(forward, -0.10 * s), mul(Z, 0.05 * s))
    wag = (0.55 * math.sin(2 * math.pi * 2.6 * t) if glad else 0.12 * math.sin(2 * math.pi * 0.7 * t)) * (1 - low)
    for i in range(4):
        up = (0.35 + 0.32 * i) * (1 - low) - 0.9 * low * (1 - 0.25 * i) + (0.25 * down * (1 - low))
        tip = add(base, mul(norm(add(mul(forward, -1.0), mul(side, wag * (0.5 + 0.4 * i)), mul(Z, up))), 0.075 * s))
        rod(base, tip, 0.040 - 0.004 * i, coat if i < 3 else CREAM, 0.036 - 0.004 * i)
        ball(tip, 0.037 - 0.003 * i, coat if i < 3 else CREAM)
        base = tip
    # head: turned on screen between the viewer and where it is going or looking
    way = forward[0] * right[0] + forward[1] * right[1]
    look = value(o.get("look", 0.0), t)
    yaw = (1.25 * look if look else 0.75 * way * (1 - 0.65 * down)) if o.get("look") is not None else 0.75 * way * (1 - 0.65 * down)
    nod = -0.22 * value(o.get("gaze", 0.0), t) - 0.22 * low + 0.03 * math.sin(2 * math.pi * 1.4 * t) * moving
    N = norm(add(mul(camera, math.cos(yaw)), mul(right, math.sin(yaw)), mul(Z, nod)))
    R = norm(cross(Z, N))
    U = cross(N, R)
    head = add(chest, mul(forward, (0.10 - 0.05 * down) * s), mul(Z, (0.27 - 0.07 * low) * s))
    rod(chest, head, 0.095, coat, 0.10)
    neck = lerp(chest, head, 0.5)
    ball(neck, 0.112, collar)
    ball(add(neck, mul(N, 0.10 * s), mul(Z, -0.055 * s)), 0.028, TAG)

    def on(r, u, n):
        return add(head, mul(R, r * s), mul(U, u * s), mul(N, n * s))
    ball(head, 0.17, coat)
    for k in (-1, 1):  # ears hang from the top corners of the head
        root, tip = on(0.13 * k, 0.09, -0.02), on((0.215 - 0.03 * low) * k, -0.09 - 0.03 * low, 0.0)
        rod(root, tip, 0.042, dark, 0.062)
        ball(root, 0.044, dark)
        ball(tip, 0.063, dark)
    ball(on(0, -0.055, 0.12), 0.085, CREAM)
    ball(on(0, -0.02, 0.205), 0.032, DARK, "face")
    if glad:
        ball(on(0, -0.125, 0.165), 0.032, TONGUE)
        ball(on(0, -0.15, 0.168), 0.027, TONGUE)
    closed = min(1.0, max(0.0, value(o.get("blink", 0.0), t)))
    for k in (-1, 1):
        if closed > 0.5:
            out.append(dict(shape="cylinder", at=on(0.045 * k, 0.045, 0.168), end=on(0.09 * k, 0.045, 0.152), size=[0.008 * s, 0.008 * s, 0.01], color="#" + DARK, material="face"))
        else:
            ball(on(0.068 * k, 0.045, 0.15), 0.027, DARK, "face")
            ball(on(0.076 * k, 0.057, 0.172), 0.0085, "ffffff", "face")
        if low:
            out.append(dict(shape="cylinder", at=on(0.035 * k, 0.108, 0.142), end=on(0.095 * k, 0.085, 0.13), size=[0.009 * s, 0.009 * s, 0.01], color="#" + dark, material="face"))
    return out
