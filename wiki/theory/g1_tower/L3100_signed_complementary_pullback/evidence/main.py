"""Check signed four-row identities, complete prefixes, and three controls.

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
for location in [HERE / 'util']:
    sys.path.insert(0, str(location))

from checking import CHECKER
import interface_checks as checks


def main():
    evidence_parser('Check signed four-row identities, complete prefixes, and three controls.', quick=False).parse_args()
    checks.check_det()
    checks.corrected_content()
    checks.four_row_repair()
    checks.noncyclotomic_example()
    checks.cycle_controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
