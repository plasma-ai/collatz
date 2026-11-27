"""Exact evidence for L2306.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2306_moving_annulus_triangle_supplier/evidence/main.py

Check the obligations in the owning argument through the shared selector
evidence. Inputs resolve by repository paths from this file; no scratch or
cached success is read. Exact integer/rational decisions, tools.Checker,
standard library, under five minutes and 256 MiB. The full declared range
is the default. This is author evidence, not an independent verification.
"""
from pathlib import Path
import json
import sys

from tools import evidence_parser

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence'))
from util import algebra, phases, rounding  # noqa: E402
from util.exact import CHECKER  # noqa: E402


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    print(json.dumps(phases.triangle_refutation(), indent=2))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
