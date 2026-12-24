"""The skeleton: fixed-length bones, two-bone IK and feet that stay where they land.

A "rig" object in the shot list describes an ACTION; this module turns it into joints for any time t.
All motion here is procedural. No motion-capture data ships with the project.

  {"rig": "edd", "face": "sad", "action": "walk", "start": [x, y], "end": [x, y], "t0": 0, "t1": 3,
   "ground": "street", "size": 1, "look": 0.7, "gaze": 0, "blink": {...}}

Units follow the renderer: a size-1 character has its hips about 0.69 above the ground.
"""
import math

THIGH = SHIN = 0.36
UPPER_ARM, FOREARM = 0.27, 0.25
FOOT = 0.075
ANKLE = 0.021
LEG_SCALE = {"fay": 1.26}
TORSO = {"fay": 0.639}
STAND_HIP = 0.69
SIT_HIP = 0.40
SIT_BACK = 0.30
FALL_SECONDS = 0.9
SETTLE = 0.3  # seconds between standing still and walking, and back
HEAD_DELAY = 0.15  # the eyes arrive first, then the head and the chest
Z = [0.0, 0.0, 1.0]

# contact: share of the cycle each foot spends on the ground
GAITS = {
    "walk": dict(rate=2.0, contact=0.62, hip=0.675, bounce=0.018, lean=0.06, lift=0.10, swing=0.13, arm=0.38),
    "run": dict(rate=3.0, contact=0.36, hip=0.635, bounce=0.032, lean=0.30, lift=0.30, swing=0.24, arm=0.30),
    # running scared: high knees, arms out and flailing, the torso thrown from side to side
    "flee": dict(rate=3.0, contact=0.33, hip=0.62, bounce=0.05, lean=0.40, lift=0.44, swing=0.26, arm=0.20, open=0.17, sway=0.13),
}


