"""Run the exact L2923 closed rational controls and ordinary-run comparison."""

from __future__ import annotations

import importlib.util
from pathlib import Path

source = (
    Path(__file__).resolve().parents[4]
    / 'research/g0_cycles/dyadic_hole_lifting/reset_height/evidence/main.py'
)
spec = importlib.util.spec_from_file_location('rational_height_evidence', source)
if spec is None or spec.loader is None:
    raise RuntimeError('retained reset-height evidence is unavailable')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

if __name__ == '__main__':
    raise SystemExit(module.main('height'))
