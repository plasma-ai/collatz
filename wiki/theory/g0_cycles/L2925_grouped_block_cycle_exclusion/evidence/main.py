"""Run the exact L2925 exclusion evidence and scope controls."""

from __future__ import annotations

import importlib.util
from pathlib import Path

source = (
    Path(__file__).resolve().parents[4]
    / 'research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/evidence/main.py'
)
spec = importlib.util.spec_from_file_location('bounded_run_evidence', source)
if spec is None or spec.loader is None:
    raise RuntimeError('retained bounded-run evidence is unavailable')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

if __name__ == '__main__':
    raise SystemExit(module.main('exclusion'))
