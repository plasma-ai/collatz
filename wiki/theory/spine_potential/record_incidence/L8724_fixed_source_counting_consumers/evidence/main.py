"""Replay the exact finite obligations named on this claim's evidence page."""
from pathlib import Path
import runpy

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
DRIVER = ROOT / 'wiki/research/spine_potential/record_incidence/evidence/main.py'

if __name__ == '__main__':
    scope = runpy.run_path(str(DRIVER))
    raise SystemExit(scope['main'](('consumers', 'counts')))
