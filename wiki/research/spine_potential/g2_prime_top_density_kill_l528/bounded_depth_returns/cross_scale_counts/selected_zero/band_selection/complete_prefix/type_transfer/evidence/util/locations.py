"""Corpus-local sources and fresh, disposable products of this invocation."""
import os
from pathlib import Path

SOURCE = Path(__file__).resolve()
REPO = next(p for p in SOURCE.parents if (p / 'pyproject.toml').is_file())
OUTPUT = Path(os.environ['P5_TYPE_EVIDENCE_OUTPUT']).resolve()
ASSETS = SOURCE.parent.parent / 'assets'
