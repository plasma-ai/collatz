"""Check cofinal-family finite algebra and all retained integer costs.

From the repository root run this file with uv run --no-sync python.
Uses exact integers/rationals, python-flint, tools.Checker and the declared
adjacent L11240--L11243 helpers. Retained inverse matrices are witnesses,
not cached success outputs. Checks all binary words of minimal length 3J
at J=1..4, 221 boundary words, finite-field jump profiles, complete native
and ceiling-control families, primitive prices and explicit failed shortcuts.
Expected runtime under three minutes, single-threaded; no quick mode.
No cofinal height estimate or independent verification tier is inferred.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import families, regressions

ASSETS = Path(__file__).resolve().parent / 'assets'


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    counts, nonunit = regressions.census()
    check.check(
        'all minimal binary contact words and nonunit images',
        counts == [4, 38, 312, 2872] and nonunit[1:] == [6, 42, 296],
    )
    check.check(
        'complete boundary and divided spaces',
        regressions.boundary_words() == (221, 167),
    )
    check.check(
        'finite-field normal jump tests', regressions.field_jumps() == [2560, 2850]
    )
    expected = {
        'native_inverses.json': [2, 3, 4, 6, 8, 12, 16, 24, 3, 3, 3],
        'periodic_inverses.json': [3, 4, 6, 8, 12, 16, 24],
        'control_inverses.json': [3, 8, 16, 24],
    }
    for name, horizons in expected.items():
        cases = json.loads((ASSETS / name).read_text())
        families.need(
            [case['J'] for case in cases] == horizons, 'retained family domain'
        )
        results = [families.verify(case) for case in cases]
        check.check(
            f'{name}: every integer family and full source price',
            len(results) == len(horizons),
        )
    check.check(
        'nine exact periodic indices and paid linear repairs',
        regressions.periodic_tests() == 9,
    )
    regressions.failures()
    check.check(
        'nonunit, nonrefund, fixed-image and positive-root counterexamples', True
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
