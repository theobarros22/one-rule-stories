"""The shot sheet: vocabulary, validation, approval and timing."""
import hashlib
import json
import re
import unicodedata
from datetime import date
from pathlib import Path

FPS = 30
WORLDS = ("street", "garden", "sea", "sky")
CAST = ("fay", "kit", "bruno", "edd", "ivy")
PET_FIELDS = {"who", "does", "at", "from", "to", "emotion", "look", "begin", "end", "facing", "change", "dx", "dy"}
LIGHT = {"day": 1.0, "dusk": 0.55, "night": 0.3}
# framing -> aim height for a size-1 character, horizontal field at 9:16, camera distance, 16:9 field factor
FRAMINGS = {"wide": (1.2, 4.2, 7.5, 2.2), "group": (1.2, 3.0, 6.0, 2.3), "medium": (1.3, 2.4, 5.0, 2.4),
            "close": (1.6, 1.15, 2.6, 2.6), "detail": (1.0, 0.7, 2.2, 2.6)}
ANGLES = {"front": 0.0, "three_quarter_left": -0.45, "three_quarter_right": 0.45, "side_left": -1.2, "side_right": 1.2}
HEIGHTS = {"eye": 0.08, "high": 0.45, "low": -0.04}
CAMERA_MOVES = ("still", "push_in", "pull_back", "follow", "rise")
MOVING = ("walk", "run", "flee")
ACTIONS = ("stand", *MOVING, "sit", "hug", "float", "fall")
SHOT_FIELDS = {"id", "what", "framing", "angle", "camera_height", "camera_move", "focus", "aim_height", "seconds", "emotion",
               "say", "world", "light", "actors", "props", "sounds", "wide_adjust", "note", "arc", "motion_blur", "darkness", "caption_height"}
ACTOR_FIELDS = {"who", "does", "at", "from", "to", "with", "emotion", "their_emotion", "look", "begin", "end", "facing",
                "change", "bench", "lift", "reach", "dx", "dy"}
PROP_FIELDS = {"kind", "at", "height", "color", "bob", "begin", "dx", "dy", "size"}
SOUND_FIELDS = {"file", "at", "gain"}


class SheetError(SystemExit):
    pass


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise SheetError(f"{path}: not valid JSON: {e}")


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


