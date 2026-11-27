"""Exact finite evidence for L5010; see the shared evidence index.

Run from the repository root with uv run --no-sync python and this path.
Integer/Fraction arithmetic; at most a few minutes and below 2 GiB.
--quick reduces only the forest; no universal open claim is certified.
"""
from pathlib import Path
import runpy

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
DRIVER = ROOT/'wiki/research/models_computation/annular_gluing/finite_horizon/evidence/main.py'

if __name__ == '__main__':
    raise SystemExit(runpy.run_path(str(DRIVER))['run']('L5010'))
