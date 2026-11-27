"""Exact block constants and source-occupancy repair diagnostics.

Inputs resolve from this script. The full check takes a few seconds and uses
exact fractions and outward integer intervals; it performs no network calls
and writes no files. The universal argument is in the proof, not a census.
"""
from tools import Checker, evidence_parser
from util.checks import anchored_block_cut, single_dip_test, slack_test
from util.checks import actual_high_segment, native_controls


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, operation in (
        ('anchored-block bounds, depth band and denominator cross-check', anchored_block_cut),
        ('364 lengths cover every fixed-prefix single excursion at depth 38', single_dip_test),
        ('ordered 17-letter depth-one assignment with slack resets', slack_test),
        ('83 actual adaptive-depth high vertices with ordered assignment and 15 resets', actual_high_segment),
        ('seven native controls and signed relative-slack identities', native_controls),
    ):
        try:
            operation()
            checker.check(label, True)
        except (ValueError, TypeError, KeyError, IndexError, OSError, ZeroDivisionError) as exc:
            checker.check(label, False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
