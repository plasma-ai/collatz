"""Exact evidence for paid Z9 families and rational H1 scaling chains.

Run from the repository root:
uv run --no-sync python wiki/research/minimum_source_descent/paid_families/evidence/main.py

Checks: the BB head, return grammar, cofinite-B supplier and short-A
entrances; native controls; three rational H1 classes; the gain and modular
nonreturn witnesses; and the declared finite center, slope and fractional
chain compilers. All failures remain active under Python -O.

Arithmetic: Python integers/Fraction, except NumPy int64 in the bounded
length-24 deposit decoder. Dependencies: repository tools and NumPy.
Inputs are the explicit words in the local helpers and deterministic seeds;
no cached outputs, network, local plans or scratch files are read.
Full mode normally takes a few minutes. --quick omits the three finite
compiler censuses, retaining all symbolic-family and finite witness checks.
The all-parameter proofs are on the claim pages. No finite replay proves
ordinary infinite realization, source incidence, E_min9 or H1 DOMAIN.
"""

from contextlib import redirect_stdout
import io
import sys
import time

from tools import Checker, evidence_parser
from util import bb_head, centers, cofinite, fractional, gain, rational
from util import returns, slope_search


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    legs = [
        ('native BB cylinder and 96 ordinary histories', bb_head.main),
        ('return grammar, entries, controls and 286 ordinary histories', returns.main),
        ('cofinite-B identities, short-A entries and 200 ordinary histories', cofinite.main),
        ('rational H1 classes, grouping and fixed-parse denominator sample', rational.main),
        ('gain head and modular nonreturn witnesses', gain.main),
    ]
    if not args.quick:
        legs += [
            ('finite matching-core center compilers and full-state dead words', centers.main),
            ('910 dyadic slope compilers with full-state dead words', slope_search.main),
            ('fractional H1 compiler and complete ordinary chain replays', fractional.main),
        ]
    else:
        print('Reduced coverage: center, slope and fractional-chain censuses omitted.')
    for name, run in legs:
        started = time.monotonic()
        output = io.StringIO()
        try:
            with redirect_stdout(output):
                run()
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
            print(output.getvalue()[-2000:])
        else:
            checker.check(name, True)
        print(f'    elapsed {time.monotonic() - started:.2f}s', flush=True)
    # These are meaningful negative controls for the shared failure protocol.
    try:
        returns.follow(2, '1')
    except ValueError:
        rejected = True
    else:
        rejected = False
    checker.check('incorrect prescribed parity is rejected', rejected)
    checker.check('impossible cofinite-B carry is rejected',
                  cofinite.decode(-1, 9, 6) is None)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
