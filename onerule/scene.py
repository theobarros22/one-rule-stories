"""Sheet -> renderer scene. Camera, actors and props for every shot, in 9:16 and 16:9."""
import math

from . import moves, pets
from .rig import FALL_SECONDS
from .sheet import ANGLES, FRAMINGS, HEIGHTS, LIGHT, MOVING, SheetError, timing
from stage import Stage, camera, key, travel


def _pair(v, default):
    v = default if v is None else v
    return tuple(v) if isinstance(v, (list, tuple)) else (v, v)


def build(sheet, words=None):
    starts, duration, words = timing(sheet, words)
    stage = Stage(sheet["shots"][0]["world"], duration, primary="9:16")
    stage.blurred = []  # [start, end] of the moments drawn with motion blur
    stage.dark = []  # shots where the light goes away, except around whoever the camera looks at
    for i, shot in enumerate(sheet["shots"]):
        t0 = starts[i]
        t1 = starts[i + 1] if i + 1 < len(starts) else duration
        _shot(stage, sheet, i, shot, t0, t1)
    return stage, starts, duration, words


def _shot(stage, sheet, index, shot, t0, t1):
    world, az = shot["world"], ANGLES[shot.get("angle", "front")]
    stage.world = world
    stage.clear()
    s = moves.Shot(stage, shot["id"], world, t0, t1, az)

    def where(name, entry=None):
        p, e = sheet["places"][name], entry or {}
        return moves.on_ground(world, p["x"] + e.get("dx", 0.0), p["y"] + e.get("dy", 0.0))

    actors = shot.get("actors", [])
    # positions first, so that anyone can look at anyone
    at = {}
    for a in actors:
        at[a["who"]] = where(a.get("at") or a["from"], a)
        if a.get("does") == "hug":
            at[a["with"]] = at[a["who"]]
    tracks, lifts, fast = {}, {}, []
    for a in actors:
        who, does, spot = a["who"], a.get("does", "stand"), at[a["who"]]
        member = sheet["cast"][who]
        model, size = member["model"], member.get("size", 1.0)
        mood = a.get("emotion", shot["emotion"])
        look = a.get("look")

        def target(name):
            return at.get(name) or (where(name) if name in sheet["places"] else name)
        look = [[target(name), dt] for name, dt in look] if isinstance(look, list) else target(look)
        begin = a.get("begin", 0.0)
        reach = None
        if a.get("reach"):
            r = a["reach"]
            right = moves.screen_right(az)
            reach = dict(hand=r.get("hand", "right"), at=t0 + r.get("begin", 0.0),
                         to=[spot[0] + right[0] * r.get("side", 0.5), spot[1] + right[1] * r.get("side", 0.5) - 0.1,
                             spot[2] + r.get("up", 1.7) * size])
        if model in pets.PETS:
            going = where(a["to"], a) if does in MOVING else None
            tracks[who] = moves.pet(s, who, member, spot, going, mood, does, look, a.get("facing", "right"), a.get("change"), begin, a.get("end"))
            if not going:
                del tracks[who]
            elif does == "run":
                fast.append([t0 + begin, t0 + a["end"] if a.get("end") else t1])
        elif does in MOVING:
            tracks[who] = moves.travel_on_foot(s, who, model, spot, where(a["to"], a), mood, does, size, begin, a.get("end"), look)
            if does != "walk":
                fast.append([t0 + begin, t0 + a["end"] if a.get("end") else t1])
        elif does == "fall":
            moves.fall(s, who, model, spot, mood, size, look, a.get("facing", "right"), begin)
            fast.append([t0 + begin, min(t1, t0 + begin + FALL_SECONDS)])
        elif does == "sit":
            moves.sit(s, who, model, spot, mood, size, look, a.get("facing", "right"), a.get("change"), begin, a.get("bench", True))
        elif does == "hug":
            other = sheet["cast"][a["with"]]
            moves.hug(s, (who, model), (a["with"], other["model"]), spot, mood, a.get("their_emotion", mood), size,
                      other.get("size", 1.0), begin)
        elif does == "float":
            lifts[who] = _pair(a.get("lift"), (0.0, 1.0))
            moves.floating(s, who, model, spot, mood, size, look, lifts[who], begin, reach)
        else:
            moves.stand(s, who, model, spot, mood, size, look, reach)
    chosen = shot.get("motion_blur")
    stage.blurred += [[t0, t1]] if chosen else fast if chosen is None else []
    for n, p in enumerate(shot.get("props", [])):
        moves.place_prop(s, n, p["kind"], where(p["at"], p), _pair(p.get("height"), 0.0), p.get("color"),
                         p.get("bob", False), p.get("begin", 0.0), p.get("size", 1.0))
    _camera(stage, sheet, index, shot, t0, t1, az, at, lifts, tracks, where)


