"""Literal original-pair and native-five prices for fast exact profile kernels."""

from __future__ import annotations

import json

from core import degree, require, words
from eliminate import eliminate
from flint import ctx, fmpz_mat
from periodic import original_columns, prefix_data
from profile_body import valuation


def run():
    ctx.threads = 1
    for n, name in [(10, 'tm'), (12, 'tm'), (12, 'rand1')]:
        bits = words(n, name, seed=1 if name == 'rand1' else 0)
        c = prefix_data(bits)
        info, rows = eliminate(n, bits, 1)
        H = max(sum(abs(int(a)) for a in p.coeffs()) for R in rows for p in R)
        result = dict(n=n, name=name, delta=1, dim=len(rows), l1=H, prices=[])
        for base in [3, 5]:
            E, V, Ac, Bc = original_columns(n, 8 * n, 2 * n, bits, base=base)
            pairs = []
            s = []
            removed = []
            for R in rows:
                D = degree(R)
                rv = [
                    sum(
                        int(p[j]) * 8**j * base ** (2 * (D - j))
                        for j in range(p.degree() + 1)
                    )
                    for p in R
                ]
                A = sum(rv[k] * Ac[k] for k in range(2 * n + 1))
                B = sum(rv[k] * Bc[k] for k in range(2 * n + 1))
                Er = max(
                    (16 * n + 5) * k
                    + (8 * n - k) * (8 * n - k - 1)
                    + 2 * c[8 * n - k]
                    + 5 * (8 * n - k)
                    - valuation(rv[k], base)
                    for k in range(2 * n + 1)
                    if rv[k]
                )
                drop = E - Er
                require(drop >= 0, 'Exact check: drop >= 0')
                fac = base**drop
                require(A % fac == B % fac == 0, 'Exact check: A % fac == B % fac == 0')
                A //= fac
                B //= fac
                ell = 9 * n + 1
                W = min(
                    valuation(rv[k], 2)
                    + 24 * n * k
                    + 3 * ((ell - k) * (ell - k - 1) // 2 + c[ell - k])
                    + 7 * ell
                    for k in range(2 * n + 1)
                    if rv[k]
                )
                require(
                    V + 3 * n * (n - 1) // 2 <= W,
                    'Exact check: W >= V + 3 * n * (n - 1) // 2',
                )
                if not A and (not B):
                    continue
                pairs.append([A, B])
                s.append(W - max(abs(A), abs(B)).bit_length())
                removed.append(drop)
            require(
                fmpz_mat(pairs).rank() == 2, 'Exact check: fmpz_mat(pairs).rank() == 2'
            )
            result['prices'].append(
                dict(
                    base=base,
                    point_rank=n + 1,
                    pair_rank=2,
                    min_strict_surplus=min(s),
                    max_strict_surplus=max(s),
                    native_removed_range=[min(removed), max(removed)],
                )
            )
            if base == 3:
                require(min(s) > 0, 'Exact check: min(s) > 0')
            else:
                require(max(s) < 0, 'Exact check: max(s) < 0')
        print(json.dumps(result), flush=True)
