"""Resolve retained inputs and disposable outputs from an ordinary clone."""
from pathlib import Path
import sys
EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in EVIDENCE.parents if (p / 'pyproject.toml').is_file())
ASSETS = EVIDENCE / 'assets'
OUT = EVIDENCE / 'output'
OUT.mkdir(parents=True, exist_ok=True)
sys.path.append(str(EVIDENCE.parent.parent / 'evidence/util'))
