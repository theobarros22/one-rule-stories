"""Voice, music and sound effects you provide, mixed to -14 LUFS. No audio ships with the project."""
import subprocess
from pathlib import Path


def mix(sheet, folder, starts, duration, out, voice=None, music=None, music_db=-17.0):
    inputs, chains, labels = [], [], []

    def source(path, chain):
        path = Path(path)
        if not path.is_file():
            raise SystemExit(f"audio file not found: {path}")
        n = len(labels)
        inputs.extend((["-stream_loop", "-1"] if "LOOP" in chain else []) + ["-i", str(path)])
        chains.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,{chain.replace('LOOP,', '')}[a{n}]")
        labels.append(f"[a{n}]")
    if voice:
        source(voice, f"atrim=0:{duration},apad=whole_dur={duration}")
    if music:
        source(music, f"LOOP,atrim=0:{duration},volume={music_db}dB,afade=t=out:st={max(0, duration - 2.5)}:d=2.5")
    if voice and music:  # the music steps back while someone speaks and returns in the pauses
        chains.append("[a0]asplit[spoken][key];[a1][key]sidechaincompress=threshold=0.02:ratio=5:attack=60:release=700[low]")
        labels[:2] = ["[spoken]", "[low]"]
    for shot, t in zip(sheet["shots"], starts):
        for x in shot.get("sounds", []):
            delay = round((t + x.get("at", 0.0)) * 1000)
            source(Path(folder) / x["file"], f"volume={x.get('gain', -12)}dB,adelay={delay}:all=1")
    base = ["ffmpeg", "-v", "error", "-y"]
    tail = ["-t", f"{duration:.6f}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out)]
    if not labels:
        subprocess.run(base + ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"] + tail, check=True)
        return False
    graph = ";".join(chains) + ";" + "".join(labels) + (
        f"amix=inputs={len(labels)}:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,apad[o]")
    subprocess.run(base + inputs + ["-filter_complex", graph, "-map", "[o]"] + tail, check=True)
    return True
