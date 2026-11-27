"""Resolve shared complete-word utilities from the retained corpus."""
from pathlib import Path
import sys
shared = Path(__file__).resolve().parents[3] / "evidence" / "util"
if str(shared) not in sys.path:
    sys.path.append(str(shared))
