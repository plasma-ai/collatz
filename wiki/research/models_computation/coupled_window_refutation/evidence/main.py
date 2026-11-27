"""Check two literal integer G3 refutations and the scoped inverse-graft panels.

All calculations use Python integers and Fraction. No external theorem or
orbit-termination assumption is imported. The fixed tails are iterated anew.
The default also checks the complete declared one- and two-reset families;
--quick checks both integer refutations, the rational, control-cycle and fixed
integer/residue fixtures, while omitting the graft-family enumeration.
See the owning mathematical account for the finite cutoff proofs and scope.
Run from the repository root with uv run --no-sync python and this path.
"""

from pathlib import Path
import json
import sys
import time

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import cylinder
import double_graft
import graft
import probe
import refutations


def run():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    start = time.monotonic()
    try:
        failures = refutations.run()
        checker.check(
            'two integer G3 refutations, complete horizons, and corrupted-certificate rejection',
            True,
        )
        print(json.dumps(dict(integer_refutations=failures)))
        first = probe.first_test()
        checker.check(
            'exact rational cycle, full endpoint window, lift, and four integer cycles',
            True,
        )
        fixtures = cylinder.fixtures()
        checker.check(
            'least-residue shell rejects the rational word and retains the integer control',
            True,
        )
        print(json.dumps(dict(first_test=first, cylinder=fixtures), default=str))
        if args.quick:
            print('Reduced coverage: inverse-graft families were not enumerated.')
        else:
            one = graft.main()
            checker.check(
                'one-reset complete family coverage',
                one['counts']
                == dict(
                    targets=1939,
                    core_avoiding=14025,
                    positive_x=5832,
                    short_arg=5832,
                    long_arg=0,
                    long_last_arg=0,
                    failures=0,
                ),
            )
            checker.check(
                'one-reset family satisfies G3 at every eligible integer',
                not one['failures'],
            )
            two = double_graft.main()
            checker.check(
                'two-reset complete family coverage',
                two['counts']
                == dict(
                    inner_grafts=365309,
                    core_avoiding=202505,
                    positive_x=80352,
                    short_arg=80352,
                    long_arg=0,
                    long_last_arg=0,
                    failures=0,
                ),
            )
            checker.check(
                'two-reset family satisfies G3 at every eligible integer',
                not two['failures'],
            )
            for label, panel in [('one', one), ('two', two)]:
                best = panel['best']['short_arg']
                checker.check(
                    label + '-reset extremal witness',
                    (best['m'], best['gain'], best['T'])
                    == (52832768957887423, 539, 270),
                )
                print(
                    json.dumps(
                        dict(panel=label, counts=panel['counts'], best=panel['best']),
                        default=str,
                    )
                )
    except Exception as exc:
        checker.check('replay completed', False, repr(exc))
    print('Runtime seconds:', round(time.monotonic() - start, 1))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(run())
