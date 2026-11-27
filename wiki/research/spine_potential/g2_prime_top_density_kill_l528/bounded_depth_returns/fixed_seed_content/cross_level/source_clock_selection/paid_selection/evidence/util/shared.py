"""Portable paths for the paid selection evidence."""
from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
PREVIOUS = Path(__file__).resolve().parents[3] / 'evidence/util'
sys.path.insert(0, str(PREVIOUS))
from common import need

OUTPUT = Path(__file__).resolve().parents[1] / 'output'
OUTPUT.mkdir(exist_ok=True)
