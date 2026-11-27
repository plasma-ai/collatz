"""Check convex occurrences and full primitive formulas on diffuse ramps.

Exact integers and Fractions carry all obligations. Floating logarithms are
exploratory displays only. Run from the repository root with uv run --no-sync
python followed by this file path. Expected runtime: seconds to a few minutes.
No finite range proves an infinite supplier. No files are written.
"""
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
REPO = next(p for p in HERE.parents if (p / 'pyproject.toml').exists())
for location in [HERE / 'util', REPO / 'wiki/theory/g1_tower/L3100_signed_complementary_pullback/evidence/util']:
    sys.path.insert(0, str(location))

from checking import CHECKER
import ramp_checks
import banks


def main():
    evidence_parser('Check convex occurrences and full primitive formulas on diffuse ramps.', quick=False).parse_args()
    ramp_checks.convex_selection()
    ramp_checks.exact_ramp_bounds()
    ramp_checks.bounded_increment_checks()
    banks.compare_stages()
    banks.ramp_banks()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
