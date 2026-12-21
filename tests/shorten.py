"""Writes a shorter copy of the example, for quick checks: python tests/shorten.py OUT.json SHOTS [SECONDS]"""
import json
import sys
from pathlib import Path

sheet = json.loads((Path(__file__).parent.parent / "examples/lost-things-float/sheet.json").read_text(encoding="utf-8"))
sheet["shots"] = sheet["shots"][:int(sys.argv[2])]
if len(sys.argv) > 3:
    for shot in sheet["shots"]:
        shot.update(seconds=float(sys.argv[3]), say="Hi.")
Path(sys.argv[1]).write_text(json.dumps(sheet), encoding="utf-8")
