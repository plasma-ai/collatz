"""Replay corrected cone equivalence, clock strips and literal controls."""
from cone import direct, v2
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

def check(b, msg):
    if not b:
        raise ArithmeticError(msg)
count = events = 0
for J in range(1, 9):
    for k in range(0, 9 * J + 4):
        m = J + k + 1
        N = 3 ** m
        p = 3 ** J + 2 ** J
        for H in range(max(3, J + 1), 40):
            B = 1 << H
            c = B - 1
            Q = (1 << k + 2) - 3 ** (k + 1)
            Z = pow(1 << k + 2, -1, N) * (3 ** (k + 1) + pow(B, -1, N) * Q) % N
            lo_num = (1 << m + 1) + c * (2 * 3 ** (m - 1) + 3 ** (k + 1) * (1 << J))
            hi_num = (1 << m + 1) + c * 3 ** (k + 1) * p
            factor = B * (1 << m + 1)
            passes = lo_num < factor * Z < hi_num
            result = direct(J, k, H)
            check(passes == (result is not None), 'corrected Z equivalence')
            if passes:
                X, r = divmod(B * Z - 1, 3 ** (k + 1))
                check(r == 0, 'X integral')
                v = (c * p - (1 << m + 1) * X) // 3 ** J
                e = v2(Z - 1)
                s = Z - 1 >> e
                ell = H + 1 + e
                check(result == (v, s, ell), 'corrected Z endpoint')
                events += 1
            count += 1
check(direct(1, 0, 6) is None, 'coarse-Z counterexample')
check(direct(2, 0, 67) == (38259913634360551499, 1, 68), 'H67 corrected seed')
strip_bases = []
for J, L in ((1, 2), (3, 2), (5, 2), (1, 3)):
    H = J + L
    c = (1 << H) - 1
    v = (1 << J) - 1
    a = (1 << L) - 1
    q = a * 3 ** J + c
    e = v2(q)
    k = e - 2
    result = None if k < 0 else direct(J, k, H)
    check(result is None or result[1] <= v, 'SD strip base')
    strip_bases.append(dict(J=J, L=L, k=k, event=result))
check(3 ** 22 < 2 ** 22 * 127 ** 2, 'L2 uniform growth base')
check(Fraction(3, 2) ** 4 < 7, 'L3 uniform growth base')
for p in (3, 5, 7):
    for J in range(1, 6):
        for k in range(5):
            w = [1] * (J - 1) + [2] + [1] * k + [9]
            R = A = 0
            for e in w:
                R = p * R + (1 << A)
                A += e
            m = J + k + 1
            check((p - 2) * R == p ** (k + 1) * (p ** J + 2 ** J) - 2 ** (m + 1), 'multiplier analogue')
control_rows = []
for p, f, x0 in ((3, -1, 5), (3, -1, 17), (3, 1, -1), (3, 1, -5), (3, 1, -17), (5, 1, 1), (5, 1, 13), (5, 1, 17)):
    x = x0
    xs = []
    es = []
    for _ in range(100):
        xs.append(x)
        n = p * x + f
        e = v2(abs(n))
        x = n // (1 << e)
        es.append(e)
        if x == x0:
            break
    check(x == x0 and gcd(len(xs), sum(es)) == 1, 'literal cycle control')
    control_rows.append(dict(p=p, f=f, xs=xs, es=es))
check(3 * 213 + 1 == (1 << 7) * 5 and 3 * 35 + 1 == 2 * 53, 'local control')
check(v2(213 - 35) == 1, 'local shadow identity')
c = 7
z = 1
path = [z]
letters = []
for _ in range(8):
    n = 5 * z - c
    e = v2(abs(n))
    z = n // (1 << e)
    path.append(z)
    letters.append(e)
    if e > 3:
        break
check(z == -41 and letters[-1] == 5 and (5 * 41 >= 7), 'p5 high eligible event')
