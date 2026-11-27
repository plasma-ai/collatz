"""Certified near-height matched junctions with fixed congruences and a mismatch."""

from fractions import Fraction as F
from math import isqrt, lcm
from pathlib import Path
import json

OUT = Path(__file__).resolve().parent.parent / 'output'


def check(c, msg):
    if not c:
        raise ArithmeticError(msg)


def mm(a, b, m):
    return tuple(
        sum(a[2 * i + k] * b[2 * k + j] for k in range(2)) % m
        for i in range(2)
        for j in range(2)
    )


def pw(a, n, m):
    r = (1, 0, 0, 1)
    while n:
        if n & 1:
            r = mm(r, a, m)
        a = mm(a, a, m)
        n //= 2
    return r


def wv(x, j, m):
    z = pw((2 * x % m, m - 1, 1, 0), (j - 1) // 2, m)
    return (z[0] + z[2]) % m, (z[0] - z[2]) % m


def ln_scaled(q, terms=70):
    """Exact ln(q) enclosure for 1 <= q <= 2 by atanh expansion."""
    check(1 <= q <= 2, 'log range')
    z = (q - 1) / (q + 1)
    z2 = z * z
    t = z
    s = F(0)
    for k in range(terms):
        s += t / F(2 * k + 1)
        t *= z2
    s *= 2
    tail = 2 * t / ((2 * terms + 1) * (1 - z2))
    return s, s + tail


L2 = ln_scaled(F(2))


def lnq(q):
    k = 0
    while q >= 2:
        q /= 2
        k += 1
    low, high = ln_scaled(q)
    return low + k * L2[0], high + k * L2[1]


def lnunit(x):
    scale = 2**160
    lowroot = isqrt((x * x - 1) * scale * scale)
    qlo = F(x * scale + lowroot, scale)
    qhi = F(x * scale + lowroot + 1, scale)
    return lnq(qlo)[0], lnq(qhi)[1]


def run():
    from sympy import factorint

    congruences = []
    for M in (66, 55440, 1902700800):
        L = lcm(
            6,
            11,
            *(int(p) ** int(e) * (int(p) ** 2 - 1) for p, e in factorint(M).items()),
        )
        j, J = 1 + 4 * L, 1 + 2 * L
        check(wv(67, j, M)[0] == wv(43, J, M)[1] == 1, 'common residues')
        check(
            j > J and j % 6 == J % 6 == 1 and j % 11 == J % 11 == 1,
            'proper index conditions',
        )
        check((j - (-1) ** ((J - 1) // 2) * J) % 22 == 0, 'matched endpoint congruence')
        congruences.append(dict(M=M, L=L, j=j, J=J))
    M, p, step = 66, 13, 1848
    j, J = 59585329, 65519125
    check(
        j == 265 + step * 32243 and J == 133 + step * 35454, 'exact progression inputs'
    )
    check(wv(67, j, M)[0] == wv(43, J, M)[1] == 1, 'matched modulo M')
    check(wv(67, j, p)[0] == 1 and wv(43, J, p)[1] == 4, 'exact mismatch modulo 13')
    check(j % 6 == J % 6 == 1 and j % 11 == J % 11 == 1, 'retained index constraints')
    check((j - (-1) ** ((J - 1) // 2) * J) % 22 == 0, 'endpoint congruence')
    AA, BB, CC = lnunit(67), lnunit(43), lnq(F(3, 2))
    lo = (j * AA[0] - J * BB[1] - CC[1]) / 2 - F(1, 2**99)
    hi = (j * AA[1] - J * BB[0] - CC[0]) / 2
    check(j >= 101 and J >= 101, 'exponential tail domain')
    check(F(19, 10000) < lo < hi < F(1, 500), 'rational log interval certificate')
    result = dict(
        congruences=congruences,
        near=dict(
            j=j,
            J=J,
            M=M,
            p=p,
            outer_log_interval=['19/10000', '1/500'],
            sqrt_scale_bits=160,
            atanh_terms=70,
            exponential_correction_bound='1/2^99',
        ),
    )
    (OUT / 'local.json').write_text(json.dumps(result, indent=2) + '\n')
    return result
