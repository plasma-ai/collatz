"""Portable source paths and the fresh output directory assigned by main.py."""

import os
from pathlib import Path

SOURCE = Path(__file__).resolve()
REPO = next(p for p in SOURCE.parents if (p / 'pyproject.toml').is_file())
OUTPUT = Path(os.environ['P5_PREFIX_EVIDENCE_OUTPUT']).resolve()
