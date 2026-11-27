"""Exact author evidence for cyclic prefix subsolutions and failed suppliers.

Default: all retained constructions, the 93474-word finite scan, the compiled
critical floor reconstruction, and every listed physical control. --quick
omits only that scan and the compiled critical reconstruction; it still
replays every row of the critical witness, all prefix and finite descent
tests, and signed residue carries. A C++17 compiler is needed in both modes.
No cached success output is consumed and all checks survive python -O.
"""

import subprocess

from tools import Checker, evidence_parser
from util import floor_cycles, floor_tests, least_residues, literal_slack
from util import odd_segments, prefix_envelopes
from util.common import OUTPUT


def main():
    args = evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if args.quick:
        print('REDUCED COVERAGE: omitting the 93474-word scan and compiled '
              'critical floor reconstruction; replaying the critical witness '
              'rows does not check its greatestness.', flush=True)
    checks = [
        ('valuation scan and six physical controls',
         lambda: floor_cycles.main(quick=args.quick)),
        ('small scalar comparisons, five lanes and critical floor witness',
         lambda: floor_tests.main(quick=args.quick)),
        ('148 actual odd-endpoint segments', odd_segments.main),
        ('overlapping prefixes, depth-four countermodel and critical source',
         prefix_envelopes.main),
        ('literal return calibration and three finite correction windows',
         literal_slack.main),
        ('signed least-residue carries and physical offset-59 replay',
         least_residues.main),
    ]
    checker = Checker()
    try:
        for name, run in checks:
            print('CHECK:', name, flush=True)
            try:
                run()
                checker.check(name, True)
            except (ValueError, ArithmeticError, RuntimeError, OSError,
                    KeyError, IndexError, subprocess.SubprocessError) as error:
                checker.check(name, False, str(error))
    finally:
        (OUTPUT / 'floor_sweep').unlink(missing_ok=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
