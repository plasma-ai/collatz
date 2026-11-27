"""Check coupled reset transport, all retained complete subintervals, and the cycle control."""

import sys
from pathlib import Path
from tools import evidence_parser

AREA = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(AREA / 'L3463_complete_reset_transport/evidence/util'))
sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import reset_common as base

import transport
import cone_checks
import shadow_checks
import json


def main():
    evidence_parser(__doc__).parse_args()
    transport.check_global()
    transport.check_reset()
    q = base.qm.Quotient(base.ex.burst(306), 80, 153)
    chosen = json.loads(
        (
            AREA / 'L3455_real_tail_lift_bound/evidence/assets/burst_80_153.json'
        ).read_text()
    )['new_images']
    cone = cone_checks.inspect(q, 'burst', chosen)
    base.ck(
        not cone['nonnegative_contact_allowed_monomials'],
        'burst positive coefficient cone is zero',
    )
    base.ck(
        all(r['sign_guard'] and r['nonunit_slope'] for r in cone['rows']),
        'both retained burst rows escape',
    )
    base.ck(
        cone['rows'][1]['above_infinite_burst_shadow_cone'],
        'second row lies above the infinite positive shadow cone',
    )
    _, phi, (a, b, bank, T) = base.moved()
    q = base.qm.Quotient(phi, 48, 87, a, b, 3, bank, T)
    e = q.common_precision
    f = sum(c * pow(2, k, 2**e) * pow(3, -k, 2**e) for k, c in enumerate(phi)) % 2**e
    cone_checks.inspect(q, 'moved_prefix', base.ex.gauss([[2**e, 0], [f, 1]], q.metric))
    shadow = shadow_checks.check_shadows()
    base.ck(
        [len(r['finite_suffix_dominant_pairs']) for r in shadow]
        == [20, 20, 20, 3, 3, 3],
        'declared shadow pair coverage',
    )
    base.ck(
        all(
            p['raw']['max_dyadic_extra'] == 0
            for r in shadow
            for p in r['finite_suffix_dominant_pairs']
        ),
        'no unaligned cancellation in the retained grid',
    )
    return base.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
