from util.common import need
"""Exact affine guards, nonlinear quotient and positive-inverse first tests."""
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
import sympy as s
X, U = s.symbols('X U')

def val2(n):
    n = abs(n)
    if not n:
        raise ValueError('zero valuation')
    return (n & -n).bit_length() - 1

def replay(y, p, q, word):
    ys = [y]
    for e in word:
        need((p * y + (p - q) * e) % q == 0, 'Exact obligation at line 20')
        y = (p * y + (p - q) * e) // q
        ys.append(y)
    return ys

def native(y, p, word):
    delta, c0, c, words = {9: (2, 5, 1, ('110', '101')), 243: (36, 251, 115, ('1110110', '1101110')), 2187: (128, 2363, 139, ('11110111000', '11110110100'))}[p]
    need((delta * y - c0) % c == 0, 'Exact obligation at line 29')
    x = (delta * y - c0) // c
    need(x > 0, 'Exact obligation at line 31')
    original = x
    S = B = t = 0
    for e in word:
        for bit in map(int, words[e]):
            need(x % 2 == bit, 'Exact obligation at line 36')
            B = 3 ** bit * B + bit * 2 ** t
            S += bit
            t += 1
            x = (3 * x + 1) // 2 if bit else x // 2
            need(2 ** t * x == 3 ** S * original + B, 'Exact obligation at line 41')
    return dict(original=original, steps=t, odds=S, carry=B, endpoint=x)

def nonlinear_test(p, q, y, word):
    M = len(word)
    c = p - q
    ys = replay(y, p, q, word)
    beta = s.Rational(q, p)
    u0 = -s.Rational(p * y, c)
    E = sum((e * X ** j for j, e in enumerate(word)))
    H = E - s.Rational(p * ys[-1], c) * X ** M
    G = X ** M * (p * X - q)
    need(H.subs(X, beta) == u0, 'Exact obligation at line 53')
    tested = []
    for m in [M - 2, M]:
        for k in [1, 2, 3]:
            Phi = s.expand((U - E) * (1 + X * U + U ** k) + X ** m * (U ** k + X + 1))
            R = s.rem(Phi.subs(U, H), G, X)
            need(s.rem(R - Phi.subs(U, E), X ** m, X) == 0, 'Exact obligation at line 59')
            need(R.subs(X, beta) == Phi.subs({X: beta, U: u0}), 'Exact obligation at line 60')
            need(s.degree(R, X) <= M, 'Exact obligation at line 61')
            if m == M:
                need(s.rem(R, X ** M, X) == 0, 'Exact obligation at line 63')
                need(s.degree(s.cancel(R / X ** M), X) <= 0, 'Exact obligation at line 64')
            tested.append([m, k, str(R.subs(X, beta))])
    need(s.rem(H - E, X ** M, X) == 0, 'Exact obligation at line 67')
    R = s.rem((U - E).subs(U, H), G, X)
    need(R == -s.Rational(p * ys[-1], c) * X ** M, 'Exact obligation at line 70')
    return dict(p=p, q=q, source=y, M=M, endpoint=ys[-1], canonical_coefficient=str(-s.Rational(p * ys[-1], c)), tests=tested)

def positive_inverse(p, q, y, word):
    c = p - q
    M = len(word)
    need(word[1] == 1, 'Exact obligation at line 78')
    ff = [p * y + c * word[0]] + [c * e for e in word[1:]]
    f0 = ff[0]
    need(f0 % q == 0, 'Exact obligation at line 81')
    r = [F(1)]
    for n in range(1, M):
        r.append(-sum((ff[j] * r[n - j] for j in range(1, n + 1))) / f0)
    D = lcm(*(v.denominator for v in r))
    need(val2(D) == (M - 1) * val2(f0), 'Exact obligation at line 86')
    A = [int(D * v) for v in r]
    Pr = [(F(D * f0) if i == 0 else F(0)) - p * y * a for i, a in enumerate(A)]
    Pr = [v / c for v in Pr]
    Dc = lcm(*(v.denominator for v in Pr))
    A = [Dc * a for a in A]
    P = [int(Dc * v) for v in Pr]
    g = reduce(gcd, A + P)
    A = [a // g for a in A]
    P = [v // g for v in P]
    need(val2(g) == 0 and A[-1] % 2 == 1, 'Exact obligation at line 99')
    for n in range(M):
        need(sum((A[i] * word[n - i] for i in range(n + 1))) == P[n], 'Exact obligation at line 101')
    beta = F(q, p)
    av = sum((a * beta ** i for i, a in enumerate(A)))
    pv = sum((a * beta ** i for i, a in enumerate(P)))
    Z = p ** (M - 1) * (p * y * av + c * pv)
    B = p ** (M - 1) * (p * y * sum((abs(a) * beta ** i for i, a in enumerate(A))) + c * sum((abs(a) * beta ** i for i, a in enumerate(P))))
    need(Z.denominator == 1 and int(Z) % q ** M == 0 and (Z > 0), 'Exact obligation at line 108')
    need(B >= Z >= q ** M, 'Exact obligation at line 109')
    return dict(p=p, q=q, source=y, M=M, word=''.join(map(str, word)), f0=f0, denominator=D, second_clearing=Dc, content=g, A=A, P=P, Z=str(Z), bill=str(B), conductor=q ** M, log2_bill_over_conductor=log2(B.numerator) - log2(B.denominator) - M * log2(q), denominator_v2=val2(D), full_original_bank=native(y, p, word) if p != 3 else None)

def distance_checks():
    tests = []
    for p, q in [(9, 8), (243, 128), (2187, 2048)]:
        for y in [2, 3, q + 2, q * q + 2]:
            need(y % q not in (0, q - 1), 'Exact obligation at line 120')
            t = max(val2(y), val2(y + 1))
            need(0 < t < val2(q), 'Exact obligation at line 122')
            tests.append(dict(p=p, q=q, y=y, survival=0, nearest_distance=str(F(1, 2 ** t))))
    return tests

def cycle_checks():
    rows = []
    for multiplier, carry, start in [(3, -1, 5), (3, -1, 17), (5, 1, 1), (5, 1, 13)]:
        x = start
        B = S = t = 0
        word = []
        while not t or x != start:
            e = x % 2
            word.append(e)
            B = multiplier ** e * B + e * 2 ** t
            S += e
            t += 1
            x = (multiplier * x + carry) // 2 if e else x // 2
            need(2 ** t * x == multiplier ** S * start + carry * B, 'Exact obligation at line 138')
            need(t <= 20, 'Exact obligation at line 139')
        need((multiplier ** S - 2 ** t) * start + carry * B == 0, 'Exact obligation at line 140')
        rows.append(dict(multiplier=multiplier, carry=carry, start=start, p=multiplier ** S, q=2 ** t, B=B, word=''.join(map(str, word))))
    return rows
