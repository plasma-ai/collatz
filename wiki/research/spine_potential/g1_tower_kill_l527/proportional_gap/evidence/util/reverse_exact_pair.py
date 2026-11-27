"""Exact convex-clock nonvanishing and adjacent Padé output-pair identity."""

from __future__ import annotations

import math

from flint import fmpq, fmpq_poly, fmpz_mat

from util.reverse_pade import run, vp, vpq


def require(condition, message):
    if not condition:
        raise ValueError(message)


def alpha(j):
    return -(-(13 * j * j + 282 * j - 3) // 20)


def delt(j):
    return alpha(j) - alpha(j - 1)


def clock_checks():
    for j in range(-100, 101):
        require(
            delt(j) == j + 10 + -(-3 * (j + 10) // 10),
            'delt(j) == j + 10 + -(-3 * (j + 10) // 10)',
        )
        require(delt(j + 1) - delt(j) in (1, 2), 'delt(j + 1) - delt(j) in (1, 2)')
    for s in range(10):
        sig = (13 * s * s + 282 * s) % 20
        nu = lambda k: -(-(sig + 13 * k * k - (282 + 26 * s) * k - 3) // 20)
        for k in range(-40, 61):
            require(
                nu(k + 1) - 2 * nu(k) + nu(k - 1) in (1, 2),
                'nu(k + 1) - 2 * nu(k) + nu(k - 1) in (1, 2)',
            )


def one(m, p, q, a=3, eta=1, reduce=False):
    old = run(m, q, a, eta, p=p)
    new = run(m, q, a, eta, p=p + 1)
    require(
        not old['used_nullspace'] and (not new['used_nullspace']),
        "not old['used_nullspace'] and (not new['used_nullspace'])",
    )
    A = fmpq_poly([fmpq(v) for v in old['den']])
    B = fmpq_poly([fmpq(v) for v in old['num']])
    AA = fmpq_poly([fmpq(v) for v in new['den']])
    BB = fmpq_poly([fmpq(v) for v in new['num']])
    cross = A * BB - AA * B
    N = p + q + 1
    require(
        cross.degree() == N and all((cross[j] == 0 for j in range(N))) and cross[N],
        'cross.degree() == N and all((cross[j] == 0 for j in range(N))) and cross[N]',
    )
    w = m - p
    V = alpha(w) + q * delt(w)
    VV = alpha(w - 1) + q * delt(w - 1)
    require(
        old['V'] == old['K'] == V and new['V'] == new['K'] == VV,
        "old['V'] == old['K'] == V and new['V'] == new['K'] == VV",
    )
    x, y = map(int, old['primitive'])
    xx, yy = map(int, new['primitive'])
    require(
        all((v % 2 for v in (x, y, xx, yy))), 'all((v % 2 for v in (x, y, xx, yy)))'
    )
    determinant = x * yy - xx * y
    require(
        determinant and vp(determinant, 2) == VV,
        'determinant and vp(determinant, 2) == VV',
    )
    n, s = divmod(m, 10)
    sig = (13 * s * s + 282 * s) % 20
    nu = lambda k: -(-(sig + 13 * k * k - (282 + 26 * s) * k - 3) // 20)
    delta = nu(p + 1) - nu(p)
    require(
        all((vpq(A[j], 2) == j * delta for j in range(q + 1))),
        'all((vpq(A[j], 2) == j * delta for j in range(q + 1)))',
    )
    require(
        all((vpq(B[j], 2) == nu(j) for j in range(p + 1))),
        'all((vpq(B[j], 2) == nu(j) for j in range(p + 1)))',
    )
    require(
        vpq(cross[N], 2) == nu(p) + (q + 1) * delta,
        'vpq(cross[N], 2) == nu(p) + (q + 1) * delta',
    )
    rec = dict(
        m=m,
        p=p,
        q=q,
        a=a,
        eta=eta,
        V=V,
        Kpair=VV,
        determinant_two_order=vp(determinant, 2),
    )
    if reduce:
        modulus = 1 << VV
        residue = yy * pow(xx, -1, modulus) % modulus
        lattice = fmpz_mat([[1, residue], [0, modulus]]).lll()
        pair = [[int(lattice[i, j]) for j in range(2)] for i in range(2)]
        odd = abs(determinant) >> VV
        for r, t in pair:
            u = odd * (r * yy - xx * t)
            v = odd * (x * t - r * y)
            require(
                u % determinant == 0 and v % determinant == 0,
                'u % determinant == 0 and v % determinant == 0',
            )
            u //= determinant
            v //= determinant
            require(
                u * x + v * xx == odd * r and u * y + v * yy == odd * t,
                'u * x + v * xx == odd * r and u * y + v * yy == odd * t',
            )
            require(
                (r * residue - t) % modulus == 0, '(r * residue - t) % modulus == 0'
            )
        require(
            abs(pair[0][0] * pair[1][1] - pair[1][0] * pair[0][1]) == modulus,
            'abs(pair[0][0] * pair[1][1] - pair[1][0] * pair[0][1]) == modulus',
        )
        H = max((sum(map(abs, row)).bit_length() for row in pair))
        contents = [math.gcd(*row) for row in pair]
        require(
            all((c == 2 ** vp(c, 2) for c in contents)),
            'all((c == 2 ** vp(c, 2) for c in contents))',
        )
        primitive = [[v // c for v in row] for c, row in zip(contents, pair)]
        bounds = [VV - vp(c, 2) for c in contents]
        primitive_margin = min(
            (k - sum(map(abs, row)).bit_length() for k, row in zip(bounds, primitive))
        )
        require(primitive_margin == VV - H, 'primitive_margin == VV - H')
        rec.update(
            pair_height=H,
            paid_pair_margin=VV - H,
            contents=contents,
            primitive_value_bounds=bounds,
            pair=[[str(v) for v in row] for row in pair],
            primitive_pair=[[str(v) for v in row] for row in primitive],
        )
    return rec


def replay():
    clock_checks()
    tests = []
    for s in range(10):
        for p, q in [(2, 1), (3, 3), (6, 4), (8, 6)]:
            tests.append(one(30 + s, p, q))
    for a, eta in [(3, -1), (5, 1), (5, -1)]:
        for s in (0, 3, 9):
            tests.append(one(30 + s, 6, 4, a, eta))
    for q in range(1, 9):
        for p in (q, q + 1, q + 3):
            tests.append(one(p + q + 2, p, q))
    outputs = [
        one(m, p, q, a, eta, True)
        for m, p, q, a, eta in [
            (20, 4, 4, 3, 1),
            (40, 8, 8, 3, 1),
            (80, 16, 16, 3, 1),
            (20, 4, 4, 3, -1),
            (20, 4, 4, 5, 1),
        ]
    ]
    return (tests, outputs)
