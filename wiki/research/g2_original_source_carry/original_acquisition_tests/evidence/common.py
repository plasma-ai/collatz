"""Shared exact helpers; no private paths or discovery outputs."""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[5]
SPEC = importlib.util.spec_from_file_location(
    'sparse_gap_evidence',
    ROOT / 'wiki/theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/main.py',
)
ev = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ev)
N = ev.seed(ev.Q + ev.I * 8)
P = 1 << (len(ev.Q) + 24)
