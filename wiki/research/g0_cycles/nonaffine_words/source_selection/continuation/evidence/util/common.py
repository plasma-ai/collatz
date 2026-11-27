from pathlib import Path
import sys

EVIDENCE = Path(__file__).resolve().parents[1]
HERE = EVIDENCE / 'output'
ASSETS = EVIDENCE / 'assets'
ROOT = EVIDENCE.parents[6]
SHARED = EVIDENCE.parents[1] / 'evidence' / 'util'
sys.path.insert(0, str(SHARED))
from exact import need, numerators, strip, cycles, next_odd

import json


def load(path):
    raw = json.loads(Path(path).read_text())
    return raw['word'] if isinstance(raw, dict) else raw
