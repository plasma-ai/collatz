"""Native counterprofile even with all real and p-adic row consequences.

The real vector is r/2^S. At 2 and 3 keep r itself. This is deliberately
NOT one global integer vector; each coordinate still satisfies the proposed
real-size >= 2-part*3-part inequality. It locates the missing gluing input.
"""

from __future__ import annotations

import json
import math
import sys

import flint
from util.algebra import log2int, require, setup, vp


def run(name, n):
    M, eps, u, c = setup(name, n)
    cols = list(range(c, c + n + 1))
    rows = []
    for i in range(1, n + 1):
        us = [u(i - k) for k in cols]
        rows.append([8 ** (a - min(us)) * 9 ** (max(us) - a) for a in us])
    red, T = flint.fmpz_mat(rows).transpose().lll(transform=True)
    require(
        abs(int(T.det())) == 1 and T * flint.fmpz_mat(rows).transpose() == red,
        'exact unimodular specialization kernel',
    )
    require(red.rank() == n, 'full rational row rank')
    K = [
        list(map(int, T.tolist()[i]))
        for i, row in enumerate(red.tolist())
        if not any(row)
    ]
    require(len(K) == 1, 'exact certificate obligation')
    r = K[0]
    require(
        all((sum((a * x for a, x in zip(row, r))) == 0 for row in rows)),
        'exact certificate obligation',
    )
    require(math.gcd(*r) == 1 and r[-1] % 2, 'exact certificate obligation')
    active = [j for j, a in enumerate(r) if a]
    a = [vp(r[j], 2) for j in active]
    b = [vp(r[j], 3) for j in active]
    core = [abs(r[j]) // (2**aa * 3**bb) for j, aa, bb in zip(active, a, b)]
    S = min((x.bit_length() - 1 for x in core))
    if n == 24:
        require(
            S == 7224 and max(map(abs, r)) < 2 ** (S + 1150),
            'stated local counterprofile',
        )
    if n == 36:
        require(
            max(map(abs, r)) > 9 ** (n * n + 1) * 2 ** (16 * n * n),
            'finite narrow-anchor failure',
        )
    require(
        all((abs(r[j]) >= 2 ** (S + aa) * 3**bb for j, aa, bb in zip(active, a, b))),
        'exact certificate obligation',
    )
    height = log2int(max(map(abs, r))) - S
    print(
        json.dumps(
            dict(
                word=name,
                n=n,
                c=c,
                primitive_height_bits=log2int(max(map(abs, r))),
                independent_real_rescale_bits=S,
                local_height_bits=height,
                local_height_over_n2=height / n**2,
                a=a,
                b=b,
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    for n in map(int, sys.argv[2].split(',')):
        run(sys.argv[1], n)
