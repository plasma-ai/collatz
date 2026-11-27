"""Complete recurrent source arithmetic and exact rational source pairs."""
from __future__ import annotations

import json
import math
import sys

sys.set_int_max_str_digits(0)
from fractions import Fraction as F
from pathlib import Path

from flint import fmpq_mat

from .checks import require

q = F(1024, 6561)
r = F(2, 3)
z = F(2**38, 3**27)
rho = F(32, 27)
c0 = F(-51, 5)
c1 = F(56, 5) * rho**5
c = F(2**11, 3**7)
C = lambda k: k * (k - 1) // 2
v2 = lambda x: (
    (abs(F(x).numerator) & -abs(F(x).numerator)).bit_length()
    - (F(x).denominator & -F(x).denominator).bit_length()
)


def tape(k, mode):
    return (
        sum((i.bit_count() % 2 for i in range(k + 1)))
        if mode in ('thue', 'actual')
        else (k + 1) // 2
        if mode == 'periodic'
        else 0
    )


def h(k, mode):
    return (
        r ** tape(k, mode)
        * z**k
        * (c0 + (c1 * rho**k if mode in ('double', 'actual') else 0))
    )


def mul(p, factors):
    out = {}
    for (j, e), a in p.items():
        for (jj, ee), b in factors.items():
            out[j + jj, e + ee] = out.get((j + jj, e + ee), 0) + a * b
    return {ij: a for ij, a in out.items() if a}


def poly(n, mode):
    p = {(0, 0): 1}
    for t in range(n):
        if mode == 'periodic':
            p = mul(p, {(2, 0): 3, (0, 2 * t): -2})
        else:
            p = mul(p, {(1, 0): 1, (0, t): -1})
            if mode == 'double':
                p = mul(p, {(1, 0): 27, (0, t): -32})
    return p


def residue(bits, mode):
    mod = 1 << bits
    total = 0
    k = 0
    while 10 * C(k) + 38 * k + tape(k, mode) < bits:
        f = q ** C(k) * h(k, mode)
        require(f.denominator % 2, 'Exact obligation: f.denominator % 2')
        total = (total + f.numerator * pow(f.denominator, -1, mod)) % mod
        k += 1
    return (
        -(35 + c.numerator * pow(c.denominator, -1, mod) * total)
        * pow(27, -1, mod)
        % mod
    )


