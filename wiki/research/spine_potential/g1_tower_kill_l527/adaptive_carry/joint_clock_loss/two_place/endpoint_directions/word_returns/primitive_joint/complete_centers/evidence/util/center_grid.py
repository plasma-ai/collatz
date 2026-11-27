"""Exact joint-center divisor grid and canonical convergent coverage.

Finite controls only. All arithmetic decisions are rational/integer.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
import math
import sys
from common import records, hist, v, lg, out
from common import require
from paths import OUT, WORD_ASSET
HERE = OUT
ASSET = WORD_ASSET

def height(q):
    return max(abs(q.numerator), q.denominator)

def convergents(n, d):
    p0, p1, q0, q1 = (0, 1, 1, 0)
    while d:
        a, n, d = (n // d, d, n % d)
        p0, p1 = (p1, a * p1 + p0)
        q0, q1 = (q1, a * q1 + q0)
        yield (p1, q1)

def grid(M, m, r, b, q0):
    """Parametrize every pair on the positive primitive ray b/r."""
    require(math.gcd(r, b) == 1 and min(r, b) > 0 and (M + q0 > 0), 'math.gcd(r, b) == 1 and min(r, b) > 0 and (M + q0 > 0)')
    qj = F(b, r) * (M + q0) - m
    p, q = (q0.numerator, q0.denominator)
    d = math.gcd(q, b)
    e = math.gcd(r, p + M * q)
    f, c, t, k = (r // e, b // d, q // d, (p + M * q) // e)
    require(min(c, d, e, f, t, k) >= 1, 'min(c, d, e, f, t, k) >= 1')
    require(math.gcd(e, t) == math.gcd(c, t) == 1, 'math.gcd(e, t) == math.gcd(c, t) == 1')
    require(math.gcd(k, f * d * t) == 1, 'math.gcd(k, f * d * t) == 1')
    require(q0 == F(e * k - M * d * t, d * t), 'q0 == F(e * k - M * d * t, d * t)')
    require(qj == F(c * k - m * f * t, f * t), 'qj == F(c * k - m * f * t, f * t)')
    require(q0.denominator == d * t and qj.denominator == f * t, 'q0.denominator == d * t and qj.denominator == f * t')
    L = math.lcm(q0.denominator, qj.denominator)
    require(L == f * d * t, 'L == f * d * t')
    require(L * (M + q0) == r * k and L * (m + qj) == b * k, 'L * (M + q0) == r * k and L * (m + qj) == b * k')
    H0, Hj = (height(q0), height(qj))
    require(H0 == max(abs(e * k - M * d * t), d * t), 'H0 == max(abs(e * k - M * d * t), d * t)')
    require(Hj == max(abs(c * k - m * f * t), f * t), 'Hj == max(abs(c * k - m * f * t), f * t)')
    alpha = M + q0
    penalty = F(M + 1) * max(F(1), abs(q0)) * max(F(1), abs(qj)) / alpha
    require(penalty >= 1, 'penalty >= 1')
    require((M + 1) * H0 * Hj == r * k * t * penalty, '(M + 1) * H0 * Hj == r * k * t * penalty')
    require((m + 1) * H0 * Hj >= b * k * t, '(m + 1) * H0 * Hj >= b * k * t')
    return dict(q0=str(q0), qj=str(qj), d=d, e=e, f=f, c=c, t=t, k=k, H0=H0, Hj=Hj, penalty=str(penalty))

def canonical(M, m, N, S, q0, qj):
    """Check full gcd and the necessary cover when W < 2**(N-1)."""
    if M + q0 <= 0 or m + qj <= 0:
        return None
    ratio = (m + qj) / (M + q0)
    b0, r0 = (ratio.numerator, ratio.denominator)
    L = math.lcm(q0.denominator, qj.denominator)
    A, V = (int(L * (M + q0)), int(L * (m + qj)))
    G = math.gcd(A, V)
    require(A == r0 * G and V == b0 * G, 'A == r0 * G and V == b0 * G')
    u = grid(M, m, r0, b0, q0)
    require(u['k'] == G, "u['k'] == G")
    raw = (V << N) - 3 ** S * A
    if raw == 0:
        return dict(zero=True)
    g = math.gcd(3 ** S * A, V << N)
    Q = raw // g
    W = (M + 1) * height(q0) * height(qj) * out(Q)
    s, z = (v(r0, 2), v(b0, 3))
    cheap = 2 * W < 1 << N
    saturated = z >= S
    if cheap:
        require(s < N, 's < N')
    if saturated:
        require((m + 1) * W >= (M + 1) * 3 ** S, '(m + 1) * W >= (M + 1) * 3 ** S')
    if cheap and (not saturated):
        r, b = (r0 >> s, b0 // 3 ** z)
        require(math.gcd((1 << s) * r, 3 ** z * b) == 1, 'math.gcd((1 << s) * r, 3 ** z * b) == 1')
        require(Q == (b << N - s) - 3 ** (S - z) * r, 'Q == (b << N - s) - 3 ** (S - z) * r')
        require(2 * r * abs(Q) < 1 << N - s, '2 * r * abs(Q) < 1 << N - s')
        cs = list(convergents(3 ** (S - z), 1 << N - s))
        require((b, r) in cs[:-1], '(b, r) in cs[:-1]')
        lam = F(1 << N - s, r * abs(Q))
        require(F(W, 1 << N) == F(u['k'] * u['t'], 1) * F(u['penalty']) / lam, "F(W, 1 << N) == F(u['k'] * u['t'], 1) * F(u['penalty']) / lam")
        require(2 * u['k'] * u['t'] < lam, "2 * u['k'] * u['t'] < lam")
    return dict(zero=False, cheap=cheap, saturated=saturated, W=W, Q=Q, r0=r0, b0=b0, s=s, z=z, **u)

def divisors(n):
    a = []
    for d in range(1, math.isqrt(n) + 1):
        if n % d == 0:
            a.append(d)
            if d * d != n:
                a.append(n // d)
    return sorted(a)

def extra_denominator_control():
    M, m, r, b = (1, 19, 3, 37)
    q0 = F(1, 2)
    u = grid(M, m, r, b, q0)
    require(u['qj'] == '-1/2' and u['t'] == 2 and (u['k'] == 1), "u['qj'] == '-1/2' and u['t'] == 2 and (u['k'] == 1)")
    require(u['H0'] * u['Hj'] == 4, "u['H0'] * u['Hj'] == 4")
    rows = []
    for e, d, k in product(divisors(r), divisors(b), range(1, 12)):
        f, c = (r // e, b // d)
        if math.gcd(k, f * d) != 1:
            continue
        q0 = F(e * k - M * d, d)
        row = grid(M, m, r, b, q0)
        require(row['t'] == 1, "row['t'] == 1")
        rows.append(row)
    best = min(rows, key=lambda z: z['H0'] * z['Hj'])
    require(best['H0'] * best['Hj'] == 17, "best['H0'] * best['Hj'] == 17")
    return dict(M=M, m=m, r=r, b=b, with_extra=u, best_t_one=best, exhaustive_t_one_candidates=len(rows), scope='Arithmetic center control; not asserted to be an actual word.')

def run():
    centers = sorted({F(p, q) for q in range(1, 7) for p in range(-6, 7)})
    results = []
    for name, original, es in records():
        ms, ns, ss = hist(es)
        selected = sorted({1, min(3, len(es)), len(es)})
        checked = zero = cheap = saturated_cheap = 0
        best = None
        for j in selected:
            for q0, qj in product(centers, repeat=2):
                z = canonical(ms[0], ms[j], ns[j], ss[j], q0, qj)
                if z is None:
                    continue
                checked += 1
                if z['zero']:
                    zero += 1
                    continue
                cheap += z['cheap']
                saturated_cheap += z['cheap'] and z['saturated']
                if best is None or F(z['W'], 1 << ns[j]) < F(best['W'], 1 << best['N']):
                    best = dict(j=j, N=ns[j], S=ss[j], **z)
        results.append(dict(name=name, checked=checked, zero=zero, cheap=cheap, saturated_cheap=saturated_cheap, best=best))
        print(name, 'pairs', checked, 'cheap', cheap, 'best N-logW', None if best is None else best['N'] - lg(best['W']), flush=True)
    extra = extra_denominator_control()
    (HERE / 'center_grid.json').write_text(json.dumps(dict(actual=results, extra_denominator=extra), indent=2) + '\n')
    print('extra denominator: product 4 versus global t=1 minimum 17', flush=True)
