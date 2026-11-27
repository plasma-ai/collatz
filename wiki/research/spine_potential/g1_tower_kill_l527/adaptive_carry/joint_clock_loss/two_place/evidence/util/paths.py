"""Resolve retained input and actual-word code from an ordinary clone."""
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in EVIDENCE.parents if (p / "pyproject.toml").is_file())
JOINT = EVIDENCE.parents[1]
SHARED = JOINT / "evidence/util"
OUT = EVIDENCE / "output"
