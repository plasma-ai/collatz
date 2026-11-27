"""Exact 20000-step five-map control and complete smaller-source cycle pool.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6029_five_map_tight_prefix/evidence/main.py

Full in both modes. Python exact integers/fractions and tools only;
normally seconds, no output files. Every step through 20000 is recomputed using integers: no repeats,
strict noncontraction, monotone completion, shifted-completion
increments, avoidance of the completed smaller-source pool, terminal
odd/digit counts and the exact rational completion bracket. The
proof's finite source reduction and positive-cycle attenuation extend
this to every incoming head at the checked endpoints. Unboundedness
and the infinite completion bound are not computed or asserted.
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
    from util.transfer_math import five_seven

    result = five_seven()
    checker.check(
        'every checked prefix meets all exact orbit inequalities',
        result['horizon'] == 20000
        and result['odds'] == 9950
        and result['digits'] == 936,
    )
    checker.check(
        'unique minimum clock',
        result['minimum_clock'] == '5/4' and result['minimum_at'] == 2,
    )
    checker.check(
        'complete physical source pool',
        result['complete_possible_gain_sources'] == list(range(1, 8)),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