# ---------------------------------------------------------------- validation
def _number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def problems(sheet):
    """Every problem at once, in plain words, so a person or an agent can fix them in one pass."""
    from . import moves, pets
    out = [f"missing '{k}' at the top of the sheet" for k in ("title", "rule", "cast", "places", "shots") if not sheet.get(k)]
    if out:
        return out
    for role, c in sheet["cast"].items():
        if c.get("model") not in CAST + pets.PETS:
            out.append(f"cast '{role}': model must be one of {CAST + pets.PETS}")
        for k in ("color", "collar"):
            if k in c and (c["model"] not in pets.PETS or not re.fullmatch("[0-9a-fA-F]{6}", str(c[k]))):
                out.append(f"cast '{role}': '{k}' is only for a dog, as six hex digits like \"d9a05c\"")
    for name, p in sheet["places"].items():
        if p.get("world") not in WORLDS or not all(isinstance(p.get(k), (int, float)) for k in "xy"):
            out.append(f"place '{name}': needs world {WORLDS}, x and y")
    if out:
        return out
    seen = set()

    def choice(sid, shot, field, options, default=None):
        if shot.get(field, default) not in options:
            out.append(f"{sid}: {field} must be one of {list(options)}")

    def emotion(sid, spec):
        try:
            moves.face(spec, 0)
        except (ValueError, TypeError, IndexError) as e:
            out.append(f"{sid}: {e}")

    def place(sid, shot, name):
        if name not in sheet["places"]:
            out.append(f"{sid}: place '{name}' is not in 'places'")
        elif sheet["places"][name]["world"] != shot.get("world"):
            out.append(f"{sid}: place '{name}' belongs to another world")

    for i, shot in enumerate(sheet["shots"]):
        sid = shot.get("id", f"shot #{i + 1}")
        if sid in seen:
            out.append(f"{sid}: repeated id")
        seen.add(sid)
        out += [f"{sid}: unknown field '{k}'" for k in sorted(set(shot) - SHOT_FIELDS)]
        out += [f"{sid}: missing '{k}'" for k in ("id", "what", "framing", "world", "emotion") if not shot.get(k)]
        choice(sid, shot, "framing", FRAMINGS)
        choice(sid, shot, "world", WORLDS)
        choice(sid, shot, "angle", ANGLES, "front")
        choice(sid, shot, "camera_height", HEIGHTS, "eye")
        choice(sid, shot, "camera_move", CAMERA_MOVES, "still")
        arc = shot.get("arc", 1)
        if isinstance(arc, bool) or not isinstance(arc, (int, float)) or abs(arc) > 3:
            out.append(f"{sid}: arc must be a number from -3 to 3 (0 = no arc)")
        if shot.get("motion_blur") not in (None, True, False):
            out.append(f"{sid}: motion_blur must be true or false")
        light = shot.get("light", "day")
        if not isinstance(light, (int, float)) and light not in LIGHT:
            out.append(f"{sid}: light must be one of {list(LIGHT)} or a number")
        if light == "night" and shot.get("world") != "street":
            out.append(f"{sid}: 'light' only turns the street into night; anywhere else use \"darkness\": 0.8")
        dark = shot.get("darkness", 0)
        if not all(_number(x) and 0 <= x <= 1 for x in (dark if isinstance(dark, list) and len(dark) == 2 else [dark])):
            out.append(f"{sid}: darkness must be a number from 0 to 1, or [start, end]")
        if "caption_height" in shot and not (_number(shot["caption_height"]) and 0.1 <= shot["caption_height"] <= 0.9):
            out.append(f"{sid}: caption_height must be a number from 0.1 (top) to 0.9 (bottom)")
        emotion(sid, shot.get("emotion", "neutral"))
        if not shot.get("actors") and not shot.get("props"):
            out.append(f"{sid}: a shot needs actors or props")
        if not shot.get("actors") and not shot.get("focus"):
            out.append(f"{sid}: a shot without actors needs 'focus'")
        present = set()
        for a in shot.get("actors", []):
            who, does = a.get("who"), a.get("does", "stand")
            out += [f"{sid}: actor '{who}' has unknown field '{k}'" for k in sorted(set(a) - ACTOR_FIELDS)]
            for role in [who] + ([a.get("with")] if does == "hug" else []):
                if role not in sheet["cast"]:
                    out.append(f"{sid}: '{role}' is not in the cast")
                elif role in present:
                    out.append(f"{sid}: '{role}' appears twice")
                present.add(role)
            if sheet["cast"].get(a.get("with"), {}).get("model") in pets.PETS:
                out.append(f"{sid}: only people can hug")
            if sheet["cast"].get(who, {}).get("model") in pets.PETS:
                if does not in pets.ACTIONS:
                    out.append(f"{sid}: a dog can only {', '.join(pets.ACTIONS)}")
                out += [f"{sid}: '{k}' does not work with a dog" for k in sorted(set(a) & ACTOR_FIELDS - PET_FIELDS)]
            if does not in ACTIONS:
                out.append(f"{sid}: action '{does}' does not exist; use {ACTIONS}")
            for k in ("from", "to") if does in MOVING else ("at",):
                if not a.get(k):
                    out.append(f"{sid}: '{does}' needs '{k}'")
                else:
                    place(sid, shot, a[k])
            looks = a.get("look")
            if isinstance(looks, list):
                if not looks or not all(isinstance(x, list) and len(x) == 2 and isinstance(x[0], str) and isinstance(x[1], (int, float)) for x in looks) \
                        or any(q[1] - p[1] < 0.25 for p, q in zip(looks, looks[1:])):
                    out.append(f'{sid}: a sequence of looks is [["camera", 0], ["left", 1.2]], at least 0.25 s apart')
            if a.get("change") not in (None, "sit", "stand"):
                out.append(f"{sid}: change must be 'sit' or 'stand'")
            emotion(sid, a.get("emotion", shot.get("emotion", "neutral")))
        if shot.get("focus") and shot["focus"] not in present and shot["focus"] not in sheet["places"]:
            out.append(f"{sid}: focus '{shot['focus']}' is neither in the shot nor a place")
        if shot.get("camera_move") == "follow" and not any(a.get("does") in MOVING for a in shot.get("actors", [])):
            out.append(f"{sid}: camera_move 'follow' needs someone who walks, runs or flees")
        for p in shot.get("props", []):
            out += [f"{sid}: prop has unknown field '{k}'" for k in sorted(set(p) - PROP_FIELDS)]
            if p.get("kind") not in moves.PROPS:
                out.append(f"{sid}: prop '{p.get('kind')}' does not exist; use {sorted(moves.PROPS)}")
            place(sid, shot, p.get("at"))
        for x in shot.get("sounds", []):
            if "file" not in x or set(x) - SOUND_FIELDS:
                out.append(f"{sid}: a sound needs 'file' and accepts {sorted(SOUND_FIELDS)}")
    return out


# ---------------------------------------------------------------- approval
def approval_path(path):
    return Path(path).with_suffix(".approval.json")


def fingerprint(sheet):
    return {"story": digest({k: v for k, v in sheet.items() if k != "shots"}),
            "shots": {s["id"]: digest(s) for s in sheet["shots"]}, "order": [s["id"] for s in sheet["shots"]]}


