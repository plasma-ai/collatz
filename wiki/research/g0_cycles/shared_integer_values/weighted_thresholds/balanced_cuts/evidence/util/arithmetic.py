"""Exact row reconstruction, smooth cores and balanced Bezout cuts."""

from __future__ import annotations

from math import gcd


def need(test, message):
    if not test:
        raise ValueError(message)


def core(x, m=3):
    x = abs(x)
    if not x:
        return 0
    x //= x & -x
    while x % m == 0:
        x //= m
    return x


def cycle(w, m=3):
    need(
        bool(w) and all(type(e) is int and e >= 1 for e in w), 'positive exponent word'
    )
    n, E = 0, 0
    for e in w:
        n = m * n + (1 << E)
        E += e
    D = (1 << E) - m ** len(w)
    values = []
    for e in w:
        values.append(n)
        n, rem = divmod(m * n + D, 1 << e)
        need(rem == 0, 'nonintegral numerator row')
    need(n == values[0], 'closure')
    need(all(v % 2 and v % m for v in values), 'wrong exact valuation')
    return values, D


def ordinary(x, K, m=3, d=1):
    w, values = [], [x]
    for _ in range(K):
        t = m * values[-1] + d
        e = (t & -t).bit_length() - 1
        w.append(e)
        values.append(t >> e)
    return w, values


def egcd(a, b):
    r0, r1, s0, s1, t0, t1 = a, b, 1, 0, 0, 1
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
        t0, t1 = t1, t0 - q * t1
    return r0, s0, t0


def add(c, i, value):
    c[i] = c.get(i, 0) + value
    if c[i] == 0:
        del c[i]


def module_check(w):
    n, D = cycle(w)
    need(D > 0 and 1 in w, 'module domain')
    g = gcd(n[0], D)
    need(gcd(*n) == g, 'unrestricted module')
    z = [v // g for v in n]
    q = D // g
    b = gcd(*(v - z[0] for v in z))
    need(b > 0, 'nonconstant word required')
    delta = gcd(*(e - 1 for e in w))
    need(gcd(b, q) == 1, 'balanced factor and denominator overlap')
    need(b == gcd(*(v + q for v in z)), 'shifted gcd identity')
    need((2 * ((1 << delta) - 1)) % b == 0, 'exponent gcd bound')
    need(b % 4 == 2, 'exact dyadic balanced gcd')
    return n, D, g, q, b, delta


def two_generator(w):
    n, D, g, q, b, delta = module_check(w)
    i = w.index(1)
    exit_exp = min(e for e in w if e > 1)
    j = w.index(exit_exp)
    K = len(w)
    # U=y_(i+1)-y_i. J=(2^exit_exp-3)*R_i+R_j=2^exit_exp-2.
    L = (1 << exit_exp) - 2
    P = n[(i + 1) % K] - n[i]
    h, a, bcoef = egcd(P, L * D)
    t = gcd(P // g, L)
    need(h == t * g, 'two-generator index')
    if exit_exp in (2, 3):
        need(core(t) == 1, 'smooth unit constant')
    c = {}
    add(c, (i + 1) % K, a)
    add(c, i, -a)
    for k, value in [
        (i, -3 * (L - 1)),
        ((i + 1) % K, 2 * (L - 1)),
        (j, -3),
        ((j + 1) % K, 1 << exit_exp),
    ]:
        add(c, k, bcoef * value)
    need(sum(c.values()) == 0, 'unbalanced repair')
    N = sum(value * n[k] for k, value in c.items())
    need(N == t * g and core(N) == g * core(t), 'incorrect repair value')
    need(len(c) <= 4, 'repair arity')
    return dict(
        K=K,
        E=sum(w),
        q_bits=q.bit_length(),
        value=f'{t}/q',
        unit_constant=L,
        smooth_numerator=t,
        support=c,
        weight_bits=max(abs(v).bit_length() for v in c.values()),
        strict=(core(t) < q),
    )
