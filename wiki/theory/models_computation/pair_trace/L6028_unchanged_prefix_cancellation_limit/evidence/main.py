"""Exact transported cancellation, denominator lattice, legal suffixes and multiplier-specific guards.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/evidence/main.py

Full in both modes. Python exact integers/fractions and tools only;
normally seconds, no output files. The actual source 27 is checked through time 59 with every legal
suffix of each transported cancellation candidate. The exact lattice,
full source formula and price are recomputed. The three/five carry
identity is checked at k=2,...,24 and four positive binary lifts,
including a large lift; the five-map guard fails modulo five.
A finite special-source screen and ten complete-source first-gain
calibrations are exploratory context, not universal coverage. The
eventual limitation is conditional on finite completion and follows
from the proof, not the finite grids.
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

    from util.transfer_math import cancellation
    from util.unchanged_prefix_math import family_screen, first_gain, hg_opportunities

    rows = hg_opportunities(27, 59)
    checker.check(
        'all maximal odd-run opportunities through59',
        [(r['s'], r['end'], r['defect']) for r in rows]
        == [(23, 26, 17), (33, 41, 23), (41, 47, 28), (52, 55, 35), (56, 59, 36)],
    )
    checker.check(
        'first four fail and the final exact suffix gains',
        all(F(r['best_suffix_gain']) < 1 for r in rows[:-1])
        and rows[-1]['best_source'] == 15
        and rows[-1]['suffix'] == '1'
        and F(rows[-1]['best_suffix_gain']) > 1,
    )
    audit = cancellation()
    checker.check(
        'three-specific full-guard cancellation',
        audit['whole_cylinder_cases'] == 184
        and audit['five_words_at_40'] == 863341748498,
    )
    checker.check(
        'special-source screen scope',
        family_screen()
        == {
            'direct_odd_incoming': 95,
            'two_step_contraction': 114,
            'even_k_hg': 10,
            'remaining': 9,
        },
    )
    gains = [first_gain(2**k - 1) for k in (3, 4, 5, 6, 7, 8, 9, 11, 13, 15)]
    checker.check(
        'unrestricted first-gain calibration',
        [r['first_gain'] for r in gains] == [7, 6, 0, 8, 15, 10, 1, 0, 0, 47],
    )
    units = [first_gain(n, units_only=True) for n in (5, 31, 1567)]
    checker.check(
        'unit first-gain calibration retains the changed source domain',
        [(r['first_gain'], r['source']) for r in units] == [(2, 4), (56, 23), (7, 703)],
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
