"""Builds the native library: upstream's stage.cpp, untouched, plus our rigShot()."""
import platform
import shutil
import subprocess
import sys

from .paths import HERE, STUDIO, require_upstream

EXT = {"Darwin": ".dylib", "Windows": ".dll", "Linux": ".so"}


def target():
    return HERE / "bin" / f"rig-{platform.system().lower()}-{platform.machine().lower()}{EXT[platform.system()]}"


def build():
    require_upstream()
    out = target()
    out.parent.mkdir(exist_ok=True)
    compiler = shutil.which("clang++") or shutil.which("g++")
    command = [compiler] if compiler else [sys.executable, "-m", "ziglang", "c++"]
    subprocess.check_call(command + [
        "-std=c++17", "-O3", "-shared", "-fPIC", "-Wno-narrowing", "-fvisibility=hidden",
        "-I", str(STUDIO / "src"), str(HERE / "native/rig_stage.cpp"), "-o", str(out)])
    return out


if __name__ == "__main__":
    print("built", build())
