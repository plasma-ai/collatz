"""Replay native exception, determinant and localized-kernel constructions.

From the repository root run uv run --no-sync python followed by this
file's repository-relative path. Default and --quick run the same exact
suite, taking a few seconds on one core and less than 1 GiB. No PDF,
optimizer, network access or private artifact is required. Every predicate
remains active under python -O. Finite checks do not prove native exclusion;
the general claims rely on their separately written arguments.
"""
from pathlib import Path
import json
from tools import Checker, evidence_parser
from util import checks, multiscale


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    expected = json.loads((Path(__file__).parent/'assets/exact_witnesses.json').read_text())
    groups = (
        ('native exception ranks and dense two-base midpoint', checks.exception_tests, None),
        ('finite positive-source Hankel witnesses', checks.determinant_tests, 'determinant_tests'),
        ('periodic exceptions and positive 3/2 control', checks.periodic_tests, None),
        ('centered Hankel bound and exact finite order threshold', checks.centered_hankel_tests, 'centered_hankel_tests'),
        ('localized rational kernel bounds and actual surviving sources', checks.localized_kernel_tests, 'localized_kernel_tests'),
        ('coupled residue and endpoint refinement', checks.lifting_test, None),
        ('same-original native cycles through 32 laps', checks.native_cycles, 'native_controls'),
        ('multiscale projections, annular counts and conditional tail', multiscale.run, 'multiscale'),
    )
    for name, test, key in groups:
        try:
            result = test()
            if key is not None and result != expected[key]:
                raise ArithmeticError('retained exact witness mismatch')
        except Exception as error:
            checker.check(name, False, repr(error))
            return checker.finish()
        checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
