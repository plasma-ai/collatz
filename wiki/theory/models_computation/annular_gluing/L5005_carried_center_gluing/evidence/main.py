"""Run the L5005 finite witness checks; see the evidence index for scope.

Exact integer arithmetic; normally a few seconds, below 1 GiB. The full
mathematical argument is prose and is not certified by this finite screen.
"""

from pathlib import Path
import runpy

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
DRIVER = ROOT / 'wiki/research/models_computation/annular_gluing/evidence/main.py'

if __name__ == '__main__':
    raise SystemExit(runpy.run_path(str(DRIVER))['run']('L5005'))
