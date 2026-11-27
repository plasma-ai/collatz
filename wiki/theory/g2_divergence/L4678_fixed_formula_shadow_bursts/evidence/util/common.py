"""Owner-relative inputs and the retained exact shortcut primitives."""

from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'
SHARED = HERE.parent.parent / 'L4673_paid_translate_bank_escape/evidence/util'
sys.path.append(str(SHARED))


def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))
