"""Exact unit clearing, finite envelope equality, failed-unit prepends and both control maps.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6026_unit_denominator_price/evidence/main.py

Full in both modes. Python exact integers/fractions and tools only;
normally seconds, no output files. The check covers all 13797 positive-unit endpoint/word pairs with
endpoint at most 40 and length at most 8, every unit suffix cut,
finite-cap envelope equality, and five prepended words per failed-unit
case. It also checks 1778 minus-three and 2032 plus-five pairs and
the minus-cycle repetition formula. These finite grids supplement
the universal algebraic proof; no all-start donor theorem is tested.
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
    from util.unit_code_math import unit_price_checks
    from util.unit_control_math import control_checks

    result = unit_price_checks()
    checker.check(
        'all unit endpoints through40 and words through8', result['count'] == 13797
    )
    checker.check(
        'sharp endpoint5 and restricted endpoint31',
        all(r['unit_price_maximum'] == '1' for r in result['examples']),
    )
    controls = control_checks()
    checker.check(
        'both multiplier controls',
        [r['words_checked'] for r in controls['controls']] == [1778, 2032],
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
