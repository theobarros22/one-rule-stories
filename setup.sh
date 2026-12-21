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
  git -C "$UP" sparse-checkout set --no-cone "/LICENSE" "/$SKILL/assets/b6/studio/" "/$SKILL/scripts/b6_author/"
  git -C "$UP" fetch -q --depth 1 --filter=blob:none origin "$COMMIT"
  git -C "$UP" checkout -q FETCH_HEAD
fi

if command -v uv >/dev/null; then
  [ -d .venv ] || uv venv -q -p 3.12 .venv
  VIRTUAL_ENV="$PWD/.venv" uv pip install -q -r "$UP/$SKILL/assets/b6/studio/requirements.txt"
else
  [ -d .venv ] || python3 -m venv .venv
  .venv/bin/pip install -q -r "$UP/$SKILL/assets/b6/studio/requirements.txt"
fi
.venv/bin/python -B -m onerule.library
echo "Ready. Try: .venv/bin/python -m onerule render examples/lost-things-float/sheet.json out.mp4 --short 540"
