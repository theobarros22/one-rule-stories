"""Optional free narration with Kokoro-82M (Apache 2.0), offline after the first download.
Every sentence is spoken on its own, so its start and end are exact. Inside a sentence, words get time by their sounds."""
import hashlib
import re
import urllib.request
import wave

from .paths import UPSTREAM

FOLDER = UPSTREAM.parent / "kokoro"
SOURCE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = {"kokoro-v1.0.fp16.onnx": "c1610a859f3bdea01107e73e50100685af38fff88f5cd8e5c56df109ec880204",
         "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d"}
LANGUAGES = {"a": "en-us", "b": "en-gb", "e": "es", "f": "fr-fr", "i": "it", "p": "pt-br"}  # first letter of the voice
RATE = 24000
LEAD, SENTENCE, SHOT = 0.2, 0.3, 0.35  # silence before the first word, between sentences and between shots


def download():
    FOLDER.mkdir(parents=True, exist_ok=True)
    for name, wanted in FILES.items():
        path = FOLDER / name
        if path.is_file():
            continue
        print(f"downloading {name} (once)", flush=True)
        partial = path.with_suffix(".partial")
        urllib.request.urlretrieve(SOURCE + name, partial)
        with open(partial, "rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != wanted:
                raise SystemExit(f"{name}: the download is damaged; run the command again")
        partial.replace(path)


def sentences(text):
    """Lists of words, cut after . ? ! : and ;"""
    out, line = [], []
    for word in text.split():
        line.append(word)
        if re.search(r"[.?!:;…]$", word):
            out.append(line)
            line = []
    return out + [line] if line else out


def spread(words, weights, start, end):
    """Word times inside a sentence, in proportion to how many sounds each word has."""
    total, clock, out = sum(weights), start, []
    for word, weight in zip(words, weights):
        after = clock + (end - start) * weight / total
        out.append(dict(text=word, start=round(clock, 3), end=round(after, 3)))
        clock = after
    return out


def narrate(sheet, out, voice, speed=1.0):
    """Writes the narration to `out` and returns its word times. 'seconds' in a shot is the least it will last."""
    try:
        import numpy as np
        from kokoro_onnx import Kokoro
    except ImportError:
        raise SystemExit("The free voice needs one more package. Run: ./setup.sh voice")
    if voice[0] not in LANGUAGES:
        raise SystemExit(f"unknown voice language '{voice[0]}'; use one of {LANGUAGES}")
    language = LANGUAGES[voice[0]]
    download()
    kokoro = Kokoro(*(str(FOLDER / name) for name in FILES))
    if voice not in kokoro.get_voices():
        raise SystemExit(f"no voice '{voice}'. Available: {', '.join(v for v in kokoro.get_voices() if v[0] in LANGUAGES)}")
    pieces, clock, words = [], 0.0, []

    def add(samples):
        nonlocal clock
        pieces.append(samples)
        clock += len(samples) / RATE

    def silence(seconds):
        add(np.zeros(round(max(0.0, seconds) * RATE), "float32"))
    silence(LEAD)
    for shot in sheet["shots"]:
        began = clock
        for i, line in enumerate(sentences(shot.get("say", ""))):
            if i:
                silence(SENTENCE)
            samples, rate = kokoro.create(" ".join(line), voice=voice, speed=speed, lang=language)
            assert rate == RATE
            loud = np.flatnonzero(np.abs(samples) > 0.01)
            samples = samples[loud[0]:loud[-1] + 1]
            sounds = [len(re.sub(r"[\W\dˈˌː]", "", kokoro.tokenizer.phonemize(w, language))) for w in line]
            sounds = [n or 1 for n in sounds]
            sounds[-1] *= 1.6  # the last word of a sentence is spoken slower (fitted against 'align')
            words += spread(line, sounds, clock, clock + len(samples) / RATE)
            add(samples)
        silence(max(SHOT, shot.get("seconds", 0) - (clock - began)))
    audio = np.clip(np.concatenate(pieces), -1, 1)
    with wave.open(str(out), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes((audio * 32767).astype("<i2").tobytes())
    return words
