"""Exact evidence for positive forms, repetition reserves and guarded mergers.

Checks all residues modulo 2^V for V=1,...,10; 60 repeated actual prefixes;
40 changing-source transfers; one fixed two-prime pullback; 12 adjacent
Hermite form pairs, 36 pre-coupled forms, 12 free-coefficient lattices;
345 original/companion mergers and 78 contraction inequalities plus four
mixed histories. Native control cycles and exact failure witnesses are kept.

Integer, Fraction and python-flint arithmetic only; no floating-point decision
or cached output is used. Full and --quick have identical coverage. Normally
under two minutes. These finite checks support the stated identities and
witnesses, not a universal convergence or occupation theorem.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/main.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from codes.util.common import bind as bind_codes
from util import (
    contractive_blocks,
    controls,
    coupled_forms,
    exit_bridge,
    form_lattice,
    hermite_pair,
    positive_transfer,
    ternary_content,
)
from util.common import bind, require

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker(quiet=True)
    bind(checker)
    bind_codes(checker)
    for module in (
        positive_transfer,
        controls,
        ternary_content,
        hermite_pair,
        coupled_forms,
        form_lattice,
        exit_bridge,
        contractive_blocks,
    ):
        result = module.run_suite()
        if module is controls:
            row = result['exit_witnesses'][0]
            require(
                (row['R'], row['Z_exit'], row['first_paid_clock'])
                == (2752071630848, 434821824893101, 63),
                'uncovered original and forward-payment clock',
            )
            z = row['Z_exit']
            s = controls.vp(z - 7)
            next_z = 7 + 3**s * ((z - 7) // 2**s)
            k = controls.vp(next_z)
            require(
                (s, next_z, k) == (1, 652232737339648, 8)
                and (3 ** (k - 6) * (next_z // 2**k) - 1025) % 2048 == 128,
                'center-eight exit misses both terminal and closed guards',
            )
        if module is ternary_content:
            row = result['rows'][11]
            require(
                (
                    row['raw_pulled_margin'],
                    row['primitive_pulled_margin'],
                    row['common_v3'],
                )
                == (-99, 254, 223),
                'full ternary-content witness',
            )
        if module is hermite_pair:
            row = result['eliminated_forms'][-1]
            require(
                (row['height_bits'], row['certified_remainder_v2']) == (4126, 4079),
                'adjacent Hermite witness',
            )
        if module is coupled_forms:
            row = next(r for r in result if r['n'] == r['m'] == 16)
            require(
                (row['sum_height'], row['v2_remainder']) == (6982, 6735),
                'pre-coupled witness',
            )
            require(
                all(r['positive'] for r in result),
                'all retained coupled forms positive',
            )
        if module is form_lattice:
            row = next(r for r in result['forms'] if r['n'] == 16 and r['extra'] == 1)
            require(
                (
                    row['binary_precision'],
                    row['integral_span_margin'],
                    row['ternary_saturated_margin'],
                )
                == (6355, 822, 840),
                'free-coefficient content repair',
            )
            require(
                all(r['positive_margin'] == 2 for r in result['negative_control']),
                'full-index negative control',
            )
        if module is exit_bridge:
            rows = result['witnesses']
            require(
                rows[4]['R'] == '15281228208204564109940953923153777909916590178304'
                and rows[5]['R']
                == '387664151537897049892589599340631690959551029346304',
                'retained sharp and failed cost originals',
            )
            reentry = rows[2]['odd_exit_reentries'][0]
            require(
                rows[2]['R'] == '1458405621293729898856448'
                and reentry['Z_exit'] == '230425177374424994518051501'
                and reentry['reentry_Z'] == '345637766061637491777077248'
                and rows[2]['merger_before_forward_rank_payment'],
                'unchanged original with legal odd-exit reentry',
            )
            require(
                rows[4]['quotient_clocks'] == [25, 22]
                and rows[4]['exact_correction_norm'] == 47,
                'sharp four-block correction',
            )
            require(
                rows[5]['exact_correction_norm'] == 53
                and not rows[5]['eighth_power_paid'],
                'five-block cost obstruction',
            )
            require(
                rows[5]['least_meeting_clock_sum'] == 53,
                'no earlier meeting within retained prefixes',
            )
        if module is contractive_blocks:
            require(
                result['finite_guard_inequalities'] == 78,
                'complete contracting parameter domain',
            )
        print(module.__name__ + ': exact finite checks completed', flush=True)
    print(
        'Scope: author evidence; universal positive-vector height and source coverage remain open.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
