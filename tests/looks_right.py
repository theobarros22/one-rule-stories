"""Compares a contact sheet with a small reference, so a black or broken picture on some system fails the build.
python tests/looks_right.py frames.jpg   (add --save to store it as the new reference)"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

REFERENCE = Path(__file__).with_name("frames_reference.png")
small = Image.open(sys.argv[1]).convert("RGB").resize((96, 43), Image.Resampling.BOX)
if "--save" in sys.argv:
    small.save(REFERENCE)
difference = np.abs(np.asarray(small, float) - np.asarray(Image.open(REFERENCE).convert("RGB"), float)).mean()
print(f"mean difference from the reference: {difference:.2f} of 255")
sys.exit(1 if difference > 6 else 0)
