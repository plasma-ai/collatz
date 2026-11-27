"""Full exact evidence for L5733; see the local evidence index for scope.

Run with uv run --no-sync python <this file> from the repository root.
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
    raise SystemExit(runpy.run_path(str(DRIVER))['run']('L5733'))