def add(*vs): return [sum(c) for c in zip(*vs)]
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def mul(a, s): return [c * s for c in a]
def dot(a, b): return sum(p * q for p, q in zip(a, b))
def lerp(a, b, f): return [a[i] + (b[i] - a[i]) * f for i in range(3)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def norm(a):
    return mul(a, 1 / (math.sqrt(dot(a, a)) or 1e-9))


def ease(a, b, x):
    x = max(0.0, min(1.0, (x - a) / (b - a)))
    return x * x * (3 - 2 * x)


def leg_scale(who): return LEG_SCALE.get(who, 1.0)
def torso(who): return TORSO.get(who, 0.608)


def ground_height(name):
    if name == "street":
        from stage import road
        return road
    return lambda y: 0.0


def two_bone(root, goal, a, b, pole):
    """Law-of-cosines IK in 3D. Near full reach the distance eases in exponentially, so joints never snap."""
    line = sub(goal, root)
    dist = math.sqrt(dot(line, line)) or 1e-6
    reach = a + b
    soft = 0.07 * reach
    if dist > reach - soft:
        dist_used = reach - soft * math.exp(-(dist - (reach - soft)) / soft)
    else:
        dist_used = dist
    dist_used = min(max(dist_used, abs(a - b) + 1e-3), reach - 1e-5)
    along = mul(line, 1 / dist)
    x = (a * a - b * b + dist_used ** 2) / (2 * dist_used)
    height = math.sqrt(max(0.0, a * a - x * x))
    side = sub(pole, mul(along, dot(pole, along)))
    side = norm(side) if dot(side, side) > 1e-9 else norm(cross(along, Z))
    return add(root, mul(along, x), mul(side, height)), add(root, mul(along, dist_used))


class Gait:
    """Walk and run. Foot k is planted while frac(phase) < contact, and its position is computed once per step."""

    def __init__(self, o):
        self.g = GAITS[o["action"]]
        self.size, self.legs = o.get("size", 1.0), leg_scale(o["rig"])
        self.rate = o.get("rate", self.g["rate"])
        self.t0, self.t1 = o["t0"], o["t1"]
        self.start, self.end = o["start"], o["end"]
        self.height = ground_height(o.get("ground"))
        self.forward = norm([self.end[0] - self.start[0], self.end[1] - self.start[1], 0.0])
        self.left = cross(Z, self.forward)

    def xy(self, t):
        f = (t - self.t0) / (self.t1 - self.t0)
        return [self.start[i] + (self.end[i] - self.start[i]) * f for i in (0, 1)]

    def phase(self, t, k):
        return self.rate / 2 * (t - self.t0) + k / 2

    def footprint(self, step, k):
        middle = self.t0 + (step - k / 2 + self.g["contact"] / 2) * 2 / self.rate
        x, y = self.xy(middle)
        off = (0.07 if k == 0 else -0.07) * self.size
        x, y = x + self.left[0] * off, y + self.left[1] * off
        return [x, y, self.height(y) + ANKLE * self.size]

    def roll(self, spot, amount):
        """Heel lifts while the toe stays on the ground."""
        length, a = FOOT * self.size, 0.75 * amount
        toe = add(spot, mul(self.forward, length))
        return add(toe, mul(self.forward, -length * math.cos(a)), mul(Z, length * math.sin(a))), toe

    def foot(self, t, k):
        phase = self.phase(t, k)
        step = math.floor(phase)
        f, contact = phase - step, self.g["contact"]
        if f < contact:
            return self.roll(self.footprint(step, k), ease(0.55, 1.0, f / contact))
        s = (f - contact) / (1 - contact)
        ankle = lerp(self.roll(self.footprint(step, k), 1.0)[0], self.footprint(step + 1, k), ease(0, 1, s))
        ankle[2] += self.g["lift"] * self.size * math.sin(math.pi * s ** 0.8)
        a = 0.75 * (1 - s) ** 1.5 - 0.25 * s * math.sin(math.pi * s)
        length = FOOT * self.size
        return ankle, add(ankle, mul(self.forward, length * math.cos(a)), mul(Z, -length * math.sin(a)))

    def hips(self, t):
        x, y = self.xy(t)
        beat = 2 * math.pi * (self.rate * (t - self.t0) - self.g["contact"])
        return [x, y, self.height(y) + self.size * self.legs * (self.g["hip"] - self.g["bounce"] * math.cos(beat))]


def facing(o, right):
    """World direction the body faces. 'left'/'right' are screen directions."""
    if "face_dir" in o:
        return norm([*o["face_dir"], 0.0])
    return mul(right, -1.0) if o.get("facing") == "left" else right


def seat(who, at, forward, size, height):
    """Hip position when seated, so the caller can put a bench under it."""
    x, y = at[0] - forward[0] * SIT_BACK * size, at[1] - forward[1] * SIT_BACK * size
    return [x, y, height(at[1]) + SIT_HIP * size * (1 + (leg_scale(who) - 1) * 0.5)]


def between(a, b, f, who, size):
    """From pose a to pose b. Knees and elbows are solved again, so no bone changes length, and a foot that has to move takes a small step."""
    p, q = ([flat[3 * i:3 * i + 3] for i in range(16)] for flat in (a, b))
    m = [lerp(u, v, f) for u, v in zip(p, q)]
    m[1] = add(m[0], mul(norm(sub(m[1], m[0])), torso(who) * size))
    for k in (0, 1):
        up = mul(Z, min(0.07 * size, 0.35 * math.dist(p[6 + k], q[6 + k])) * math.sin(math.pi * f))
        m[6 + k], m[8 + k] = add(m[6 + k], up), add(m[8 + k], up)
    legs = leg_scale(who)
    for root, joint, tip, upper, lower in ((2, 4, 6, THIGH * legs, SHIN * legs), (10, 12, 14, UPPER_ARM, FOREARM)):
        for k in (0, 1):
            bend = lerp(*(norm(sub(v[joint + k], lerp(v[root + k], v[tip + k], 0.5))) for v in (p, q)), f)
            m[joint + k], end = two_bone(m[root + k], m[tip + k], upper * size, lower * size, bend)
            if tip == 6:
                m[8 + k] = add(m[8 + k], sub(end, m[6 + k]))
            m[tip + k] = end
    return [c for v in m for c in v] + b[48:]


def pose(o, t, right, value):
    """54 floats for rigShot(). Whoever walks or runs stands still after 't1' (and before 't0', if it 'waits')
    and eases in and out of it."""
    if o.get("action") in GAITS:
        still = {k: v for k, v in o.items() if k != "action"}
        if o.get("waits") and t < o["t0"] + SETTLE:
            f = ease(0, SETTLE, t - o["t0"])
            if f == 0:
                return _pose(still, t, right, value)
            return between(_pose(still, t, right, value), _pose(o, t, right, value), f, o["rig"], o.get("size", 1.0))
        if o["t1"] <= t < o["t1"] + SETTLE:
            f = 1 - (1 - (t - o["t1"]) / SETTLE) ** 2.2  # arrives fast, then brakes
            last = _pose(o, o["t1"] - 1e-3, right, value)
            return between(last, _pose(o, t, right, value), f, o["rig"], o.get("size", 1.0))
    return _pose(o, t, right, value)


def _pose(o, t, right, value):
    """right = screen-right on the ground; value(x, t) samples a keyed channel."""
    who, s, action = o["rig"], o.get("size", 1.0), o.get("action", "stand")
    legs, camera = leg_scale(who), cross(right, Z)
    t0 = o.get("t0", 0.0)
    lean, swing, arm = 0.02, [0.0, 0.0], dict(swing=0.0, arm=0.40)
    forward, dangle = right, 0.0
    if action in GAITS and t < o["t1"]:
        gait = Gait(o)
        hips, forward = gait.hips(t), gait.forward
        feet = [gait.foot(t, 0), gait.foot(t, 1)]
        arm = gait.g
        lean = arm["lean"] + 0.03 * math.cos(2 * math.pi * gait.rate * (t - t0))
        swing = [-math.cos(2 * math.pi * gait.phase(t, k) + 0.4) for k in (0, 1)]
    else:
        height = ground_height(o.get("ground"))
        x, y = o["end"] if action in GAITS else o["start"]
        if "end" in o:  # knees keep bending the way the person walks
            forward = norm([o["end"][0] - o["start"][0], o["end"][1] - o["start"][1], 0.0])
        floor = height(y)
        lift = value(o.get("lift", 0.0), t)
        dangle = ease(0.0, 0.25, lift)
        breath = 0.006 * math.sin(2.1 * t + x)
        hips = [x, y, floor + lift + s * (STAND_HIP * legs + breath)]
        feet = []
        for k, side in enumerate((-1, 1)):
            sway = dangle * 0.05 * math.sin(1.7 * t + 1.3 * k)
            ankle = add([x, y, floor + lift + ANKLE * s], mul(right, (side * (0.09 - 0.03 * dangle) + sway) * s),
                        mul(Z, dangle * (0.03 + 0.03 * k) * s))
            feet.append((ankle, add(ankle, mul(right, side * 0.06 * s * (1 - 0.5 * dangle)), mul(Z, -0.04 * s * dangle))))
        if action == "sit":
            forward = facing(o, right)
            down = {None: 1.0, "sit": ease(t0, t0 + 0.9, t), "stand": 1 - ease(t0, t0 + 0.9, t)}[o.get("change")]
            hips = lerp(hips, seat(who, [x, y], forward, s, height), down)
            lean = 0.04 + 0.45 * math.sin(math.pi * down)
            feet = []
            for side in (-1, 1):
                ankle = add([x, y, floor + ANKLE * s], mul(right, side * 0.07 * s), mul(camera, 0.03 * side * s))
                feet.append((ankle, add(ankle, mul(forward, FOOT * s))))
        elif action == "fall":
            forward = facing(o, right)
            slip, down = ease(t0, t0 + 0.22, t), ease(t0 + 0.14, t0 + 0.5, t)
            bounce = 0.07 * math.sin(math.pi * ease(t0 + 0.5, t0 + 0.74, t))
            hips = add(lerp(hips, [x, y, floor + 0.11 * s], down * down), mul(forward, -0.26 * s * down), mul(Z, bounce * s))
            lean = 0.02 - 0.62 * slip + 0.3 * ease(t0 + 0.46, t0 + FALL_SECONDS, t)
            feet = []
            for k, side in enumerate((-1, 1)):  # the feet shoot forward first, one higher than the other, then the heels land
                kick = math.sin(math.pi * ease(t0, t0 + 0.62 + 0.08 * k, t)) * (0.30 + 0.12 * k)
                ankle = add([x, y, floor + (ANKLE + kick) * s], mul(right, side * 0.09 * s * (1 - slip)), mul(camera, 0.07 * side * s * slip),
                            mul(forward, (0.27 + 0.05 * k) * s * slip))
                toe = 0.3 * slip + 1.0 * down
                feet.append((ankle, add(ankle, mul(forward if slip else mul(right, side), FOOT * s * math.cos(toe)), mul(Z, FOOT * s * math.sin(toe)))))
        elif action == "hug":
            forward = norm([*o["face_dir"], 0.0])
            lean = -0.14 * ease(t0, t0 + 0.6, t)  # heads are large: torsos lean away so they do not intersect
    up = norm(add(mul(Z, math.cos(lean)), mul(forward, math.sin(lean))))
    if arm.get("sway"):
        up = norm(add(up, mul(right, arm["sway"] * math.sin(2 * math.pi * gait.phase(t, 0)))))
    neck = add(hips, mul(up, torso(who) * s))
    hip = [add(hips, mul(right, side * 0.06 * s), mul(camera, 0.031 * s)) for side in (-1, 1)]
    knees, ankles, toes = [], [], []
    for k in (0, 1):
        ankle, toe = feet[k]
        knee, end = two_bone(hip[k], ankle, THIGH * s * legs, SHIN * s * legs, add(forward, mul(camera, 0.15)))
        knees.append(knee)
        ankles.append(end)
        toes.append(add(toe, sub(end, ankle)))
    across = norm(sub(mul(right, math.cos(lean)), mul(Z, math.sin(lean) * dot(forward, right))))
    shoulders, elbows, hands = [], [], []
    for k, side in enumerate((-1, 1)):
        shoulder = add(lerp(hips, neck, 0.807), mul(across, side * 0.153 * s), mul(camera, 0.045 * s))
        goal = add(shoulder, mul(Z, -s * (arm["arm"] - 0.10 * max(swing[k], 0.0))),
                   mul(forward, s * arm["swing"] * swing[k]), mul(right, side * (0.05 + 0.17 * dangle) * s),
                   mul(Z, 0.16 * dangle * s))
        pole = add(mul(forward, -1.0), mul(Z, -0.4))
        if arm.get("open"):
            out = side * (1 if dot(forward, right) >= 0 else -1)  # up on the way out, down on the way in: the hand never crosses the shoulder
            goal = add(goal, mul(right, side * arm["open"] * s), mul(Z, 0.22 * s * swing[k] * out))
            # The arm sweeps through every direction of the screen. A pole in that plane made the elbow change side in one frame.
            pole = add(mul(forward, -0.5), mul(Z, -0.8), mul(camera, 0.9))
        if action == "fall":  # the arms fly up, then catch the ground behind the body
            thrown = add(shoulder, mul(right, side * 0.30 * s), mul(Z, 0.34 * s))
            caught = add(hips, mul(forward, -0.30 * s), mul(right, side * 0.06 * s), mul(camera, side * 0.14 * s))
            caught[2] = floor + 0.03 * s
            goal = lerp(lerp(goal, thrown, slip), caught, ease(t0 + 0.32, t0 + 0.54, t))
        if action == "sit":
            goal = lerp(goal, add(knees[k], mul(Z, 0.05 * s)), 0.85 * down)
        reach = o.get("reach")
        if reach and (reach["hand"] == "both" or reach["hand"] == ("left", "right")[k]):
            w = ease(reach["at"], reach["at"] + 0.4, t)
            goal = lerp(goal, value(reach["to"], t), w)
        if action == "hug":
            w = ease(t0, t0 + 0.6, t)
            goal = lerp(goal, o["hands"][k], w)
            pole = lerp(pole, add(mul(Z, -0.4), mul(right, side * 0.5), mul(camera, -1.0)), w)
        elbow, hand = two_bone(shoulder, goal, UPPER_ARM * s, FOREARM * s, pole)
        shoulders.append(shoulder)
        elbows.append(elbow)
        hands.append(hand)
    points = [hips, neck, *hip, *knees, *ankles, *toes, *shoulders, *elbows, *hands]
    return [c for p in points for c in p] + [s] + [value(o.get(k, 0.0), t) for k in ("look", "gaze", "blink", "tilt")] \
        + [value(o.get("look", 0.0), t - HEAD_DELAY)]


def bone_lengths(flat):
    p = [flat[3 * i:3 * i + 3] for i in range(16)]
    return {name: [math.dist(p[a + k], p[b + k]) for k in (0, 1)]
            for name, a, b in (("thigh", 2, 4), ("shin", 4, 6), ("upper_arm", 10, 12), ("forearm", 12, 14))}
