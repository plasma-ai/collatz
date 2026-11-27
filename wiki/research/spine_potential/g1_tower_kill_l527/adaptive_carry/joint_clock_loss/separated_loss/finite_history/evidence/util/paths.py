"""Resolve retained complete-word and separated-row helpers."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1] / "output"
ASSETS = Path(__file__).resolve().parents[1] / "assets"
HERE.mkdir(exist_ok=True)
separated = Path(__file__).resolve().parents[3] / "evidence" / "util"
joint = Path(__file__).resolve().parents[4] / "evidence" / "util"
for path in (separated, joint):
    if str(path) not in sys.path:
        sys.path.append(str(path))
