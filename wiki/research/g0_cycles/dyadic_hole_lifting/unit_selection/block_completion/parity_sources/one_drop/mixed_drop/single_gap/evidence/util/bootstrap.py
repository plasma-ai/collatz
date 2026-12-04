"""Locate only retained repository helpers and disposable output."""
from pathlib import Path
import sys

EVIDENCE = Path(__file__).resolve().parents[1]
OUTPUT = EVIDENCE / 'output'
OUTPUT.mkdir(exist_ok=True)
MIXED_UTIL = EVIDENCE.parents[1] / 'evidence' / 'util'
sys.path.insert(0, str(MIXED_UTIL))
