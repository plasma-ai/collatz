"""Evidence paths and checks, independent of the working directory."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OUTPUT = ROOT / "output"

def require(condition, detail):
    if not condition:
        raise AssertionError(detail)
