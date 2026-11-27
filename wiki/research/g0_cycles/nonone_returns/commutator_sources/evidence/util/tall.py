"""Primitive, arbitrarily tall rational paired sources with seeded M>5.

The proof is retained with L8651; this replays complete exact finite examples.
Alpha and beta have identical counts, each has four isolated one-runs.
The common tail uses only labels 0 and 2 in a balanced order.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from .arithmetic import rho, word, need

HERE = Path(__file__).resolve().parents[1] / 'output'
ALPHA = '00020020110102102'
BETA = '21220200100110000'


def period(w):
    fail = [0] * len(w)
    for i in range(1, len(w)):
        j = fail[i - 1]
        while j and w[j] != w[i]:
            j = fail[j - 1]
        if w[j] == w[i]:
            j += 1
        fail[i] = j
    p = len(w) - fail[-1]
    return p if len(w) % p == 0 else len(w)


def balanced_tail(p, r):
    n = p + r
    labels = [0 if ((j + 1) * p) // n > (j * p) // n else 2 for j in range(n)]
    need(labels.count(0) == p and labels.count(2) == r, 'balanced counts')
    # For every block prefix, 4/9 <= mu_prefix <= 17/16. No floating point.
    a = k = 0
    for s in labels:
        k += s + 2
        a += s + 4
        need(
            9 * (1 << a) >= 4 * 3**k and 16 * (1 << a) <= 17 * 3**k,
            'bounded partial multipliers',
        )
    return labels


def constants():
    alpha = word(map(int, ALPHA))
    beta = word(map(int, BETA))
    need(
        (len(alpha), sum(alpha)) == (46, 80) == (len(beta), sum(beta)),
        'fixed paired half-prefix counts',
    )
    x, y = alpha[:-2], beta[:-2]
    d = 0
    for j, (e, b) in enumerate(zip(x, y)):
        d += e - b
        need(d > 0 if j + 1 < len(x) else d == 0, 'strict full positive excursion')
    G = rho(x) - rho(y)
    u, v = 1 << sum(x), 3 ** len(x)
    samples = []
    for mu in (F(1), F(17, 16)):
        L0 = F(G) / (F(16, 9) * u * mu + v)
        seed = F(3**5 * L0 - (rho(x[:5]) - rho(y[:5])), 1 << sum(y[:5]))
        N = F(G - v * L0, u)
        M = (4 * N - 1) / 3
        need(
            F(626, 243) < L0 < F(2390, 729) and F(14, 5) < L0 < F(16, 5),
            'strict seed interval and noninteger balanced gap',
        )
        need(1 < seed < F(7, 3) and 5 < M < 7, 'seed and final threshold')
        samples.append(dict(mu=str(mu), L0=str(L0), seed=str(seed), M=str(M)))
    slope = F(3**46, 1 << 80)
    partials = [F(1)]
    for w in (alpha, beta):
        z = F(1)
        for e in w:
            z *= F(3, 1 << e)
            partials.append(z)
    c0, C0 = min(partials), max(partials)
    m0 = min(
        c0,
        slope * F(9, 17),
        F(16, 17) * slope * c0,
        F(16, 17) * slope * slope * F(9, 17),
    )
    M0 = max(C0, slope * F(81, 16), slope * C0, slope * slope * F(81, 16), F(1))
    lambda_min = F(16, 17) ** 2 * slope * slope
    c = m0 * lambda_min / (4 * M0)
    need(c > 0 and slope < 1, 'uniform positive height constant')
    return alpha, beta, samples, c


def examine(p, r, alpha, beta, c):
    labels = (
        list(map(int, ALPHA))
        + balanced_tail(p, r)
        + list(map(int, BETA))
        + balanced_tail(p, r)
    )
    w = word(labels)
    K, A = len(w), sum(w)
    need(sum(labels) % 6 == 0 and K % 2 == A % 2 == 0, 'seven residual and even counts')
    need(labels.count(1) == 8 and period(w) == K, 'complete primitive exponent word')
    k = K // 2
    D = (1 << A) - 3**K
    need(D > 0, 'positive full conductor')
    z = z0 = rho(w)
    smallest = z0
    selected = {}
    for j, e in enumerate(w):
        if j < 45 or k <= j < k + 45:
            selected[j] = z
        t = 3 * z + D
        need(t % (1 << e) == 0 and (t >> e) % 2 == 1, 'every native source division')
        z = t >> e
        smallest = min(smallest, z)
    need(z == z0 and F(smallest, D) >= c * K, 'closure and proved uniform height bound')
    L0 = F(selected[k] - selected[0], D)
    d = 0
    crossing = []
    for j in range(44):
        L = F(selected[k + j] - (1 << d) * selected[j], D)
        dn = d + w[j] - w[k + j]
        Ln = F(selected[k + j + 1] - (1 << dn) * selected[j + 1], D)
        if L > 0 > Ln:
            crossing.append((j, d, L))
        d = dn
    M = F(2 * selected[43] - selected[k + 43], D)
    need(
        crossing == [(5, 3, crossing[0][2])] and crossing[0][2] > 1,
        'actual guarded crossing at row five',
    )
    need(
        5 < M < 7 and F(14, 5) < L0 < F(16, 5) and L0.denominator > 1,
        'large final M; explicitly nonordinary balanced gap',
    )
    den = D // gcd(D, z0)
    return dict(
        p=p,
        r=r,
        K=K,
        A=A,
        primitive_period=K,
        min_floor=smallest // D,
        min_decimal=float(F(smallest, D)),
        final_M_decimal=float(M),
        seed_decimal=float(crossing[0][2]),
        L0_decimal=float(L0),
        conductor_bits=den.bit_length(),
    )


def main():
    alpha, beta, endpoint_checks, c = constants()
    pairs = json.loads((HERE.parent / 'assets' / 'tall_counts.json').read_text())
    rows = [examine(p, r, alpha, beta, c) for p, r in pairs]
    out = dict(
        alpha_labels=ALPHA,
        beta_labels=BETA,
        mu_interval=['1', '17/16'],
        endpoint_checks=endpoint_checks,
        uniform_min_over_K=str(c),
        rows=rows,
    )
    (HERE / 'tall.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
