"""Retained inputs and disposable output, all relative to this owner."""
from pathlib import Path
EVIDENCE=Path(__file__).resolve().parents[1]
SOURCE_ASSETS=EVIDENCE.parents[1]/'height_rotation/evidence/assets'
CONTEXT_UTIL=EVIDENCE.parents[1]/'contextual_heights/evidence/util'
OUTPUT=EVIDENCE/'output'
