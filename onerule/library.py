"""Builds the native library: upstream's stage.cpp plus our rigShot()."""
import platform
import shutil
import subprocess
import sys

from .paths import HERE, STUDIO, require_upstream

EXT = {"Darwin": ".dylib", "Windows": ".dll", "Linux": ".so"}


def target():
    return HERE / "bin" / f"rig-{platform.system().lower()}-{platform.machine().lower()}{EXT[platform.system()]}"


# What changes in the copy of upstream's sources: (file, text, new text, how many times it appears)
CHANGES = [
    # a ball under 15 cm has 12 sides there and looks like a polygon in a close-up
    ("common.h", "int N=r.x>.15||m.kind==37||m.kind==38?24:12;V last[26];", "int N=m.kind==37||m.kind==38?24:r.x>.03?40:12;V last[42];", 1),
    # The garden and the lighthouse change at fixed seconds, for the cuts of upstream's own demo. In any other story the grass
    # jumped in the middle of a shot, so here they always look the same.
    ("meadow.h", "if(timeS<5.43f||(timeS>=8.97f&&timeS<16.37f)||timeS>=20.28f){", "{", 1),
    ("verge.h", "if(west&&((timeS>=5.43f&&timeS<8.97f)||(timeS>=15.13f&&timeS<19.48f)))h*=.239f;", "", 1),
    ("sea.h", "&&(t<5.43||t>8.56)", "", 1),
    ("sea.h", "if(t<5.43||t>8.56)", "", 2),
    # an arm in front of the body is moved clear of it: see body.h
    ("nib.h", " constexpr int N=10;\n V basis{}", " if(body.on)for(int i=0;i<19;i++)P[i]=body.clear(P[i],rad[i]);\n constexpr int N=10;\n V basis{}", 1),
    ("nib.h", "void penJoint(", '#include "body.h"\nvoid penJoint(', 1),
]


def _sources():
    """A copy of upstream's sources with the changes above. The download itself stays as it came."""
    copy = HERE / "bin/src"
    shutil.rmtree(copy, ignore_errors=True)
    shutil.copytree(STUDIO / "src", copy)
    shutil.copy(HERE / "native/body.h", copy)
    for name, old, new, times in CHANGES:
        text = (copy / name).read_text(encoding="utf-8")
        if text.count(old) != times:
            raise SystemExit(f"upstream's {name} changed: update CHANGES in onerule/library.py")
        (copy / name).write_text(text.replace(old, new), encoding="utf-8")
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
