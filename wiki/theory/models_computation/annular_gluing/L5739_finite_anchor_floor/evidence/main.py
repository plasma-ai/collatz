# evidence: full
"""Exact evidence for L5739; see the local index for coverage and limitations.

Run with uv run --no-sync python <this file> from the repository root.
"""
from pathlib import Path
import runpy

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
DRIVER=ROOT/'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/anchor_census.py'

if __name__=='__main__':
    runpy.run_path(str(DRIVER), run_name='__main__')
