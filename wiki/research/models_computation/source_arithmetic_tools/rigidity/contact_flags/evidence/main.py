"""Exact finite evidence for contact flags and smallest-value-layer separation.

Checks complete integral contact kernels and projection Gram forms, terminal
covering costs at four cuts of each retained source, the full smallest-value
layer in L11327, four native/control multiplication-volume witnesses, original
charts and endpoints, and the signed and cycle controls. Uses exact integers,
Fraction and python-flint; decimal output is explanatory only. Inputs resolve
from this file and the declared sibling normal-window and quotient evidence.
Run from the repository root with uv run --no-sync python -O and this path.
Allow several seconds and 1 GiB. No finite test proves a cofinal source bound.
"""

from pathlib import Path
import sys

from tools import evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "util"))
from flags import checks, run


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    run()
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
