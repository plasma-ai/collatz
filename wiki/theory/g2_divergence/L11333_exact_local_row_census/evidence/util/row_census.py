"""Exact continued-fraction census with ordinary-source price certificates."""

from __future__ import annotations

import math
from fractions import Fraction as F


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def v2(z):
    z = abs(z)
    need(z != 0, 'valuation excludes zero')
    return (z & -z).bit_length() - 1


def nonS(z, p):
    z = abs(z)
    need(z != 0, 'non-native core excludes zero')
    z //= 2 ** v2(z)
    while z % p == 0:
        z //= p
    return z


def smooth(limit, p):
    x = 1
    while x <= limit:
        y = x
        while y <= limit:
            yield y
            y *= 2
        x *= p


def convergents(num, den, qmax):
    p0, q0, p1, q1 = 0, 1, 1, 0
    while den:
        c, rem = divmod(num, den)
        p0, p1 = p1, c * p1 + p0
        q0, q1 = q1, c * q1 + q0
        if q1 >= qmax:
            return
        yield p1, q1
        num, den = den, rem


def orbit(n, p, tmax):
    X, s, C = n, 0, 0
    result = [(0, X, s, C)]
    for t in range(1, tmax + 1):
        if X % 2:
            X = (p * X + 1) // 2
            C = p * C + 2 ** (t - 1)
            s += 1
        else:
            X //= 2
        result.append((t, X, s, C))
        if X == 1:
            break
    return result


def census(X, p=3):
    """Exactly all primitive nonconstant rows with 2 P nonS(aX+b)<X."""
    need(X >= 3 and p in (3, 5), 'domain')
    rows = {}
    for S in smooth(X * X, p):
        # Full fraction list also lets us certify the next-quotient statement.
        conv = list(convergents(S, X, X + 1))
        for j, (a, K) in enumerate(conv):
            if a < 1 or K % 2 == 0 or K % p == 0:
                continue
            b = S * K - a * X
            P = max(a, abs(b))
            if 2 * P * K >= X or math.gcd(a, b) != 1:
                continue
            Z = a * X + b
            need(Z > 0 and nonS(Z, p) == K, 'actual smooth part')
            need((a, b) not in rows, 'unique factorization and convergent')
            A_next = None
            if b:
                need(j + 1 < len(conv), 'nonterminal row has successor')
                q_next = conv[j + 1][1]
                q_prev = conv[j - 1][1] if j else 0
                A_next = (q_next - q_prev) // K
                # The next convergent can be the terminal one, giving equality
                # at the upper error bound.
                need(
                    F(X, K + q_next) <= abs(b) <= F(X, q_next),
                    'continued fraction remainder bounds',
                )
                need(P * K * (A_next + 2) >= X, 'large next quotient necessary')
            rows[a, b] = dict(a=a, b=b, P=P, K=K, S=S, m=P * K, next_quotient=A_next)
    return sorted(rows.values(), key=lambda z: (z['m'], z['a'], z['b']))


def original(n, p, t, s, C, row):
    a, b = row['a'], row['b']
    A, B = p**s * a, 2**t * b + C * a
    g = math.gcd(A, B)
    A, B = A // g, B // g
    E = A * n + B
    need(E != 0, 'nonzero original')
    Q = F(2 ** v2(E), A + abs(B))
    N = F(row['P'], 1) / Q
    need(Q * row['K'] <= n, 'ordinary unchanged-source bound')
    return dict(**row, A=A, B=B, E=E, Q=Q, N=N)


def minima(n, p, t, X, s, C):
    rows = census(X, p)
    threshold = F(X, 2)
    ms = [z['m'] for z in rows]
    lower = (ms + [threshold, threshold])[:2]
    src = sorted(
        (original(n, p, t, s, C, z) for z in rows),
        key=lambda z: (z['N'], z['a'], z['b']),
    )
    Nout = F(X, 2 * n)
    ns = sorted([z['N'] for z in src] + [Nout, Nout])[:2]
    return dict(
        n=n,
        p=p,
        t=t,
        X=X,
        rows=len(rows),
        M_lower=lower[0] * lower[1],
        M_exact=len(ms) >= 2,
        M_winners=rows[:2],
        R_lower=ns[0] * ns[1],
        R_exact=len(src) >= 2 and src[1]['N'] < Nout,
        R_winners=src[:2],
        outside_N=Nout,
    )


def brute(X, p):
    want = set()
    for a in range(1, (X - 1) // 2 + 1):
        for b in range(-(X - 1) // 2, (X - 1) // 2 + 1):
            if math.gcd(a, b) != 1:
                continue
            Z = a * X + b
            if Z and 2 * max(a, abs(b)) * nonS(Z, p) < X:
                want.add((a, b))
    return want


def selftest():
    discrepancies = []
    for p in (3, 5):
        for X in range(3, 121):
            got = {(z['a'], z['b']) for z in census(X, p)}
            want = brute(X, p)
            need(got == want, (p, X, got - want, want - got))
            old = {(z['a'], z['b']) for z in census(X, p) if z['m'] < X // 2}
            if old != want:
                discrepancies.append(dict(p=p, X=X, missing=sorted(want - old)))
    return dict(
        exhaustive_domains=236,
        integer_half_failure_domains=len(discrepancies),
        first_failures=discrepancies[:8],
    )


def fixtures():
    cases = [
        (4194303, [22, 40, 45, 48]),
        (129999294555010143092735, [77, 78, 81, 83, 96]),
        (59718906902231428199135911, [71, 72, 101, 102]),
        (1980976057694848447, [399]),
        (31, [8, 12]),
        (27, [4, 8, 28]),
    ]
    results = []
    for n, cuts in cases:
        for t, X, s, C in orbit(n, 3, max(cuts)):
            if t not in cuts:
                continue
            z = minima(n, 3, t, X, s, C)
            results.append(z)
    return results