def _camera(stage, sheet, index, shot, t0, t1, az, at, lifts, tracks, where):
    focus = shot.get("focus")

    def stature(role):
        member = sheet["cast"][role]
        return member.get("size", 1.0) * (pets.SCALE if member["model"] in pets.PETS else 1.0)
    if focus in at:
        base, size = at[focus], stature(focus)
    elif focus:
        base, size = where(focus), 1.0
    else:
        base = [sum(p[k] for p in at.values()) / len(at) for k in range(3)]
        size = max(stature(w) for w in at)
    height, span, distance, wide = FRAMINGS[shot["framing"]]
    height = shot.get("aim_height", height * size)
    tilt = HEIGHTS[shot.get("camera_height", "eye")]
    move = shot.get("camera_move", "still")
    light = shot.get("light", "day")
    light = LIGHT[light] if isinstance(light, str) else float(light)
    blur = {"close": 0.014, "detail": 0.014, "medium": 0.010}.get(shot["framing"], 0.006)
    zoom = {"still": (1.0, 0.94), "push_in": (1.15, 0.85), "pull_back": (0.85, 1.2), "follow": (1.0, 0.95), "rise": (1.0, 1.0)}[move]
    lift = lifts.get(focus, (0.0, 0.0))
    follow = tracks.get(focus) or next(iter(tracks.values()), None) if move == "follow" else None
    adjust = shot.get("wide_adjust", {})
    # A slow arc around the subject, so the scenery slides behind it. It passes the sheet's angle halfway through the
    # shot and changes side at every cut. Close framings get less: the face has to stay readable.
    swing = min(0.2, 0.06 * (t1 - t0)) * (0.45 if span < 1.6 else 1.0) * (1 if index % 2 else -1) * shot.get("arc", 1)
    # On the street, looking from further left than this puts a pole right in front of the lens.
    if shot["world"] == "street" and shot.get("angle") == "three_quarter_left":
        az = max(az, abs(swing) - 0.38)

    def view(factor, dz=0.0, daz=0.0):
        if follow:
            rail = travel((t0, [0, 0, height + dz], span * zoom[0] * factor, distance, az + daz, tilt),
                          (t1, [0, 0, height + dz], span * zoom[1] * factor, distance, az + daz - 0.1, tilt + 0.02), follow=follow)
            return camera(rail["aim"], rail["span"], distance, rail["az"], rail["el"], blur, light=light)
        a = [base[0], base[1], base[2] + height + dz + lift[0]]
        b = [base[0], base[1], base[2] + height + dz + lift[1] + (0.6 if move == "rise" else 0.0)]
        turn = key(t0, az + daz - swing, t1, az + daz + swing, e="linear") if swing else az + daz
        return camera(key(t0, a, t1, b), key(t0, span * zoom[0] * factor, t1, span * zoom[1] * factor), distance,
                      turn, tilt, blur, light=light)

    dark = _pair(shot.get("darkness"), 0.0)
    if any(dark):
        reach = 0.0 if focus else max(math.dist(p, base) for p in at.values())
        stage.dark.append(dict(start=t0, end=t1, darkness=dark, radius=max(0.65 if span < 1.6 else 1.1, reach + 0.7 if reach else 0),
                               span={"9:16": [span * z for z in zoom], "16:9": [span * z * wide * adjust.get("span", 1.0) for z in zoom]}))

    c = view(1.0)
    args = [c.pop(k) for k in ("aim", "span", "distance", "azimuth", "elevation", "blur", "roll", "light")]
    stage.shot(t0, f"{shot['id']} {shot['what']}"[:60], *args)
    stage.alternate[index] = view(wide * adjust.get("span", 1.0), adjust.get("dz", 0.0), adjust.get("angle", 0.0))
