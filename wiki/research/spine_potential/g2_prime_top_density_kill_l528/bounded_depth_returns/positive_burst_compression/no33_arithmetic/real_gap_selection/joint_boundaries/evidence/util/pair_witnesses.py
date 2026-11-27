"""Exact original pairs for the failed small-slack modular screens."""

from __future__ import annotations

import json
from pathlib import Path

from core import evaluate, require, phi_bits, poly_kernel_ok
from eliminate import eliminate
from flint import ctx, fmpz_mat, fmpz_poly as Poly
from periodic import original_columns


def run():
    ctx.threads = 1
    for n, mask in [(5, 12280), (8, 2097094), (10, 436205699), (3, 168)]:
        bits = [0] * (9 * n + 2)
        bits[6 * n + 1 : 9 * n] = [mask >> i & 1 for i in range(3 * n - 1)]
        E, V, A, B = original_columns(n, 8 * n, 2 * n, bits)
        for t in [0, 1, 2, 3]:
            info, rs = eliminate(n, bits, t)
            vals = [evaluate(R) for R in rs]
            ps = [
                [sum(r[k] * col[k] for k in range(2 * n + 1)) for col in [A, B]]
                for r in vals
            ]
            info.update(
                mask=mask,
                point_rank=fmpz_mat(vals).rank() if vals else 0,
                pair_rank=fmpz_mat(ps).rank() if ps else 0,
            )
            print(json.dumps(info), flush=True)
            if info['pair_rank'] == 2 and t >= 1:
                break


def structured_repairs():
    """Check literal integral witnesses; no saturated basis is needed here."""
    path = (
        Path(__file__).resolve().parent.parent / 'assets/structured_pair_repairs.json'
    )
    data = json.loads(path.read_text())
    require(
        [(r['n'], r['slack']) for r in data] == [(10, 3), (16, 4)],
        'Full repair input grid',
    )
    for record in data:
        n, t = record['n'], record['slack']
        bits = [0] * (9 * n + 2)
        bits[6 * n + 1 : 9 * n] = [0] * (n - 2) + [1] * (2 * n - 1) + [0, 1]
        require(record['prefix'] == bits, 'Complete literal prefix')
        rows = []
        for sparse in record['rows']:
            require(len(sparse) == 2 * n + 1, 'Every original coordinate')
            row = []
            for k, coefficients in enumerate(sparse):
                require(
                    len({e for e, _ in coefficients}) == len(coefficients),
                    'Unique coefficient exponents',
                )
                lo = (4 * n * n - k * k + 3) // 4
                hi = (4 * n * n + 4 * n * k - 3 * k * k) // 4 + t
                require(
                    all(lo <= e <= hi and isinstance(a, int) for e, a in coefficients),
                    'Exact integral coefficient window',
                )
                p = Poly([])
                for e, a in coefficients:
                    p[e] = a
                row.append(p)
            require(
                poly_kernel_ok(n, phi_bits(n, bits), row),
                'Every original coefficient equation',
            )
            rows.append(row)
        require(len(rows) == 2, 'Two integral witnesses')
        _, _, a, b = original_columns(n, 8 * n, 2 * n, bits)
        pairs = [
            [sum(rv[k] * col[k] for k in range(2 * n + 1)) for col in (a, b)]
            for rv in map(evaluate, rows)
        ]
        require(fmpz_mat(pairs).rank() == 2, 'Exact full original-pair determinant')
