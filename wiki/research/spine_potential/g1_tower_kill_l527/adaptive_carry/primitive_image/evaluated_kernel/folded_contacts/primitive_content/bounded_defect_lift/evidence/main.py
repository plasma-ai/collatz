"""Recompute finite coupled-branch and digital-repair failures exactly.

Default: nine common convolutions, eleven free-branch contacts, twenty-four
weighted contacts, eleven digital polynomials, six independently eliminated
dyadic branch cases, and exact cyclotomic/operator rank grids. --quick keeps
the first common, free-branch and digital examples, six small weighted
examples, three dyadic orders with one contact, and reduced rank grids.
Uses the retained L3969 construction helpers and their stated dependencies.
All comparisons of gain signs are exact and all guards survive -O.
Runtime may be several minutes. These finite negative examples do not bound
all kernel directions, all nonlinear constructions, or eventual gains.
"""

# ruff: noqa: E402
from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
HELPERS = (
    ROOT / 'wiki/theory/g1_tower/L3969_bounded_defect_coefficient_lift/evidence/util'
)
sys.path.insert(0, str(HELPERS))
from coupled_type1 import coupled
from digital_hankel import construct
from guards import checker, require
from morphic import common, csk, fast_setup
from operator_content import cyclotomic, operators


def main():
    args = evidence_parser(__doc__).parse_args()
    common_grid = (
        [(2, 1)]
        if args.quick
        else [(2, n) for n in (1, 2, 4, 6, 8, 12)] + [(4, 1), (4, 2), (8, 1)]
    )
    common_rows = []
    for order, n in common_grid:
        row = common(order, n, fast_setup(order * (4 * order * n + n + 2) + 16))
        require(
            row['exact_gain_negative'] and row['prefix_root_negative'],
            'common convolution: actual nonzero primitive gain is negative',
        )
        common_rows.append(row)
        print(f'Common convolution {order},{n}: checked.', flush=True)
    free_grid = (
        [(2, 1)]
        if args.quick
        else [(2, d) for d in (1, 2, 3, 4, 6, 8, 12)] + [(4, d) for d in (1, 2, 3, 4)]
    )
    free = [coupled(order, degree) for order, degree in free_grid]
    weighted = [
        coupled(2, degrees, multiple)
        for n in ((1,) if args.quick else (1, 2, 4, 6))
        for degrees in ((2 * n, n), (n, 2 * n), (n, n))
        for multiple in (1, 2)
    ]
    require(
        all(
            r['exact_gain_negative']
            and r['exact_charge_gain_negative']
            and r['prefix_root_negative']
            for r in free + weighted
        ),
        'all specified free and weighted contacts have negative fully paid gain',
    )
    digital_grid = (
        [(2, 1)]
        if args.quick
        else [(N, L) for N in (2, 3, 4) for L in (1, 2, 4)] + [(7, 1), (7, 2)]
    )
    digital = []
    for N, L in digital_grid:
        row = construct(N, L)
        require(
            row['exact_gain_negative'] and row['coefficients_one_sign'],
            'digital polynomial: negative primitive gain and no positive root',
        )
        digital.append(row)
        print(f'Digital polynomial {N},{L}: checked.', flush=True)
    require(
        (len(common_rows), len(free), len(weighted), len(digital))
        == ((1, 1, 6, 1) if args.quick else (9, 11, 24, 11)),
        'complete finite repair grids',
    )
    data = fast_setup(150)
    baselines = [csk.truncation(cut, data) for cut in (4, 8, 16)]
    require(
        baselines[0]['exact_gain_positive']
        and all(row['exact_gain_negative'] for row in baselines[1:]),
        'exact same-source truncation baselines after the original prefix',
    )
    component = [
        csk.csk_interleaved(n, 4 * n, data) for n in ((4,) if args.quick else (4, 12))
    ]
    require(
        all(row['exact_gain_negative'] for row in component),
        'specified separate-component kernels have negative primitive gain',
    )
    branches = [
        csk.coupled_branches(order, nb, 4 * order * nb + order, data)
        for order in (2, 4, 8)
        for nb in ((1,) if args.quick else (1, 2))
    ]
    require(
        all(r['exact_gain_negative'] and r['prefix_root_negative'] for r in branches),
        'independent dyadic branches fail after original primitive image division',
    )
    ranks = [
        cyclotomic(n, 4 * n, defect)
        for n in ((4,) if args.quick else (4, 6, 8))
        for defect in (False, True)
    ]
    require(
        all(
            rank == (r['n'] if r['defect'] else d)
            for r in ranks
            for d, rank in r['ranks'].items()
        ),
        'exact cyclotomic-field rank grid',
    )
    operator_rows = [
        operators(J, K, noisy)
        for J in ((1, 2) if args.quick else (1, 2, 3, 4, 6, 8))
        for K in (1, 2)
        for noisy in (False, True)
    ]
    require(
        all(
            r['rank'] == (r['columns'] if r['noisy'] else r['J'] + r['K'] + 1)
            for r in operator_rows
        ),
        'exact modular operator ranks',
    )
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'finite_failures.json').write_text(
        json.dumps(
            dict(
                common=common_rows,
                baselines=baselines,
                component=component,
                free=free,
                weighted=weighted,
                digital=digital,
                branches=branches,
                cyclotomic=ranks,
                operators=operator_rows,
            ),
            indent=2,
        )
        + '\n'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
