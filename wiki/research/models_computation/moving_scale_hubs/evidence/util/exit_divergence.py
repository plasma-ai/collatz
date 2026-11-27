"""Solver-free replay of the exact continuous-height obstructions."""

from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from .exit_partitions import exits, require


def verify(record):
    L, M, c = record['bins'], record['mod'], record['c']
    cols = defaultdict(F)
    rhs = F(0)
    total = F(0)
    classifications = {}

    def interpolate(n, A):
        j, k = divmod(L * n, A)
        return {(n % M, j): F(A - k, A), (n % M, j + 1): F(k, A)}

    for row in record['dual_rows']:
        A, n, w = row['A'], row['n'], F(row['weight'])
        require(
            A in [256, 512, 1024, 2048, 4096] and 1 <= n < A and w > 0,
            'actual positive input row',
        )
        if record.get('escaping_only'):
            if A not in classifications:
                classifications[A] = exits(3, c, A)[0]
            require(bool(classifications[A][n]), 'every selected node really escapes')
        total += w
        for cell, v in interpolate(n, A).items():
            cols[cell] -= w * v
        children = []
        if 2 * n < A:
            children.append(2 * n)
        if (2 * n - c) % 3 == 0:
            u = (2 * n - c) // 3
            if 0 < u < A:
                require(u % 2 == 1 and (3 * u + c) // 2 == n, 'actual odd predecessor')
                children.append(u)
        for u in children:
            for cell, v in interpolate(u, A).items():
                cols[cell] += w * v
        charge = 2 * (int(2 * n >= A) + int(4 * n >= 3 * A + c and n % 3 == c % 3)) - 1
        rhs -= w * charge
    require(
        total == 1 and all(v >= 0 for v in cols.values()) and rhs < 0,
        'rational Farkas contradiction',
    )
    require(rhs == F(record['dual_value']), 'recorded exact charge')
    require(
        all(v == 0 for v in cols.values()), 'this obstruction allows either sign of H'
    )
    return dict(
        c=c,
        bins=L,
        mod=M,
        escaping_only=bool(record.get('escaping_only')),
        rows=len(record['dual_rows']),
        value=str(rhs),
    )


def check(checker):
    path = Path(__file__).parents[1] / 'assets/exit_divergence_certificates.json'
    data = json.loads(path.read_text())
    require(len(data) == 6, 'six retained exact certificates')
    expected = {
        (c, L, escaped)
        for c, L in [(1, 16), (1, 32), (-1, 16)]
        for escaped in [False, True]
    }
    require(
        {(r['c'], r['bins'], r['escaping_only']) for r in data} == expected,
        'exact certificate domains',
    )
    for record in data:
        r = verify(record)
        checker.check(
            f'exact divergence obstruction c={r["c"]} bins={r["bins"]} escaping={r["escaping_only"]}',
            True,
        )
    # A separate four-row contradiction uses actual integer child cells.
    columns = defaultdict(F)
    charge = 0
    labels = exits(3, 1, 4096)[0]
    for n in [4090, 1399, 2798, 2045]:
        require(bool(labels[n]), 'constant-cell witness also really escapes')
        columns[(n % 9, 16 * n // 4096)] -= 1
        kids = [2 * n] if 2 * n < 4096 else []
        if (2 * n - 1) % 3 == 0:
            kids.append((2 * n - 1) // 3)
        for u in kids:
            columns[(u % 9, 16 * u // 4096)] += 1
        charge += (
            2 * (int(2 * n >= 4096) + int(4 * n >= 3 * 4096 + 1 and n % 3 == 1)) - 1
        )
    require(
        not any(columns.values()) and charge == 2,
        'actual four-row constant-cell contradiction',
    )
    checker.check('actual constant-cell contradiction at A=4096', True)
    path = Path(__file__).parents[1] / 'assets/exit_cell_duals.json'
    data = json.loads(path.read_text())
    require(
        {(r['c'], r['bins'], r['mod']) for r in data}
        == {(1, 32, 9), (1, 64, 9), (1, 64, 27)},
        'compatible-lift domains',
    )
    for record in data:
        c, L, M = record['c'], record['bins'], record['mod']
        allowed = set()
        for r, j in product(range(3 * M), range(L)):
            even = (
                [((2 * r) % M, h) for h in [2 * j, 2 * j + 1]] if j < L // 2 else [None]
            )
            odd = (
                [
                    (((2 * r - c) // 3) % M, h)
                    for h in range(2 * j // 3, (2 * j + 1) // 3 + 1)
                ]
                if r % 3 == (2 * c) % 3
                else [None]
            )
            q = -1 if j < L // 2 else (3 if j >= 3 * L // 4 and r % 3 == c % 3 else 1)
            for e, o in product(even, odd):
                allowed.add(((r % M, j), tuple(x for x in [e, o] if x is not None), q))
        columns = defaultdict(F)
        total = F(0)
        value = F(0)
        for row in record['dual_rows']:
            cell = tuple(row['cell'])
            kids = tuple(tuple(x) for x in row['kids'])
            q = row['charge']
            require(
                (cell, kids, q) in allowed,
                'row belongs to declared compatible-lift system',
            )
            w = F(row['weight'])
            require(w > 0, 'positive exact cell dual weight')
            total += w
            value -= w * q
            columns[cell] -= w
            for child in kids:
                columns[child] += w
        require(
            total == 1 and min(columns.values()) >= 0 and value < 0,
            'compatible-lift Farkas contradiction',
        )
        require(
            not any(columns.values()),
            'compatible-lift contradiction also allows signed cell values',
        )
        require(
            value == F(record['dual_value']), 'exact compatible-lift negative charge'
        )
        checker.check(f'compatible-lift cell obstruction bins={L} mod={M}', True)
