#!/usr/bin/env bash
# Fetches only the parts of stickman-video-director (MIT) that this engine draws with,
# pinned to a tested commit, and creates the Python environment. Nothing is installed system-wide.
set -euo pipefail
cd "$(dirname "$0")"
COMMIT=fe587eb7ffb79d36af65e1d264fb1878eefe3f0a
SKILL=skills/directing-stickman-videos
UP=vendor/stickman-video-director

for tool in git ffmpeg; do
  command -v "$tool" >/dev/null || { echo "Missing: $tool"; exit 1; }
done

if [ ! -f "$UP/$SKILL/assets/b6/studio/studio.py" ]; then
  mkdir -p "$UP"
  git -C "$UP" init -q
  git -C "$UP" remote add origin https://github.com/doorlessai/stickman-video-director.git 2>/dev/null || true
  # MSYS_NO_PATHCONV stops Git Bash on Windows from rewriting "/LICENSE" into a Windows path
  MSYS_NO_PATHCONV=1 git -C "$UP" sparse-checkout set --no-cone "/LICENSE" "/$SKILL/assets/b6/studio/" "/$SKILL/scripts/b6_author/"
  git -C "$UP" fetch -q --depth 1 --filter=blob:none origin "$COMMIT"
  git -C "$UP" checkout -q FETCH_HEAD
fi

REQUIREMENTS="$UP/$SKILL/assets/b6/studio/requirements.txt"
EXTRA=""   # a C++ compiler from PyPI, when the system has none we can use
case "$(uname -s)" in
  MINGW*|MSYS*|CYGWIN*) EXTRA=ziglang ;;
  *) command -v clang++ >/dev/null || command -v g++ >/dev/null || EXTRA=ziglang ;;
esac

if [ ! -d .venv ]; then
  if command -v uv >/dev/null; then
    uv venv -q -p 3.12 .venv
  else
    PY=""
    for candidate in python3 python; do
      if "$candidate" -c 'import sys; sys.exit(sys.version_info < (3, 12))' 2>/dev/null; then PY=$candidate; break; fi
    done
    [ -n "$PY" ] || { echo "Missing: Python 3.12 or newer"; exit 1; }
    "$PY" -m venv .venv
  fi
fi
PYTHON=.venv/bin/python
[ -f .venv/Scripts/python.exe ] && PYTHON=.venv/Scripts/python.exe

install() {
  if command -v uv >/dev/null; then uv pip install -q --python "$PYTHON" "$@"; else "$PYTHON" -m pip install -q "$@"; fi
}
install -r "$REQUIREMENTS" $EXTRA
install --only-binary pocketsphinx pocketsphinx 2>/dev/null || echo "Note: pocketsphinx has no package for this Python, so 'align' will not work. Everything else does."
case "${1:-}" in   # optional: the free narrator, and the tools the agents use to study a video
  voice) install kokoro-onnx==0.6.1 ;;
  studio) install kokoro-onnx==0.6.1 opencv-python-headless ;;
esac
echo "Building the native library (three to five minutes the first time on Windows)..."
"$PYTHON" -B -m onerule.library
echo "Ready. Try: ./story frames examples/lost-things-float/sheet.json frames.jpg"
