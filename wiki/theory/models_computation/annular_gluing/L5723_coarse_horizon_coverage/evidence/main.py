"""Exact evidence for L5723; see the local evidence index for scope.

Run from the repository root with uv run --no-sync python <this file>.
Deterministic integer/Fraction replay; no discovery search or private inputs.
"""

from pathlib import Path
import runpy

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
DRIVER = (
    ROOT
    / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/main.py'
)

if __name__ == '__main__':
    raise SystemExit(runpy.run_path(str(DRIVER))['run']('L5723'))
