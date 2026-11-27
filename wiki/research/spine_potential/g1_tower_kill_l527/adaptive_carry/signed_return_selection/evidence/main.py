"""Replay finite weighted-phase repairs and explicitly bounded period profiles.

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
import repairs
import profiles


def main():
    evidence_parser('Replay finite weighted-phase repairs and explicitly bounded period profiles.', quick=False).parse_args()
    repairs.retained_forms()
    repairs.weighted_phases()
    repairs.four_phase_repair()
    profiles.run_profiles()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
