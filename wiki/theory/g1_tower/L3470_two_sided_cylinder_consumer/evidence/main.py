"""Exact finite checks for L3470; see evidence/_index.md for coverage."""

import sys
from pathlib import Path
from tools import Checker, evidence_parser

sys.set_int_max_str_digits(0)
sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import gap_transfer
import two_sided


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    gap_transfer.CHECKER = checker
    gap_transfer.main()
    two_sided.CHECKER = checker
    two_sided.main()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
