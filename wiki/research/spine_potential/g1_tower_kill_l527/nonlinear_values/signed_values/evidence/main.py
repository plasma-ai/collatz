"""Exact evidence for L3486-L3489 and signed precision transport.

Run: uv run --no-sync python <this path>
Recomputes 8190 cone residues, 510 signed diamonds, rational and orbit
controls, finite gap-rank certificates and 18 quadratic-to-linear kernels.
The full run also reconstructs the 156-operation block walk, 48 independent
two-symbol shallow fillings, and 33 wider-cell cases with 1339 transport
updates. --quick omits these three block experiments and explicitly reports
that reduced domain. Integer/rational arithmetic uses single-threaded flint;
decimal logarithms are display data only. Runtime is several minutes.
Depends on the retained evaluation_fibers/evidence/util helpers and its two
shallow-cell endpoint fixtures, resolved relative to this file. No scratch
file, saved success report or source theorem is an input. All checks remain
active under python -O. No finite result asserts a universal H1 gain.
"""

from __future__ import annotations

import json
from pathlib import Path

import flint
from util import (
    blocks,
    cell_walk,
    cells,
    cone_audit,
    envelope,
    gap_rank,
    geometric_h1,
    linear_map,
    precision,
    signed_controls,
)
from util.shared import sections

from tools import Checker, evidence_parser


def main() -> int:
    """Reconstruct all required mathematical objects before testing them."""
    args = evidence_parser(__doc__ or '').parse_args()
    flint.ctx.threads = 1
    check = Checker()
    output = {}
    output['cone'] = cone_audit.run()
    check.check(
        'exact cone inverse hypotheses and rational endpoints',
        output['cone']
        == {
            'residues': 8190,
            'cone_inverse_hypotheses': 1373,
            'integer_trap_hypotheses': 73,
            'rational_bound_cases': 2992,
        },
    )
    output['diamonds'] = envelope.brute(8)
    check.check(
        'all 510 small signed diamonds',
        output['diamonds']['exhaustive_residues'] == 510,
    )
    output['envelopes'] = envelope.rows(256)
    output['signed_controls'] = signed_controls.run()
    check.check(
        'both offsets and multipliers keep their integer ceilings',
        len(output['signed_controls']) == 5,
    )
    output['geometric_h1'] = geometric_h1.run()
    check.check(
        'both exact geometric-ramp domains',
        [x['ratio'] for x in output['geometric_h1']] == [[3, 2], [8, 5]],
    )
    output['rank'] = gap_rank.run()
    check.check(
        '180 arbitrary gap windows and ten actual-word jets',
        output['rank']['random_gap_tests'] == 180
        and len(output['rank']['samples']) == 10,
    )
    output['map'] = linear_map.run()
    check.check(
        '18 complete kernels and 169 image-preserving basis vectors',
        len(output['map']) == 18
        and sum(x['kernel_rank'] for x in output['map']) == 169,
    )
    check.check(
        'zero images and actual roots remain excluded from gains',
        sum(not any(r['pair']) for x in output['map'] for r in x['records']) == 5
        and sum(r['actual_root'] is True for x in output['map'] for r in x['records'])
        == 142,
    )

    if not args.quick:
        output['old_blocks'] = blocks.run(sections.walk_blocks())
        check.check(
            '156 fresh full-kernel updates give signed credits 8,9,4',
            len(output['old_blocks']['rows']) == 156
            and [x['transport_credit'] for x in output['old_blocks']['summary']]
            == [8, 9, 4],
        )
        output['two_symbol_cells'] = [
            cell_walk.run(s, choice) for s in (5, 6) for choice in range(1 << (s - 1))
        ]
        check.check(
            '48 complete two-symbol fillings and 2501 updates',
            len(output['two_symbol_cells']) == 48
            and sum(x['operations'] for x in output['two_symbol_cells']) == 2501,
        )
        check.check(
            'tested two-symbol block credits stay positive',
            all(x['credit'] > 0 for x in output['two_symbol_cells']),
        )
        wider = [cells.attempt(5, [code]) for code in range(32)] + [
            cells.attempt(8, [21])
        ]
        check.check(
            '33 wider-cell cases reconstruct their full images',
            all('failure' not in x for x in wider),
        )
        if any('failure' in x for x in wider):
            return check.finish()
        output['wider_cells'] = wider
        check.check(
            '1339 actual shared-fiber updates',
            sum(x['operations'] for x in wider) == 1339,
        )
        check.check(
            'block 8 refutes positive signed transport in every block',
            wider[-1]['operations'] == 70 and wider[-1]['credit'] == -3,
        )
        repaired = [precision.run(item) for item in wider]
        output['retained_precision'] = repaired
        check.check(
            'block 8 has no tied optimum that repairs its credit',
            repaired[-1]['ties'] == [1],
        )
        check.check(
            'retained precision repairs block 8 with credit 18',
            repaired[-1]['common_order_credit'] == 6
            and repaired[-1]['retained_order_credit'] == 18,
        )
        check.check(
            'every tested retained-precision update has nonnegative paid credit',
            all(r['credit'] >= 0 for item in repaired for r in item['rows']),
        )
        controls = precision.controls(
            [repaired[-1]['initial_order']]
            + [r['retained_order'] for r in repaired[-1]['rows']]
        )
        output['precision_controls'] = controls
        check.check(
            'six actual integer controls retain zero total credit',
            len(controls) == 6 and all(x['credit'] == 0 for x in controls),
        )
    else:
        print('QUICK: complete block and shallow-cell experiments omitted.')

    destination = Path(__file__).resolve().parent / 'output'
    destination.mkdir(exist_ok=True)
    (destination / 'results.json').write_text(
        json.dumps(output, indent=2, default=str) + '\n'
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
