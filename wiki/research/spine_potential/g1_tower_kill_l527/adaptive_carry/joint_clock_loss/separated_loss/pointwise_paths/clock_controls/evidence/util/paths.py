"""Resolve the retained source-one path and shared actual-word constructors."""
from pathlib import Path
import sys

EVIDENCE = Path(__file__).resolve().parents[1]
POINTWISE = EVIDENCE.parents[1]
OUT = EVIDENCE / "output"
SLOW_PATH = POINTWISE / "evidence/assets/slow_clock_path.json"
shared = POINTWISE.parents[1] / "evidence/util"
if str(shared) not in sys.path:
    sys.path.append(str(shared))