def run(n, mode):
    J = 7 * n // 4 if mode != 'pure' else 9 * n // 4
    p = poly(n, mode)
    d = max((j for j, e in p))
    D = max((e for j, e in p))
    P = [
        sum((F(a) * q**e for (jj, e), a in p.items() if jj == j)) for j in range(d + 1)
    ]
    lam = [P[j] * z ** (-j) for j in range(d + 1)]
    require(
        all(
            (
                sum((q ** (t * j) * h(J + t + j, mode) * lam[j] for j in range(d + 1)))
                == 0
                for t in range(n)
            )
        ),
        'Exact obligation: all((sum((q ** (t * j) * h(J + t + j, mode) * lam[j] for j in range(d + 1))) == 0 for t in range(n)))',
    )
    extra = (
        10 * C(n) if mode == 'pure' else 20 * C(n) + (5 * n if mode == 'double' else n)
    )
    nu = 10 * C(J + n) + 38 * (J + n) + tape(J + n, mode) + extra
    for t in range(n, n + 5):
        R = sum((q ** (t * j) * h(J + t + j, mode) * lam[j] for j in range(d + 1)))
        require(
            v2(q ** C(J + t) * R)
            == 10 * C(J + t) + 38 * (J + t) + tape(J + t, mode) + extra,
            'Exact obligation: v2(q ** C(J + t) * R) == 10 * C(J + t) + 38 * (J + t) + tape(J + t, mode) + extra',
        )
    heads = [F(0)]
    for k in range(J + d):
        heads.append(heads[-1] + q ** C(k) * h(k, mode))
    mu = [q ** (-C(j) - J * j) * lam[j] for j in range(d + 1)]
    U = sum(mu)
    V = sum((mu[j] * heads[J + j] for j in range(d + 1)))
    raw = [27 * U, 35 * U + c * V]
    den = math.lcm(*(x.denominator for x in raw))
    ints = [int(x * den) for x in raw]
    g = math.gcd(*ints)
    pair = [x // g for x in ints]
    K = v2(den) + 11 + nu - v2(g)
    H = max((abs(x).bit_length() for x in pair))
    val = (pair[0] * residue(K + 3, mode) + pair[1]) % (1 << K + 3)
    require(val and v2(val) == K, 'Exact obligation: val and v2(val) == K')
    keys = {m: v2(P[m]) + tape(J + m, mode) for m in range(n, d + 1) if P[m]}
    minval = min(keys.values())
    arg = [m for m in keys if keys[m] == minval]
    bits = max((abs(a).bit_length() for a in p.values()))
    if mode == 'double':
        require(
            arg == [2 * n - 1, 2 * n] and max((abs(a) for a in p.values())) <= 118**n,
            'Exact obligation: arg == [2 * n - 1, 2 * n] and max((abs(a) for a in p.values())) <= 118 ** n',
        )
    if mode == 'pure':
        require(
            arg == [n] and max((abs(a) for a in p.values())) <= 2**n,
            'Exact obligation: arg == [n] and max((abs(a) for a in p.values())) <= 2 ** n',
        )
    if mode == 'periodic':
        require(
            max((abs(a) for a in p.values())) <= 5**n,
            'Exact obligation: max((abs(a) for a in p.values())) <= 5 ** n',
        )
    return dict(
        mode=mode,
        n=n,
        d=d,
        J=J,
        D=D,
        bits=bits,
        argmin=arg,
        K=K,
        H=H,
        margin=K - H,
        denominator_bits=den.bit_length(),
        content_bits=g.bit_length(),
        pair=list(map(str, pair)),
    )


def replay():
    base = Path(__file__).resolve().parents[1] / 'assets'
    saved = json.loads((base / 'recurrent_product_checks.json').read_text())
    require(len(saved) == 21, 'complete recurrent calibration domain')
    for record in saved:
        require(
            run(record['n'], record['mode']) == record,
            'entire recurrent pair, polynomial and residual price',
        )
    for m in range(60):
        require(
            tape(2 * m, 'actual') == m + m.bit_count() % 2, 'even Thue cumulative count'
        )
        require(tape(2 * m + 1, 'actual') == m + 1, 'odd Thue cumulative count')
        q4 = q**4
        for zi, ci in [(z, c0), (rho * z, c1)]:
            odd = r * q4 ** C(m) * ci * zi * (q**3 * r * zi**2) ** m
            even = (
                q4 ** C(m) * (1 - F(m.bit_count() % 2, 3)) * ci * (q * r * zi**2) ** m
            )
            require(
                odd
                == q ** C(2 * m + 1)
                * r ** tape(2 * m + 1, 'actual')
                * ci
                * zi ** (2 * m + 1),
                'complete odd half term',
            )
            require(
                even == q ** C(2 * m) * r ** tape(2 * m, 'actual') * ci * zi ** (2 * m),
                'complete even half term',
            )
    B = fmpq_mat([[str(r ** tape(t + j, 'thue')) for j in range(3)] for t in range(3)])
    require(
        F(str(B.det())) == -F(16, 729), 'aligned dense-block determinant counterexample'
    )
    for J in range(6):
        for d in range(2, 6):
            lam = [F((-1) ** j * (j + 2), j + 1) for j in range(d + 1)]
            shifted = [F(0)] + [q**j * x for j, x in enumerate(lam)]
            heads = [F(0)]
            for k in range(J + d + 1):
                heads.append(heads[-1] + q ** C(k) * h(k, 'actual'))
            uv = lambda v: (
                sum((q ** (-C(j) - J * j) * x for j, x in enumerate(v))),
                sum((q ** (-C(j) - J * j) * x * heads[J + j] for j, x in enumerate(v))),
            )
            R = lambda v, t: sum(
                (q ** (t * j) * h(J + t + j, 'actual') * x for j, x in enumerate(v))
            )
            U, V = uv(lam)
            US, VS = uv(shifted)
            require(
                US == q ** (-J) * U and VS == q ** (-J) * (V + q ** C(J) * R(lam, 0)),
                'complete shift pair identities',
            )
            require(
                all((R(shifted, t) == q**t * R(lam, t + 1) for t in range(4))),
                'shift row identity with full extra coordinate',
            )
    return {'complete_pairs': 21, 'half_terms': 240, 'shift_vectors': 24}
