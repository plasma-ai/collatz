"""Exact rational audit of the bank normalization and finite shadow bounds."""

from .checks import ck
import json
from fractions import Fraction as F
from .digits import contact_lattice, digit_model

xi = F(2, 3)


def check(D, N, k, bank_odd):
    bank = (1 << k) * bank_odd
    base = 3**k * bank_odd
    stop = N + 140
    coeff = digit_model(stop, base)
    rows = contact_lattice(coeff, D, N)
    phi_low = sum((F(c) * xi**p for p, c in coeff.items()))
    phi_up = phi_low + 3 * xi ** (stop + 1)
    tau = 3 * xi**N
    forced = 0
    roots = 0
    nonzero = 0
    for B in rows:
        L1 = sum((abs(b) for b in B))
        conv = [
            sum((B[i] * coeff.get(n - i, 0) for i in range(D + 1))) for n in range(N)
        ]
        ck(not any(conv[D + 1 : N]), 'not any(conv[D + 1:N])')
        A = conv[: D + 1]
        bv = sum((F(b) * xi**i for i, b in enumerate(B)))
        av = sum((F(a) * xi**i for i, a in enumerate(A)))
        u, v = (3 ** (D + k) * bv, (1 << k) * 3**D * av)
        ck(u.denominator == v.denominator == 1, 'u.denominator == v.denominator == 1')
        J = int(u) * bank + int(v)
        ck(J % (1 << N + k) == 0, 'J % (1 << N + k) == 0')
        price = 3**D * L1 * (3**k * bank + (1 << k) * (phi_up + tau))
        if price < 1 << N + k:
            forced += 1
            ck(J == 0, 'J == 0')
            ck(
                abs(bv) <= (1 << k) * L1 * tau / (3**k * bank),
                'abs(bv) <= (1 << k) * L1 * tau / (3 ** k * bank)',
            )
        roots += J == 0
        nonzero += J != 0
    print(
        json.dumps(
            dict(
                D=D,
                N=N,
                k=k,
                Y=bank,
                rank=len(rows),
                forced=forced,
                roots=roots,
                nonzero=nonzero,
            )
        ),
        flush=True,
    )


def replay():
    for case in ((24, 44, 0, 5), (40, 74, 0, 5), (40, 74, 2, 5), (48, 88, 3, 7)):
        check(*case)
    ck(2 * xi * xi < 1, '2 * xi * xi < 1')
    phi = 1 / (1 - 2 * xi * xi)
    ck(phi == 9, 'phi == 9')
    ck(xi * xi * phi == 4, 'xi * xi * phi == 4')
    ck(3**2 * 4 - 2**2 * phi == 0, '3 ** 2 * 4 - 2 ** 2 * phi == 0')
    phi7 = 1 + 6 * xi + 56 * xi**2 + 64 * xi**3 / (1 - 2 * xi)
    ck(xi**3 * phi7 == -8, 'xi ** 3 * phi7 == -8')
    x5 = F(2, 5)
    ck(
        4 * (1 - 8 * x5 * x5) + 7 * x5 * x5 == 0,
        '4 * (1 - 8 * x5 * x5) + 7 * x5 * x5 == 0',
    )
    ck(3**89 < 2**144 < 5**89, '3 ** 89 < 2 ** 144 < 5 ** 89')
    print(
        json.dumps(
            dict(controls='minus cycle, plus seed seven, multiplier five passed')
        )
    )
