"""Paths shared by the portable center and representation checks."""
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
OUT = EVIDENCE / 'output'
WORD_ASSET = EVIDENCE.parent.parent / 'packet_trees/evidence/assets/words.json'
