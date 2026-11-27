"""Coupled product consumer and transport-invariant tuple: exact author checks.

This does not compute the ineffective constant in Evertse's Corollary 1.
It checks the elementary inequalities feeding it, and explicitly distinguishes
the rational tuple's invariance from the original rows' changing local price.
All obligations remain active under python -O; main.py supplies the driver.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction as F
from math import gcd
from pathlib import Path


def output_path(name):
    target = Path(__file__).resolve().parents[1] / 'output' / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def need(ok, label):
    if not ok:
        raise AssertionError(label)


def v(x, p):
    need(x != 0, 'nonzero valuation')
    x = abs(x)
    ans = 0
    while x % p == 0:
        x //= p
        ans += 1
    return ans


def strip(x, p):
    need(x != 0, 'nonzero core')
    return abs(x) // (2 ** v(x, 2) * p ** v(x, p))


def history(n, length, p=3):
    x, s, C = n, 0, 0
    out = []
    for t in range(length + 1):
        need(p**s * n + C == 2**t * x, 'entire original affine prefix')
        out.append((t, x, s, C))
        if x % 2:
            x = (p * x + 1) // 2
            C = p * C + 2**t
            s += 1
        else:
            x //= 2
    return out


def quality(n, t, X, s, C, a, b, p=3):
    A, B = a * p**s, a * C + b * 2**t
    g = gcd(A, B)
    A //= g
    B //= g
    E = A * n + B
    need(E != 0, 'source-zero row cannot certify a price')
    return F(2 ** v(E, 2), abs(A) + abs(B)), (A, B)


def tuple_exact(X, r, q, p=3):
    a, b = r
    c, e = q
    Z, W = a * X + b, c * X + e
    det = a * e - b * c
    need(
        a > 0 and c > 0 and Z and W and det, 'two nonconstant independent nonzero rows'
    )
    U, V = c * Z, a * W
    g = gcd(U, V)
    x = (U // g, -V // g, (V - U) // g)
    H = max(abs(y) for y in x)
    core = strip(x[0], p) * strip(x[1], p) * strip(x[2], p)
    K1, K2 = strip(Z, p), strip(W, p)
    P1, P2 = max(a, abs(b)), max(c, abs(e))
    B = max(P1, P2)
    M = P1 * P2 * K1 * K2
    beta = (v(Z, 2), v(W, 2))
    alpha = (v(Z, p), v(W, p))
    common_S = 2 ** min(beta) * p ** min(alpha)
    jmax = 2 ** max(beta) * p ** max(alpha)
    need(det % common_S == 0, 'joint smooth common part divides the one determinant')
    need(sum(x) == 0 and all(x), 'nondegenerate three-term sum')
    need(gcd(gcd(x[0], x[1]), x[2]) == 1, 'complete projective content')
    need(
        core * strip(g, p) ** 3 == strip(a * c * det, p) * K1 * K2,
        'exact determinant-sensitive core identity',
    )
    need(core * g <= a * c * K1 * K2 * abs(det), 'the divided determinant pays g')
    if X > B:
        need(H * g >= a * c * (X - B), 'height lower bound')
        need(H <= P1 * P2 * (X + B), 'height upper bound')
        need(core * (X - B) <= 2 * M * H, 'linear coupled core-to-height bound')
        need(X <= B * (1 + 2 * H), 'cheap localization of a fixed tuple')
        need(2 * M * jmax >= a * c * (X - B) ** 2, 'paid joint-window lower bound')
        aligned = (beta[0] >= beta[1] and alpha[0] >= alpha[1]) or (
            beta[1] >= beta[0] and alpha[1] >= alpha[0]
        )
        if aligned:
            need(
                2 * M * (X + B) >= min(a, c) * (X - B) ** 2,
                'aligned valuations already cost a linear product',
            )
    return dict(
        tuple=x,
        H=H,
        core=core,
        g=g,
        determinant=det,
        B=B,
        P1=P1,
        P2=P2,
        K1=K1,
        K2=K2,
        M=M,
        beta=beta,
        alpha=alpha,
    )


def original_pair(n, state, r, q, p=3):
    t, X, s, C = state
    z = tuple_exact(X, r, q, p)
    Q1, ray1 = quality(n, t, X, s, C, *r, p)
    Q2, ray2 = quality(n, t, X, s, C, *q, p)
    R = F(z['P1'] * z['P2'], 1) / (Q1 * Q2)
    A, B = ray1
    D, E = ray2
    u, v = D * (A * n + B), A * (D * n + E)
    g = gcd(u, v)
    source_tuple = (u // g, -v // g, (v - u) // g)
    need(source_tuple == z['tuple'], 'tuple is already fixed at the original source')
    need(z['M'] <= max(abs(n), 1) ** 2 * R, 'actual product pays both cores')
    if n > 0:
        need(Q1 <= n and Q2 <= n, 'positive integer original ceiling')
        need(
            z['core'] * z['g'] <= 2 * n**4 * R**2,
            'quadratic coarse bound also survives',
        )
    return {**z, 'R': R, 'Q': (Q1, Q2), 'rays': (ray1, ray2)}


def move(row, odd, p):
    a, b = row
    u, v = 2 * a, (p if odd else 1) * b - odd * a
    g = gcd(u, v)
    return u // g, v // g


def tests():
    rng = random.Random(11331)
    counts = dict(pairs=0, transport=0, zero_or_dependent=0)
    for n, p in [
        (1, 3),
        (31, 3),
        (27, 3),
        (4194303, 3),
        (129999294555010143092735, 3),
        (1980976057694848447, 3),
        (7, 5),
        (13, 5),
        (-5, 3),
    ]:
        hs = history(n, 160, p)
        for _ in range(250):
            t = rng.randrange(150)
            r = (rng.randrange(1, 25), rng.randrange(-48, 49))
            q = (rng.randrange(1, 25), rng.randrange(-48, 49))
            r = tuple(y // gcd(*r) for y in r)
            q = tuple(y // gcd(*q) for y in q)
            if r == q or r[0] * hs[t][1] + r[1] == 0 or q[0] * hs[t][1] + q[1] == 0:
                counts['zero_or_dependent'] += 1
                continue
            z = original_pair(n, hs[t], r, q, p)
            counts['pairs'] += 1
            for u in range(t, t + 10):
                odd = hs[u][1] % 2
                r, q = move(r, odd, p), move(q, odd, p)
                zz = original_pair(n, hs[u + 1], r, q, p)
                need(
                    zz['tuple'] == z['tuple'] and zz['core'] == z['core'],
                    'exact tuple survives every actual letter',
                )
                need(
                    zz['Q'] == z['Q'] and zz['rays'] == z['rays'],
                    'same original rays and qualities',
                )
                counts['transport'] += 1
    # A counterexample to treating the valuation-window lower bound as sufficient.
    X = 2**40 - 1
    b = (-X) % 3**6
    z = tuple_exact(X, (1, 1), (1, b))
    need(
        (2**40 * 3**6) ** 10 >= (X - z['B']) ** 11,
        'necessary W holds even at the sharper 1.1 log(X-B) level',
    )
    need(
        z['B'] ** 40 * (z['K1'] * z['K2']) ** 10 > (X - z['B']) ** 9,
        'PC sufficient condition with d=.9 fails',
    )
    window_family = []
    for m in [80, 160, 320, 640]:
        XX = 2**m - 1
        k = m // 8
        power = 3**k
        b0 = (-XX) % power
        bb = next(
            b0 + j * power
            for j in range(1, 7)
            if (XX + b0 + j * power) % 2 and ((XX + b0 + j * power) // power) % 3
        )
        zz = tuple_exact(XX, (1, 1), (1, bb))
        need(zz['beta'] == (m, 0) and zz['alpha'] == (0, k), 'exact opposite windows')
        need(bb**4 < XX, 'both local prices are below X^(1/4)')
        need((2**m * 3**k) ** 10 > (XX - bb) ** 11, 'W holds with d=.9')
        need(
            zz['M'] >= XX and bb**4 * zz['K2'] > XX,
            'neither the linear coupled nor old sufficient budget follows from W',
        )
        window_family.append(dict(m=m, k=k, b=bb, M=zz['M'], X=XX))
    # Sharpness of exponent one for a map-free M lower bound: an infinite family
    # with M=nonS(2^m+1) <= X+1 and B=1, not one unchanged source.
    sharp = []
    for m in [8, 16, 32, 64, 128, 256]:
        z2 = tuple_exact(2**m, (1, 0), (1, 1))
        need(z2['M'] <= 2**m + 1 and z2['B'] == 1, 'linear exponent cannot be improved')
        sharp.append(dict(m=m, M=z2['M'], H=z2['H']))
    return dict(
        counts=counts,
        W_counterexample=dict(X=X, rows=[(1, 1), (1, b)], **z),
        W_family=window_family,
        exponent_one_sharpness=sharp,
    )


if __name__ == '__main__':
    out = tests()
    output_path('pc_coupled.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(json.dumps(out, default=str), flush=True)
