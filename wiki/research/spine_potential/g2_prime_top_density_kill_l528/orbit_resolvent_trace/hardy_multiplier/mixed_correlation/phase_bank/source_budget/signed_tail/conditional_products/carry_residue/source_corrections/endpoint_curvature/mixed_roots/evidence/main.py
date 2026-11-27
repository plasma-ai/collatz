# ruff: noqa: E402
"""Evidence for L10285-L10288: endpoint, root and anchored source controls.

Run from the repository root with:
uv run --no-sync python -O <this file's repository-relative path>

Recomputes the primitive four-row relations, exact original-source forcing
and finite telescopes, and all stated Haar sign certificates. Inputs are
the explicit integer sources, cuts and grids in util/; no cached result is
read. Dependencies: Python, NumPy, tools.Checker, and the rational phase,
logarithm, orbit and exact-field helpers in ../../evidence/util/.
Arithmetic: exact integers/rationals plus declared binary64 round-to-nearest
and square root for the certified grids. Runtime: normally under a minute.
--quick retains full coverage. All-parameter identities and infinite cycle
bounds have separate mathematical proofs; these checks do not replace them.
No permanent logarithmic supplier, L528 conclusion or independent tier follows.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / 'util'), str(HERE.parent.parent / 'evidence/util')]
import anchored_certificate
import anchored_transport
import phase_channels
import root_banks
import source_transport


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        records['phase_channels'] = phase_channels.collect()
        phase = records['phase_channels']
        checker.check(
            'primitive homogeneous relations and exact weak-scale signs',
            [
                (r['a'], r['first_order'], r['endpoint_relation_count'])
                for r in phase['homogeneous_relations']
            ]
            == [(1, 6, 180), (3, 10, 10800), (5, 14, 364364)]
            and all(
                Q(r['endpoint_phase_upper']) < 0 for r in phase['homogeneous_relations']
            ),
        )
        checker.check(
            'certified useful-scale homogeneous, background and OOE controls',
            [r['certified_sign'] for r in phase['homogeneous_useful_scale']]
            == ['negative', 'negative', 'positive']
            and phase['actual_background']['certified_lower'] == '1/2000'
            and phase['actual_background']['endpoint_moments'] == [0, 36]
            and phase['mixed_block']['source3']['certified_lower'] == '1/2000000000',
        )
        witness = phase['collision_scope']['diagonal_final_step']
        checker.check(
            'coincidence with a diagonal final step and cycle distinctness exception',
            witness['h'] == 2
            and witness['d'] == -15
            and witness['last_pair'] == [122, 92]
            and phase['collision_scope']['repeated_state_exception']['differences']
            == [0, 0, 0],
        )
        checker.check(
            'dyadic original-source, packet and endpoint identities',
            len(phase['ladder']['originals']) == 10
            and sum(r['exact_points'] for r in phase['ladder']['originals']) == 116
            and len(phase['dyadic_packets']['packet_rows']) == 6
            and all(
                r['exact_packet_reset'] for r in phase['dyadic_packets']['packet_rows']
            )
            and phase['source_nine']['lower'] > 1 / 30,
        )
        records['mixed_roots'] = root_banks.run()
        bank = records['mixed_roots']
        checker.check(
            'mixed-root product telescopes and zero padded old boundaries',
            len(bank['exact']['originals']) == 10
            and all(
                r['exact_product_telescope'] and r['zero_padded_boundary']
                for r in bank['exact']['originals']
            ),
        )
        checker.check(
            'generic rectangle sign fails, including the shallow formal product',
            bank['product_control']['log_rectangle']['interval'][0] > 1 / 50
            and bank['product_control']['phi_rectangle']['interval'][0] > 1 / 100
            and bank['exact']['product_ratio_excess_exact'] == '1/9'
            and bank['exact']['nonorbit_failures']['shallow_product']['forced'] == 50,
        )
        nine = bank['original_source9']
        checker.check(
            'source9 defeats linearization while the full mixed curvature pays locally',
            nine['ratio_excess']['interval'][0] > 1 / 200
            and nine['log_rectangle']['interval'][1] < -1 / 20
            and nine['phi_rectangle']['interval'][1] < -1 / 20,
        )
        records['source_transport'] = source_transport.collect()
        exact = records['source_transport']
        checker.check(
            'original successor densities, both endpoints and exact weak anchor signs',
            len(exact['originals']) == 11
            and sum(r['levels'] for r in exact['originals']) == 132
            and [r['sign'] for r in exact['weak_anchor']] == ['negative', 'positive']
            and all(
                r['quadratic_fourth'] == 2 * r['L'] ** 2 - r['L']
                for r in exact['collision_dispersion']
            ),
        )
        records['anchored_transport'] = anchored_transport.collect()
        anchored = records['anchored_transport']['originals']
        checker.check(
            'anchored four-factor densities and complete arithmetic reset rows',
            len(anchored) == 12
            and sum(r['levels'] for r in anchored) == 288
            and all(
                r['complete_zero_row_transport'] and r['both_endpoints']
                for r in anchored
            ),
        )
        records['anchored_certificates'] = anchored_certificate.collect()
        certified = records['anchored_certificates']
        checker.check(
            'useful-scale anchor signs, old-row loss and positive weighted remainder',
            [r['name'] for r in certified]
            == [
                'actual10_anchor',
                'wrong_anchor',
                'anchor_reduces_actual_cell_credit',
                'old_row_loses_credit_over_pd_window',
                'actual10_positive_phase_remainder',
            ]
            and certified[-1]['certified_lower'] == '1/350',
        )
    except Exception as exc:
        checker.check(
            'all required mathematical obligations completed', False, str(exc)
        )
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'checks.json').write_text(json.dumps(records, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
