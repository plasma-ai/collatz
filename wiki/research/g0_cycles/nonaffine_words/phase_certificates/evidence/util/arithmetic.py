"""Exact phase arithmetic; every check survives optimization mode."""

from math import gcd


def need(ok, message):
    if not ok:
        raise ValueError(message)


def numerators(word, multiplier=3):
    need(bool(word) and all(type(a) is int and a > 0 for a in word), 'word domain')
    D = 2 ** sum(word) - multiplier ** len(word)
    C = P = 0
    for a in word:
        C = multiplier * C + 2**P
        P += a
    Cs = [C]
    for a in word[:-1]:
        y = multiplier * Cs[-1] + D
        need(y % 2**a == 0, 'exact phase transport')
        Cs.append(y // 2**a)
    need(multiplier * Cs[-1] + D == 2 ** word[-1] * C, 'phase closure')
    need(all(c % 2 for c in Cs), 'odd phase numerators')
    return D, Cs


def primitive(w):
    return all(w != w[t:] + w[:t] for t in range(1, len(w)) if len(w) % t == 0)


def core(n, m=3):
    need(n != 0, 'nonzero unit-stripped numerator')
    n = abs(n)
    valuations = []
    for p in (2, m):
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        valuations.append(v)
    return n, tuple(valuations)


def odd_rep(c, D):
    r = c % D
    return r if r % 2 else r - D


def normal(C, D, L):
    need(D > 0 and D % 2 and gcd(D, L) == 1, 'unit domain')
    Q = odd_rep(C * pow(L, -1, D), D) if D > 1 else -1
    k = (C - L * Q) // D
    need(C - k * D == L * Q and Q % 2 and -D <= Q < D, 'centered identity')
    need((Q == -D) == (C % D == 0), 'ordinary boundary')
    need(gcd(Q, D) == gcd(C, D), 'full divisor gcd')
    need(abs(k) * D <= abs(C) + L * D, 'complete coefficient price')
    return Q, k


def b2(Q, D):
    low = (Q - D) // 2
    return low if low % 2 else (Q + D) // 2


def b3(Q, D):
    e = next(e for e in (-1, 0, 1) if (Q - 2 * e * D) % 3 == 0)
    return (Q - 2 * e * D) // 3


def phase_map(Q, a, D):
    Q = odd_rep(3 * Q, D)
    for _ in range(a):
        Q = b2(Q, D)
    return Q


def transport(word, Cs, i, j, k, m=3):
    need(word[i] == 1 and word[j] >= 2, 'mixed outgoing clocks')
    N = Cs[i] + Cs[j] - 2 * Cs[k]
    need(N % 4 == 2, 'exact nonvanishing and dyadic valuation')
    phases = tuple((t + 1) % len(word) for t in (i, j, k))
    coeff = (1, 2 ** (word[j] - 1), -(2 ** word[k]))
    target = sum(c * Cs[t] for c, t in zip(coeff, phases))
    need(m * N == 2 * target and target % 2, 'literal parity transport')
    a, av = core(N, m)
    b, bv = core(target, m)
    need(a == b and av[0] == 1 and bv == (0, av[1] + 1), 'same unit-cleared core')
    return a, phases, coeff, bv


def cycle(start, m, forcing):
    xs, word = [start], []
    for _ in range(10000):
        y, a = m * xs[-1] + forcing, 0
        need(y != 0, 'nonzero literal iterate')
        while y % 2 == 0:
            y //= 2
            a += 1
        need(a >= 1, 'positive exponent')
        word.append(a)
        if y == start:
            return xs, word
        need(y not in xs, 'return to stated start')
        xs.append(y)
    raise ValueError('cycle check exhausted')
