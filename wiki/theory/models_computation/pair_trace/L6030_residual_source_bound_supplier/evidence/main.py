"""Complete positive unit source pools refute source-bound supply at 31 and 41.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/evidence/main.py

Full in both modes. Python exact integers/fractions and tools only;
normally seconds, no output files. Every positive unit source below 31 and below 41 is followed until
its actual repeat, required to be in the trivial cycle; an unresolved
trajectory fails the check. The exact source bound and positive-cycle
argument cover all incoming lengths. No finite inverse-depth cutoff
is substituted for that reduction, and no all-time statement about
the original source is inferred.
"""

from __future__ import annotations

import sys
from pathlib import Path

from tools import Checker, evidence_parser

COMMON = Path(__file__).resolve().parents[5] / (
    'research/spine_potential/g2_prime_top_density_kill_l528/leads/'
    'post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/evidence'
)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    sys.path.insert(0, str(COMMON))
    checker = Checker()
    from fractions import Fraction as F

    from util.unit_code_math import clock, complete_unit_maximum, inverse

    results = [complete_unit_maximum(x) for x in (31, 41)]
    checker.check(
        'all possible improving unit sources completed',
        all(r['maximum'] == '1' and not r['hits_below_x'] for r in results),
    )
    checker.check(
        'actual cap-crossing prefix', inverse(31, '01') == 41 and clock('01') == F(3, 4)
    )
    checker.check(
        'cap drops but the required continuation is absent',
        F(3, 4) * 41 == F(123, 4) < 31 and F(4, 3) > 1,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
