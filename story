#!/usr/bin/env bash
# Runs the engine with the Python environment that setup.sh created, on Linux, macOS and Windows (Git Bash).
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python="$here/.venv/bin/python"
[ -f "$here/.venv/Scripts/python.exe" ] && python="$here/.venv/Scripts/python.exe"
[ -f "$python" ] || { echo "Run ./setup.sh first."; exit 1; }
export PYTHONUTF8=1 PYTHONPATH="$here"
exec "$python" -m onerule "$@"
