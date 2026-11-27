"""File-relative inputs and ignored products for the carry-profile evidence."""
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
ASSETS = EVIDENCE / "assets"
OUTPUT = EVIDENCE / "output"
OUTPUT.mkdir(exist_ok=True)
