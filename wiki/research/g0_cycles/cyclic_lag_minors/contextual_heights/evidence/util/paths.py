"""Portable input locations; the entry point gives each run fresh output."""
from pathlib import Path
EVIDENCE = Path(__file__).resolve().parents[1]
INPUTS = EVIDENCE / 'assets'
SOURCE_ASSETS = EVIDENCE.parents[1] / 'height_rotation/evidence/assets'
OUTPUT = EVIDENCE / 'output'
