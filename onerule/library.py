"""Builds the native library: upstream's stage.cpp plus our rigShot()."""
import platform
import shutil
import subprocess
import sys

from .paths import HERE, STUDIO, require_upstream

EXT = {"Darwin": ".dylib", "Windows": ".dll", "Linux": ".so"}


def target():
    return HERE / "bin" / f"rig-{platform.system().lower()}-{platform.machine().lower()}{EXT[platform.system()]}"


def _sources():
    """A copy of upstream's sources with rounder balls: a ball under 15 cm has 12 sides there and looks like a polygon
    in a close-up. The download itself stays as it came."""
    copy = HERE / "bin/src"
    shutil.rmtree(copy, ignore_errors=True)
    shutil.copytree(STUDIO / "src", copy)
    header = copy / "common.h"
    text = header.read_text(encoding="utf-8")
    old = "int N=r.x>.15||m.kind==37||m.kind==38?24:12;V last[26];"
    if old not in text:
        raise SystemExit("upstream's ball() changed: update onerule/library.py")
    header.write_text(text.replace(old, "int N=m.kind==37||m.kind==38?24:r.x>.03?40:12;V last[42];"), encoding="utf-8")
    return copy


def stale():
    out = target()
    ours = [HERE / "library.py", *(HERE / "native").iterdir()]
    return not out.is_file() or out.stat().st_mtime < max(p.stat().st_mtime for p in ours)


def build():
    require_upstream()
    out = target()
    out.parent.mkdir(exist_ok=True)
    windows = platform.system() == "Windows"
    compiler = None if windows else shutil.which("clang++") or shutil.which("g++")
    command = [compiler] if compiler else [sys.executable, "-m", "ziglang", "c++"]
    if windows:
        command.append("-static")  # otherwise the DLL looks for the compiler's own runtime and does not load
    subprocess.check_call(command + [
        "-std=c++17", "-O3", "-shared", "-fPIC", "-Wno-narrowing", "-fvisibility=hidden",
        "-I", str(_sources()), str(HERE / "native/rig_stage.cpp"), "-o", str(out)])
    return out


if __name__ == "__main__":
    print("built", build()) if stale() else print("already built", target())
