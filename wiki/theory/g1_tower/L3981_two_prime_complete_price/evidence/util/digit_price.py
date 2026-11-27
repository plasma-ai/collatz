"""Exact prices for coarse/fine digit pencils at the complete original bank.

One process; all records include full primitive coefficients and two literal
source cutoffs. Negative samples assert no bound on untested operators.
"""

from __future__ import annotations

import math
import sys
import time
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0,
    str(ROOT / 'wiki/theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/util'),
)
import deformation as gd
from flint import fmpq_mat

Q, sh = (gd.Q, gd.sh)
check = gd.check
OUT = Path(__file__).resolve().parent
CACHE = {}


def inverse_series_weight(k, order):
    """Formal inverse of the actual tail, truncated by its two-adic slope.

    The term at ordinary index 2k+j and mode s has formal degree 2j+s.
    It uses the actual TM states at k+floor(j/2). No reciprocal of a
    finite-tail numerator is introduced; denominators use only 2,3,17.
    """
    r, q = (sh.csk.R, sh.csk.q)
    c0, c1 = sh.csk.cs
    z0, z1 = sh.csk.zs
    C = 16 * sh.csk.C7
    lead = -C * r ** (k + gd.eps(k)) * q ** gd.ch2(2 * k) * c0 * z0 ** (2 * k)
    bs = [Q(0)] * (order + 1)
    for j in range(order // 2 + 1):
        ee = (
            j // 2 + gd.eps(k + j // 2) - gd.eps(k)
            if j % 2 == 0
            else j // 2 + 1 - gd.eps(k)
        )
        for s, (cc, zz) in enumerate(zip((c0, c1), (z0, z1))):
            power = 2 * j + s
            if power <= order:
                bs[power] = (
                    r**ee
                    * q ** gd.ch2(j)
                    * zz**j
                    * (cc / c0)
                    * (zz / z0) ** (2 * k)
                    * q ** (2 * k * j)
                )
    check(bs[0] == 1, 'digit_price.py: bs[0] == 1')
    inv = [Q(1)]
    for n in range(1, order + 1):
        inv.append(-sum(bs[j] * inv[n - j] for j in range(1, n + 1)))
    for n in range(1, order + 1):
        check(
            sum(bs[j] * inv[n - j] for j in range(n + 1)) == 0,
            'digit_price.py: sum(bs[j]*inv[n-j] for j in range(n+1)) == 0',
        )
    return sum(inv) / lead


def source(bits):
    if bits not in CACHE:
        CACHE[bits] = sh.source(bits, 'tm')
    return CACHE[bits]


def run(N, b, a, p=-40, ell=32, gamma=0):
    start = time.monotonic()
    idx = [[a + b * i + j for j in range(N)] for i in range(N)]
    last = idx[-1][-1]
    alpha = gd.heads(last + (ell if p == 'reciprocal' else 0))
    if p == 'series':
        scales = {k: inverse_series_weight(k, ell) for row in idx for k in row}
    elif p == 'reciprocal':
        scales = {k: 1 / (alpha[k + ell] - alpha[k]) for row in idx for k in row}
    else:
        lam = Q(2) ** p * Q(3) ** ell
        scales = {
            k: lam ** gd.ch2(k) * sh.csk.R ** (-gamma * gd.eps(k))
            for row in idx
            for k in row
        }

    def det(x):
        return fmpq_mat(
            N, N, [scales[k] * (27 * x + alpha[k]) for row in idx for k in row]
        ).det()

    degree_bound = 1 if (p, ell, gamma) == (0, 0, 0) else N
    poly = sh.interpolate([det(Q(j)) for j in range(degree_bound + 1)])
    check(
        poly(Q(N + 3)) == det(Q(N + 3)), 'digit_price.py: poly(Q(N+3)) == det(Q(N+3))'
    )
    check(poly, 'digit_price.py: poly')
    primitive, den, content = sh.primitive(poly)
    co = [int(x) for x in primitive]
    if co[-1] < 0:
        co = [-x for x in co]
    check(math.gcd(*co) == 1, 'digit_price.py: math.gcd(*co) == 1')
    pp = sh.Poly(co)
    norm = sum(abs(x) for x in co)
    k2 = min(gd.vq(c, 2) for c in poly if c)
    k3 = min(gd.vq(c, 3) for c in poly if c)
    if p in ('reciprocal', 'series'):
        g2 = sh.valuation(int(content), 2)
        g3 = sh.valuation(int(content), 3)
        C6 = int(content) // (2**g2 * 3**g3)
    else:
        C6 = math.gcd(*(int(c * Q(2) ** (-k2) * Q(3) ** (-k3)) for c in poly))
    check(math.gcd(C6, 6) == 1, 'digit_price.py: math.gcd(C6, 6) == 1')
    bits = max(8192, norm.bit_length() + 4096)
    rho = source(bits)
    val = sh.evalmod(pp, rho, 1 << bits)
    while not val:
        check(bits < 1000000, 'finite valuation cutoff exhausted')
        bits *= 2
        rho = source(bits)
        val = sh.evalmod(pp, rho, 1 << bits)
    H = sh.valuation(val, 2)
    rho2 = source(bits + 257)
    check(rho2 % (1 << bits) == rho, 'digit_price.py: rho2 % (1 << bits) == rho')
    check(
        sh.valuation(sh.evalmod(pp, rho2, 1 << bits + 257), 2) == H,
        'digit_price.py: sh.valuation(sh.evalmod(pp, rho2, 1 << (bits+257)), 2) == H',
    )
    guard = all(c >= 0 for c in co) and any(c > 0 for c in co)
    root = None
    if len(co) == 2:
        root = str(-Q(co[0], co[1]))
    digit_rank = fmpq_mat(
        N, N, [sh.csk.R ** gd.eps(k) for row in idx for k in row]
    ).rank()
    result = dict(
        N=N,
        b=b,
        a=a,
        p=p,
        ell=ell,
        gamma=gamma,
        indices=idx,
        degree=int(pp.degree()),
        H=H,
        norm_bits=math.log2(norm),
        gain=H - math.log2(norm),
        positive_gain=norm < 1 << H,
        positive_coefficient_guard=guard,
        affine_root=root,
        digit_rank=digit_rank,
        k2=k2,
        k3=k3,
        C6=str(C6),
        C6bits=math.log2(C6),
        denominator=str(den),
        gcd=str(content),
        coefficients=[str(c) for c in co],
        bits=bits,
        elapsed=time.monotonic() - start,
    )
    return result
