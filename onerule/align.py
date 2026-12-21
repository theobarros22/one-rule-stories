"""Finds when each word of the sheet is spoken in a narration recording. English, offline, no model download.

Uses pocketsphinx forced alignment: the text is known, only the times are missing. Words that are not in its
dictionary (names, invented words) get their times from the words around them.
"""
import re
import subprocess

RATE = 16000


def _clean(word):
    return re.sub(r"[^a-z']", "", word.lower().replace("\u2019", "'")).strip("'")


def align(sheet, voice):
    try:
        from pocketsphinx import Decoder
    except ImportError:
        raise SystemExit("Install the aligner first: .venv/bin/python -m pip install pocketsphinx "
                         "(or: uv pip install --python .venv pocketsphinx)")
    words = [w for s in sheet["shots"] for w in s.get("say", "").split()]
    if not words:
        raise SystemExit("no shot has 'say'")
    audio = subprocess.run(["ffmpeg", "-v", "error", "-i", str(voice), "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"],
                           check=True, capture_output=True).stdout
    length = len(audio) / 2 / RATE
    # wide beams: the default search gives up on narrations longer than a few seconds
    decoder = Decoder(samprate=RATE, lm=None, loglevel="FATAL", beam=1e-300, pbeam=1e-300, wbeam=1e-300,
                      fsgusefiller=True, bestpath=False)
    known = [(i, _clean(w)) for i, w in enumerate(words) if _clean(w) and decoder.lookup_word(_clean(w))]
    if len(known) < len(words) * 0.6:
        raise SystemExit("Most words are not in the English dictionary. For other languages, get word times from your voice tool.")
    decoder.set_align_text(" ".join(w for _, w in known))
    decoder.start_utt()
    decoder.process_raw(audio, full_utt=True)
    decoder.end_utt()
    segments = [s for s in decoder.seg() or [] if not s.word.startswith(("<", "[", "+"))]
    if len(segments) != len(known):
        raise SystemExit("The recording could not be matched to the sheet. Is every word of 'say' spoken, in order?")
    times = {i: (s.start_frame / 100, (s.end_frame + 1) / 100) for (i, _), s in zip(known, segments)}
    out, i = [], 0
    while i < len(words):
        if i in times:
            out.append(dict(text=words[i], start=round(times[i][0], 3), end=round(times[i][1], 3)))
            i += 1
            continue
        j = i
        while j < len(words) and j not in times:
            j += 1
        a = out[-1]["end"] if out else 0.0
        b = times[j][0] if j in times else length
        step = max(0.05, (b - a) / (j - i))
        out += [dict(text=words[k], start=round(a + (k - i) * step, 3), end=round(a + (k - i + 1) * step, 3)) for k in range(i, j)]
        i = j
    return out
