"""Exact finite checks for rank-gap digits and Perron mixed-cut failures.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/evidence/main.py

Reconstructs twenty retained rational sources and integer controls, checks
304 refinement stages and 608 two-order endpoints, certifies opposite signs
of the two stated functionals by exact rational root brackets, and checks
the integer terminal rectangles. Uses only the standard library and tools.
Normally takes under one minute and less than 1 GiB. No output cache is read
or written. Every obligation is active under python -O. The universal
identities have a separate written proof; this finite check neither proves
ordinary zero exclusion nor independently verifies that proof.
"""

from util.mixed import control_checks, sign_witnesses
from util.profiles import profile_checks

from tools import Checker, evidence_parser


def main() -> int:
    """Run all declared finite obligations and propagate failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    try:
        profile_checks()
        check.check('twenty sources: exact rank-gap digits and both row refinement orders', True)
        sign_witnesses()
        check.check('opposite mixed and quadratic signs on surviving literal unit sources', True)
        check.check('strict positive Perron deficit with an exact failed rank floor', True)
        control_checks()
        check.check('eight integer controls: binary/ternary rows, signs and terminal rectangles', True)
    except (ValueError, TypeError, KeyError, IndexError, OSError, ZeroDivisionError) as exc:
        check.check('exact evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
