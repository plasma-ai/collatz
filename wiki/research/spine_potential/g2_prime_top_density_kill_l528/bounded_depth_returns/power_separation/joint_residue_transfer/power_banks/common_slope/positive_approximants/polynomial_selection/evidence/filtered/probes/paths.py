"""Resolve public source assets and explicit, disposable evidence output."""

import sys
from pathlib import Path

EVID = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EVID))
OUTPUT = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else EVID / 'filtered/output'
OUTPUT.mkdir(parents=True, exist_ok=True)
