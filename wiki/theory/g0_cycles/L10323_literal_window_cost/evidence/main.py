"""Check the compressed rational counterexample to L10323.

Run from the repository root: uv run --no-sync python -O
wiki/theory/g0_cycles/L10323_literal_window_cost/evidence/main.py
Uses exact fractions and outward-rounded binary integer intervals. It checks
the two blocks, all their depth-38 source thresholds, all 202675 block dips,
height, nonintegrality, and the bound proving every record steep. Runtime is
about two seconds; no expanded 61207850-letter word or cached result is needed.
The mathematical compression and simplicity arguments are in _refutation.md.
"""
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.certificate import certify, controls


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    data = json.loads((Path(__file__).parent/'assets'/'blocks.json').read_text())
    try:
        result = certify(data)
        checker.check('compressed simple nonintegral all-steep cycle passes every window', True)
        print('K, E, t:', result['period'], result['exponent_sum'], result['depth'])
        print('fixed source enclosure:', *(float(x) for x in result['fixed']))
        print('height enclosure:', *(float(x) for x in result['height']))
        print('minimum source margin:', float(result['margin']))
        print('uniform record exposure lower bound:', float(result['exposure']))
        print('repeated singleton source class and modulus:',
              result['singleton_class'], result['singleton_modulus'])
    except (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError) as exc:
        checker.check('compressed rational counterexample', False, str(exc))
    try:
        controls()
        checker.check('seven native controls at four depths', True)
    except (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError) as exc:
        checker.check('native controls', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
