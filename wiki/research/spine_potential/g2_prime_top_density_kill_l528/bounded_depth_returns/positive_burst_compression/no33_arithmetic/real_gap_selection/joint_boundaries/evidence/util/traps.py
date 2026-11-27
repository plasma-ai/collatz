"""A whole-body rank-one certificate: explicit shifts meet a modular upper bound."""

from __future__ import annotations

import json
import time

from coefficients import system
from constant_blocks import family
from core import evaluate, full_pair, phi_bits, poly_kernel_ok, require
from flint import ctx, nmod_mat


def rank3(rows):
    piv = {}
    for a in rows:
        b = 0
        while a | b:
            k = (a | b).bit_length() - 1
            if k not in piv:
                piv[k] = (a, b) if a >> k & 1 else (b, a)
                break
            c, d = piv[k]
            if a >> k & 1:
                c, d = (d, c)
            aa = a & ~(c | d) | c & ~(a | b) | b & d
            bb = b & ~(c | d) | d & ~(a | b) | a & c
            a, b = (aa, bb)
    return len(piv)


def run():
    ctx.threads = 1
    for n in [5, 6, 8, 10, 12, 16, 20, 24]:
        start = time.time()
        t = (n + 3) // 4 - 1 if n < 24 else 4
        mu = 6 - 2 * n
        bits = [0] * (9 * n + 2)
        bits[6 * n + 1 : 9 * n] = [0] * (n - 2) + [1] * (2 * n - 1) + [0, 1]
        ph = phi_bits(n, bits)
        R = family(n, 2, 1, count=1)[0]
        require(poly_kernel_ok(n, ph, R), 'Exact check: poly_kernel_ok(n, ph, R)')
        o = [(4 * n * n - k * k + 3) // 4 for k in range(2 * n + 1)]
        s = [(4 * n * n + 4 * n * k - 3 * k * k) // 4 for k in range(2 * n + 1)]
        require(
            all((all((p[e] == 0 for e in range(o[k]))) for k, p in enumerate(R))),
            'Exact check: all((all((p[e] == 0 for e in range(o[k]))) for k, p in enumerate(R)))',
        )
        require(
            max((p.degree() - s[k] for k, p in enumerate(R) if p)) == mu,
            'Exact check: max((p.degree() - s[k] for k, p in enumerate(R) if p)) == mu',
        )
        coords, eq = system(n, ph, t)
        rank = rank3(eq.values())
        upper = len(coords) - rank
        lower = t - mu + 1
        if n <= 8:
            require(
                rank
                == nmod_mat(
                    [
                        [int(row >> j & 1) for j in range(len(coords))]
                        for row in eq.values()
                    ],
                    3,
                ).rank(),
                'Exact check: rank == nmod_mat([[int(row >> j & 1) for j in range(len(coords))] for row in eq.values()], 3).rank()',
            )
        prime = 3
        if upper != lower:
            prime = 65521
            C = nmod_mat(len(eq), len(coords), prime)
            for i, row in enumerate(eq.values()):
                while row:
                    bit = row & -row
                    C[i, bit.bit_length() - 1] = 1
                    row -= bit
            upper = len(coords) - C.rank()
        require(upper == lower, (n, t, upper, lower))
        require(
            full_pair(n, evaluate(R), bits)[1] != 0,
            'The original image line is nonzero',
        )
        print(
            json.dumps(
                dict(
                    n=n,
                    slack=t,
                    mu=mu,
                    dim=lower,
                    point_rank=1,
                    prime=prime,
                    seconds=round(time.time() - start, 2),
                )
            ),
            flush=True,
        )