def approve(path, sheet, by):
    record = dict(fingerprint(sheet), by=by, on=date.today().isoformat())
    approval_path(path).write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def pending(path, sheet):
    """None if this exact sheet was approved, otherwise the reason it cannot be rendered."""
    file = approval_path(path)
    if not file.exists():
        return "this sheet has not been approved"
    old, new = load(file), fingerprint(sheet)
    changed = [k for k in new["order"] if old["shots"].get(k) != new["shots"][k]]
    if old["story"] != new["story"] or old["order"] != new["order"] or changed:
        return f"the sheet changed after approval (shots: {', '.join(changed) or 'order, cast or places'})"
    return None


# ---------------------------------------------------------------- timing and captions
def _plain(word):
    word = unicodedata.normalize("NFD", word.lower())
    return re.sub(r"[^\w]", "", "".join(c for c in word if unicodedata.category(c) != "Mn"))


def frame(t):
    return round(t * FPS) / FPS


def timing(sheet, words=None):
    """(shot starts, duration, words). With a voice, a shot starts 0.12 s before its first spoken word.
    Without one, each shot lasts 'seconds' or an estimate from its text, and word times are spread evenly."""
    shots = sheet["shots"]
    spoken = [(i, w) for i, s in enumerate(shots) for w in s.get("say", "").split()]
    if words is None:
        starts, clock, words = [], 0.0, []
        for s in shots:
            say = s.get("say", "").split()
            length = frame(s.get("seconds") or max(1.6, len(say) / 2.7 + 0.5))
            starts.append(clock)
            step = (length - 0.3) / max(1, len(say))
            words += [dict(text=w, start=clock + 0.12 + k * step, end=clock + 0.12 + (k + 1) * step) for k, w in enumerate(say)]
            clock = frame(clock + length)
        return starts, clock, words
    if len(spoken) != len(words):
        raise SheetError(f"the sheet says {len(spoken)} words and the voice has {len(words)}; 'say' must match the recording")
    wrong = [f"'{w}' / '{x['text']}'" for (_, w), x in zip(spoken, words) if _plain(w) != _plain(x["text"])]
    if len(wrong) > max(2, len(words) // 20):
        raise SheetError(f"{len(wrong)} words differ between the sheet and the voice; first: {wrong[0]}")
    first = {}
    for (i, _), x in zip(spoken, words):
        first.setdefault(i, x["start"])
    starts = []
    for i, s in enumerate(shots):
        if i == 0:
            starts.append(0.0)
        elif i in first:
            starts.append(frame(max(0.0, first[i] - 0.12)))
        else:
            if not shots[i - 1].get("seconds"):
                raise SheetError(f"{s['id']}: a silent shot needs 'seconds' on the shot before it")
            starts.append(frame(starts[-1] + shots[i - 1]["seconds"]))
    tail = starts[-1] + shots[-1].get("seconds", 0)
    duration = frame(max(words[-1]["end"] + 1.2 if words else 0, tail))
    for a, b, s in zip(starts, starts[1:] + [duration], shots):
        if b - a < 0.3:
            raise SheetError(f"{s['id']}: shorter than 0.3 s")
    return starts, duration, words


def captions(words, limit=17):
    groups, line = [], []
    for w in words:
        if line and len(" ".join(x["text"] for x in line + [w])) > limit:
            groups.append(line)
            line = []
        line.append(w)
        if w["text"][-1] in ".?!,:;…":
            groups.append(line)
            line = []
    if line:
        groups.append(line)
    out = [dict(text=" ".join(w["text"] for w in g).rstrip(",:;"), start=g[0]["start"], end=g[-1]["end"],
                words=[dict(text=w["text"], start=w["start"]) for w in g]) for g in groups]
    for a, b in zip(out, out[1:]):
        a["end"] = min(max(a["end"], a["start"] + 0.5), b["start"])
    return out


def place_captions(cues, shots, starts):
    """A caption goes where the shot it begins in asks for it. Shots that say nothing keep the usual height."""
    for cue in cues:
        shot = next(s for s, t in reversed(list(zip(shots, starts))) if t <= cue["start"] + 1e-3)
        if "caption_height" in shot:
            cue["height"] = shot["caption_height"]
    return cues


def table(path, sheet):
    rows = [f"# {sheet['title']}", "", f"**The rule:** {sheet['rule']}", "", "| Shot | What happens | Camera | Emotion | Words |", "|---|---|---|---|---|"]
    for s in sheet["shots"]:
        camera = ", ".join(x.replace("_", " ") for x in (s["framing"], s.get("angle", ""), s.get("camera_move", "")) if x)
        feel = s["emotion"] if isinstance(s["emotion"], str) else " then ".join(e for e, _ in s["emotion"])
        rows.append(f"| {s['id']} | {s['what']} | {camera} | {feel} | {s.get('say') or '(silent)'} |")
    why = pending(path, sheet)
    rows += ["", f"Approval: {'waiting, ' + why if why else 'approved by ' + load(approval_path(path))['by']}"]
    return "\n".join(rows) + "\n"
