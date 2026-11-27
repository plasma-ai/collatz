"""Resolve all inputs from an ordinary clone, independent of the working directory."""
from pathlib import Path
EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in EVIDENCE.parents if (p / 'pyproject.toml').is_file())
OUT = EVIDENCE / 'output'
OUT.mkdir(parents=True, exist_ok=True)
