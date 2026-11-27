"""Complete positive-integer refutations of L5009.

Run from the repository root with uv run --no-sync python and this path.
Delegate to the shared fixed-certificate replay. The full endpoint windows
and all hypotheses are checked; no inverse-graft census is needed.
"""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
DRIVER = (
    ROOT / 'wiki/research/models_computation/coupled_window_refutation/evidence/main.py'
)

if __name__ == '__main__':
    sys.argv = [str(DRIVER), '--quick', *sys.argv[1:]]
    runpy.run_path(str(DRIVER), run_name='__main__')
