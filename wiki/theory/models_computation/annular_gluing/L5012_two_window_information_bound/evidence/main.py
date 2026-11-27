"""Exact evidence for L5012; see the local evidence index for its scope.

From the repository root: uv run --no-sync python <this file>.
Integer/Fraction arithmetic; a few minutes, below 2 GiB. The quick option
reduces finite censuses only and never reduces the compact hard witness.
"""
from pathlib import Path
import runpy

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
DRIVER = ROOT/'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/main.py'

if __name__ == '__main__':
    raise SystemExit(runpy.run_path(str(DRIVER))['run']('L5012'))
