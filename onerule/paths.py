"""Where the upstream renderer lives. Override with ONERULE_UPSTREAM."""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
UPSTREAM = Path(os.environ.get("ONERULE_UPSTREAM", HERE.parent / "vendor/stickman-video-director")).resolve()
SKILL = UPSTREAM / "skills/directing-stickman-videos"
STUDIO = SKILL / "assets/b6/studio"
sys.path.insert(0, str(SKILL / "scripts/b6_author"))


def require_upstream():
    if not (STUDIO / "studio.py").is_file():
        raise SystemExit("Renderer not found. Run ./setup.sh first.")
