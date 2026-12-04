"""Paths and mathematical obligations, including under optimized Python."""
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
ASSETS = EVIDENCE / "assets"
OUTPUT = EVIDENCE / "output"
LOCAL_WORD = EVIDENCE.parents[1] / "evidence/assets/local_word.json"
OUTPUT.mkdir(exist_ok=True)


def require(condition, detail="mathematical obligation"):
    if not condition:
        raise ValueError(detail)
