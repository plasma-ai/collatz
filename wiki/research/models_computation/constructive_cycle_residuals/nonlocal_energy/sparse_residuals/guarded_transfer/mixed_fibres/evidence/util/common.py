"""Paths and mandatory obligations for the mixed-fibre evidence."""

from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
HERE = EVIDENCE / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(path for path in EVIDENCE.parents if (path / 'pyproject.toml').is_file())
WORD = EVIDENCE / 'assets/complete_word.json'


def require(name, condition):
    if not condition:
        raise ValueError(name)
