"""Five-condition descent lattice and exact original-bank output coordinates."""

from __future__ import annotations

import math

from flint import fmpq, fmpz_mat

from .core import vp
from .exact import require
from .field_descent import ONE, ZERO, inv, monomial, mul, power, project

E = [0, 3, 8, 11, 15, 16]
PI = {0: 1, 3: 1, 8: 2, 11: 2, 15: 2, 16: 2}


def field_data(h, ell, m, a, eta):
    r = monomial(26, a)
    c = monomial(295, a**11)
    z = [c, c * fmpq(a, 2)]
    sourceh = fmpq(a, 2) ** 10
    H = [ONE]
    for s in range(2):
        for k in range(m + 1, m + h + 1):
            node = mul(power(r, -k), inv(z[s]))
            nxt = [ZERO] * (len(H) + 1)
            for i, coef in enumerate(H):
                nxt[i] -= mul(node, coef)
                nxt[i + 1] += coef
            H = nxt
    partial = []
    for s in range(2):
        vals = [ZERO]
        for k in range(m + 1):
            vals.append(vals[-1] + mul(power(r, k * (k - 1) // 2), power(z[s], k)))
        partial.append(vals)
    out = []
    for j in range(ell + 1):
        av = [
            mul(coef, power(r, -(i + j) * (i + j + 1) // 2)) for i, coef in enumerate(H)
        ]
        A = sum(av, ZERO)
        Bs = [
            sum(
                (mul(coef, partial[s][m - i - j + 1]) for i, coef in enumerate(av)),
                ZERO,
            )
            for s in range(2)
        ]
        C = (Bs[0] - sourceh * Bs[1] + sourceh * A) * fmpq(eta, a**10)
        out.append((A, C))
    return out


def build(h, m, a=3, eta=1):
    fd = field_data(h, 2, m, a, eta)
    cols = []
    outs = []
    for A, C in fd:
        for e in range(20):
            Ae = mul(monomial(e), A)
            Ce = mul(monomial(e), C)
            cols.append(
                [project(mul(monomial(f), Ae)) - PI[f] * project(Ae) for f in E[1:]]
            )
            outs.append((project(Ae), -project(Ce)))
    eq = []
    for j in range(5):
        row = [col[j] for col in cols]
        den = math.lcm(*(int(v.q) for v in row))
        ir = [int(v * den) for v in row]
        g = math.gcd(*ir)
        eq.append([v // g for v in ir])
    A = fmpz_mat([[eq[j][i] for j in range(5)] for i in range(60)])
    H, T = A.hnf(transform=True)
    require(T * A == H and abs(int(T.det())) == 1, 'saturated descent HNF')
    kernel = fmpz_mat(
        [
            [int(T[i, j]) for j in range(60)]
            for i in range(60)
            if not any(H[i, j] for j in range(5))
        ]
    )
    S, transform = kernel.lll(transform=True)
    require(
        transform * kernel == S and abs(int(transform.det())) == 1, 'descent LLL basis'
    )
    require(
        S.nrows() == 55 and S * A == fmpz_mat(55, 5), 'five independent constraints'
    )
    D = math.lcm(*(int(v.q) for row in outs for v in row))
    Out = fmpz_mat([[int(D * v) for v in row] for row in outs])
    k0 = m + h + 1
    L = 2 * h + 2
    tail20 = 26 * (k0 * (k0 - 1) // 2 - k0 * L) + 275 * (k0 - L) - 200
    K = vp(D, 2) - -(tail20 - 3) // 20
    return (S, Out, D, K)
