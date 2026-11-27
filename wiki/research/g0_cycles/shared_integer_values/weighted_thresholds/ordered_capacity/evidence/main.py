"""Reconstruct ordered-capacity certificates, shadows, and literal controls."""

from tools import Checker, evidence_parser
from util import checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, test in [
        ('native embedding below the one-third threshold', checks.native),
        ('six pair-packing words and anchored exclusions', checks.packing),
        ('two exact rank inversions and overlap bounds', checks.inversions),
        ('fixed-depth ordered shadow and original-floor calibration', checks.fixed),
        ('eleven height-budget tests and seventy-five bridge words', checks.supplier),
        ('ten literal multiplier, sign, and offset controls', checks.controls),
        ('context complexity, binary packing and finite first-contraction tests', checks.ancillary),
    ]:
        try:
            test()
            checker.check(label, True)
        except (ValueError, TypeError, KeyError, IndexError, OSError, ZeroDivisionError) as exc:
            checker.check(label, False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
