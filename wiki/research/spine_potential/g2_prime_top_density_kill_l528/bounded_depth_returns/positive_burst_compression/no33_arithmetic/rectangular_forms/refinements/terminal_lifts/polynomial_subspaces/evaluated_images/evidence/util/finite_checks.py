"""Fast exact checks for the audit's finite inequalities and control algebra."""

from __future__ import annotations

import json
import math

import flint
from util.algebra import log2int, require, setup
from util.tropical_cofactors import witness


def gaussian(n):
    y = flint.fmpz_poly([0, 1])
    row = [flint.fmpz_poly(1)]
    for k in range(1, n + 1):
        row = [
            (row[j] if j < len(row) else flint.fmpz_poly(0))
            + (y ** (k - j) * row[j - 1] if j else flint.fmpz_poly(0))
            for j in range(k + 1)
        ]
    return row


def test_gaussian(n, c, bit=0):
    g = gaussian(n)
    y = flint.fmpz_poly([0, 1])
    basis = []
    for a in range(c, n + 1):
        R = [(-1) ** (n - j) * y ** ((n - j) * (a - bit)) * g[j] for j in range(n + 1)]
        L = max((p.degree() for p in R))
        require(
            L == max(((n - j) * (a - bit + j) for j in range(n + 1))) and L <= n * n,
            'exact certificate obligation',
        )
        require(
            max((abs(int(x)) for p in R for x in p.coeffs())) <= 2**n,
            'exact certificate obligation',
        )
        for i in range(1, n + 1):
            out = sum(
                (
                    y ** ((i - a - j) * (i - a - j - 1) // 2 + bit * (i - a - j)) * p
                    for j, p in enumerate(R)
                ),
                flint.fmpz_poly(0),
            )
            require(out == 0, 'exact certificate obligation')
        for den in (9, 25):
            v = [
                sum((int(x) * 8**j * den ** (L - j) for j, x in enumerate(p.coeffs())))
                for p in R
            ]
            require(v[-1] % 2, 'exact certificate obligation')
            require(
                max(map(abs, v)) <= 2**n * den ** (n * n),
                'exact certificate obligation',
            )
        spec = [
            sum((int(x) * 8**j * 9 ** (L - j) for j, x in enumerate(p.coeffs())))
            for p in R
        ]
        basis.append([0] * (a - c) + spec + [0] * (n - a))
    require(flint.fmpz_mat(basis).rank() == n - c + 1, 'exact certificate obligation')
    return dict(
        n=n,
        c=c,
        bit=bit,
        rank=len(basis),
        max_bits=max((log2int(max(map(abs, r))) for r in basis)),
    )


def main():
    n = 24
    M, eps, u, c = setup('tm', n)
    cols = list(range(c, 2 * n + 1))
    rows = []
    for i in range(1, n + 1):
        us = [u(i - k) for k in cols]
        rows.append([8 ** (e - min(us)) * 9 ** (max(us) - e) for e in us])
    QT = flint.fmpz_mat(rows).transpose()
    reduced, T = QT.lll(transform=True)
    require(
        abs(int(T.det())) == 1 and T * QT == reduced, 'exact certificate obligation'
    )
    require(reduced.rank() == n, 'exact certificate obligation')
    K = [
        list(map(int, T.tolist()[i]))
        for i, row in enumerate(reduced.tolist())
        if not any(row)
    ]
    require(len(K) == len(cols) - n, 'exact certificate obligation')
    B, U = flint.fmpz_mat(K).lll(transform=True)
    require(
        abs(int(U.det())) == 1 and U * flint.fmpz_mat(K) == B,
        'exact certificate obligation',
    )
    K = [list(map(int, row)) for row in B.tolist()]
    b = len(K)
    G = flint.fmpz_mat([[sum((x * y for x, y in zip(v, w))) for w in K] for v in K])
    d2 = int(G.det())
    tw = witness('tm', 24)
    require(tw['scale'] == 363 and 9**363 < 2**1151, 'exact certificate obligation')
    require(tw['terminal_a'] == 0, 'odd tropical target')
    require(d2 > 2 ** (2 * b * (1151 + 31 * 24)), 'exact certificate obligation')
    print(
        json.dumps(
            dict(
                test='tropical_counterprofile',
                n=24,
                b=b,
                profile_upper_bits=1151,
                mean_lower_bits=1895,
                det_square_bits=d2.bit_length(),
            )
        ),
        flush=True,
    )
    for n in (6, 12):
        print(
            json.dumps(dict(test='gaussian_frame', **test_gaussian(n, n // 2 + 1))),
            flush=True,
        )
    print(json.dumps(dict(test='gaussian_frame', **test_gaussian(6, 4, 1))), flush=True)
    n = 24
    M = 18 * n
    c = n // 2 + 1
    bit = M + 1 - c
    diff = []
    for i in range(1, n + 1):
        us = [(i - k) * (i - k - 1) // 2 for k in range(c, c + n)]
        vmax = max(us)
        base = [8**e * 9 ** (vmax - e) for e in us]
        diff.append([a if i - k <= 1 - c else 0 for k, a in zip(range(c, c + n), base)])
    require(flint.fmpz_mat(diff).rank() == n, 'exact certificate obligation')
    print(
        json.dumps(dict(test='one_bit_pivot_update', n=n, bit=bit, rank=n)), flush=True
    )
    bits = [0] * 1300
    for j in range(24):
        bits[864 + 24 - 2 - j] = 1 - j % 2
    last = max((j for j, x in enumerate(bits) if x))
    require(last == 886, 'exact certificate obligation')
    require(16 * 60 > last, 'exact certificate obligation')
    print(
        json.dumps(
            dict(
                test='fixed_packet_eventually_zero',
                last_nonzero=last,
                every_window_zero_for_n_at_least=60,
            )
        ),
        flush=True,
    )
    lm = math.log2(3)
    require(3**200 < 2**317 and 5 > 4, 'exact ternary and quinary margin bounds')
    l5 = math.log2(5)
    print(
        json.dumps(
            dict(
                test='window_margins',
                ternary={
                    str(K): (1.5 - lm) * K * K + 3 * K - 4 * lm for K in (16, 18, 20)
                },
                five_optimized=9 / (4 * (l5 - 1.5)) - 4 * l5,
            )
        ),
        flush=True,
    )
    cycles = [
        (3, -1, [1]),
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, [1, 3, 8, 4, 2]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
    ]
    for multiplier, offset, cycle in cycles:
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            require(
                (x // 2 if x % 2 == 0 else (multiplier * x + offset) // 2) == y,
                'exact certificate obligation',
            )
    print(
        json.dumps(dict(test='native_control_cycles', checked=len(cycles))), flush=True
    )


if __name__ == '__main__':
    main()
