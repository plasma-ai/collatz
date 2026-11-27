"""File-relative inputs and disposable outputs for the exact profile checks."""
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parent.parent
ROOT = next(p for p in EVIDENCE.parents if (p / "pyproject.toml").is_file())
OUTPUT = EVIDENCE / "output"
OUTPUT.mkdir(exist_ok=True)
