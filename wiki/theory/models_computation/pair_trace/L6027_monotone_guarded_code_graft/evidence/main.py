"""Full guards and exact partition checks for monotone and localized inverse-code grafts.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/evidence/main.py

Full in both modes. Python exact integers/fractions and tools only;
normally seconds, no output files. The input `assets/base_code.json` is the numerical certificate from
Applegate--Lagarias, arXiv:math/0103054v1, Table 2, preprint p. 11:
residues are stored as integers, together with ternary depth and inverse
binary words. The displayed rows were checked against the page image.
The code independently verifies every full guard, source unit, prefix
exclusion and count bound, and the disjoint partition of Haar mass 2/3.
It reconstructs the 1567/703 witness, both monotone grafts and the
localized 2287 graft, checks five full source lifts and 1127 old finite
heads. The all-endpoint inclusion and cofinality follow from the proof,
not finite samples. No library text or unexamined outside theorem is
an executable premise.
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
    from util.unit_code_math import graft_checks
    from util.unit_witness_math import witness_checks

    result = graft_checks(Path(__file__).resolve().parent / 'assets/base_code.json')
    checker.check(
        'whole-head unrolling has16 expansions and19 alternatives',
        len(result['first_graft']['expansions']) == 16
        and result['first_graft']['target_word_count'] == 19,
    )
    checker.check(
        'internal repair uses72 ternary cells',
        result['localized_repair']['row_count'] == 72,
    )
    checker.check(
        'sequential refinement keeps both donors', result['final_row_count'] == 168
    )
    checker.check(
        'explicit nonmonotone replacement witness',
        result['replacement_loses_word'] == '00110'
        and result['replacement_lost_source'] == 31750,
    )
    checker.check(
        'finite old-language probes', result['retained_finite_words_tested'] == 1127
    )
    witness = witness_checks()
    checker.check(
        'complete unit source pool at2287',
        witness['unit_sources_completed'] == 1524
        and len(witness['high_clock_heads']) == 9
        and witness['unit_maximum_at_2287'] == '3486784401/1073741824',
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
