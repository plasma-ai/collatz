"""Portable paths for the source-nonvanishing evidence owner."""
from pathlib import Path
import sys

EVIDENCE=Path(__file__).resolve().parents[1]
ROOT=next(p for p in EVIDENCE.parents if (p/'pyproject.toml').is_file())
SUPPORT=EVIDENCE.parents[1]/'evidence/util'
OUTPUT=EVIDENCE/'output'
sys.path.insert(0,str(SUPPORT))
import circuit_paths
circuit_paths.OUTPUT=OUTPUT
