"""Resolve retained helpers and evidence-owned input/output paths."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parents[1]/"output"
ASSETS=Path(__file__).resolve().parents[1]/"assets"
HERE.mkdir(exist_ok=True)
separated=Path(__file__).resolve().parents[3]
for path in (separated/"finite_history/evidence/util", separated/"evidence/util", separated.parent/"evidence/util"):
    if str(path) not in sys.path: sys.path.append(str(path))
