"""Weighted integral-kernel repair at the actual original source.

Each column is weighted by its contribution to a literal ordinary triangle
bound. Every reduced vector is checked in the complete coefficient equations.
"""

from __future__ import annotations

import json
from math import gcd

from flint import fmpz_mat

from .checks import require
from .transport import valuation, value
from .width import matrix


def run(anchor, h, r):
    N = h + r
    rows, _, _ = matrix(h, r, 0, 0)
    source = fmpz_mat(rows).transpose()
    hn, trans = source.hnf(transform=True)
    require('weighted: trans * source == hn', trans * source == hn)
    kernel = [
        [int(trans[i, j]) for j in range(2 * N + 2)]
        for i in range(2 * N + 2)
        if not any((hn[i, j] for j in range(2 * h)))
    ]
    require('weighted: len(kernel) == 2 * r + 2', len(kernel) == 2 * r + 2)
    S = T = E = 0
    for j in range(anchor):
        dj = 6 + j + j.bit_count() % 2
        E = 3**dj * E + (1 << T)
        S += dj
        T += 1 + 7 + j + (j + 1).bit_count() % 2
    d = 6 + anchor + anchor.bit_count() % 2
    base = [(1 << d * j) * 3 ** ((d - 1) * (N - j)) for j in range(N + 1)]
    weights = [(3**S + E) * x for x in base] + [(1 << T - d) * x for x in base]
    weighted = fmpz_mat([[c * w for c, w in zip(vec, weights)] for vec in kernel]).lll()
    cap = T + d * (h - 1) + 1024
    modulus = 1 << cap
    src = value('thue', cap + 7)
    require('weighted: (1 - src) % 128 == 0', (1 - src) % 128 == 0)
    rho = (1 - src) // 128 % modulus
    result = []
    for row in range(weighted.nrows()):
        wr = [int(weighted[row, j]) for j in range(2 * N + 2)]
        require(
            'weighted: all((x % w == 0 for x, w in zip(wr, weights)))',
            all((x % w == 0 for x, w in zip(wr, weights))),
        )
        vec = [x // w for x, w in zip(wr, weights)]
        require(
            'weighted: all((sum((x * y for x, y in zip(vec, eq))) == 0 for eq in rows))',
            all((sum((x * y for x, y in zip(vec, eq))) == 0 for eq in rows)),
        )
        ae = sum((vec[j] * base[j] for j in range(N + 1)))
        be = sum((vec[N + 1 + j] * base[j] for j in range(N + 1)))
        u = 3**S * ae
        v = E * ae + (1 << T - d) * be
        content = gcd(u, v)
        if not content:
            continue
        u, v = (u // content, v // content)
        W = valuation((u * rho + v) % modulus)
        require('weighted: W is not None and W < cap', W is not None and W < cap)
        H = (abs(u) + abs(v)).bit_length()
        upper = (sum((abs(x) for x in wr)) + content - 1) // content
        require('weighted: upper >= abs(u) + abs(v)', upper >= abs(u) + abs(v))
        result.append(
            dict(
                W=W,
                H=H,
                margin=W - H,
                positive=u * v > 0,
                triangle_bits=upper.bit_length(),
                triangle_margin=W - upper.bit_length(),
            )
        )
    print(
        json.dumps(dict(anchor=anchor, h=h, r=r, dimension=len(kernel), rows=result)),
        flush=True,
    )
