"""Polynomial operations and coefficient-cleared prefix checks."""

from fractions import Fraction as F
from math import gcd


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def trim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a


def add(a, b, s=1):
    c = list(a) + [0] * max(0, len(b) - len(a))
    for j, x in enumerate(b):
        c[j] += s * x
    return trim(c)


def mul(a, b):
    if not a or not b:
        return []
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


def resultant(A, B):
    # Sylvester resultant in Z of aZ^2+bZ+c and dZ^2+eZ+f.
    c, b, a = A
    f, e, d = B
    af_cd = add(mul(a, f), mul(c, d), -1)
    ae_bd = add(mul(a, e), mul(b, d), -1)
    bf_ce = add(mul(b, f), mul(c, e), -1)
    return add(mul(af_cd, af_cd), mul(ae_bd, bf_ce), -1)


def eval_at(a, x):
    result = F(0)
    for c in reversed(a):
        result = result * x + c
    return result


def check_row(case, row, Y):
    P, Q, N, d = case['P'], case['Q'], case['N'], case['d']
    need(P > Q >= 2 and Q & (Q - 1) == 0 and gcd(P, Q) == 1, 'native parameter domain')
    need(
        isinstance(Y, int) and Y > 0 and 0 <= d < N,
        'positive integer source and degree range',
    )
    R = P - Q
    w = case['word']
    need(len(w) == N, 'whole prefix length')
    state = Y
    for e in w:
        need(e in (0, 1) and (state + e) % Q == 0, 'one original has every prefix')
        state = (P * state + R * e) // Q
    A = row['polynomial_in_XZ']
    need(
        len(A) == 3 and all(len(part) == d + 1 for part in A),
        'quadratic coefficient dimensions',
    )
    need(
        all(isinstance(c, int) for part in A for c in part),
        'integral formal coefficients',
    )
    powers = [
        [1] + [0] * (N - 1),
        w,
        [sum(w[j] * w[i - j] for j in range(i + 1)) for i in range(N)],
    ]
    need(
        all(
            sum(
                c * powers[j][i - l]
                for j, part in enumerate(A)
                for l, c in enumerate(part)
                if l <= i
            )
            == 0
            for i in range(N)
        ),
        'formal prefix comparison',
    )
    U = [sum(c * Q**l * P ** (d - l) for l, c in enumerate(part)) for part in A]
    cs = [R ** (2 - j) * (-P) ** j * U[j] for j in range(3)]
    T = sum(
        R ** (2 - j)
        * P**j
        * sum(abs(c) * Q**l * P ** (d - l) for l, c in enumerate(part))
        for j, part in enumerate(A)
    )
    need(cs == row['coefficients'] and T == row['cost'], 'evaluation and exact cost')
    D = sum(c * Y**j for j, c in enumerate(cs))
    need(D % Q**N == 0 and abs(D) < (Y + 1) ** 2 * T, 'actual source dividend')
    return D
