"""Complete finite two-direction panels at the original packet price.

For fixed first wait r, every second wait is exhausted by monotone
exponent lifting until s>=N. For fixed second wait s, every first wait
is exhausted until r>=3N+2. The finite panel limits only r in the first
direction and s in the second. Precision exhaustion raises. Inputs and
all arithmetic are exact; the initial precision heuristic is not a proof.
"""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from pathlib import Path
from itertools import product
from collections import Counter
import json
import random

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
N0=181549864782
P=188286357654
D=3**23
C0=452462283127
JSTAR=1459496671757834122103436258709470307111638647474261862182822545006511862668855
def need(ok, label):
    if not ok:
        raise ArithmeticError(label)

def valuation(n, p):
    need(n != 0, 'nonzero valuation input')
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v

def qbound(t):
    q = 1
    while 5 * 2 ** (t + q) >= 3 ** q:
        q += 1
    return q

def log2mod3(target, depth):
    """Least nonnegative e with 2^e=target mod 3^depth."""
    e = 0 if target % 3 == 1 else 1
    period, mod = (2, 3)
    for _ in range(1, depth):
        mod *= 3
        choices = [e + d * period for d in range(3) if pow(2, e + d * period, mod) == target % mod]
        need(len(choices) == 1, 'unique ternary exponent lift')
        e = choices[0]
        period *= 3
    need(0 <= e < period and pow(2, e, mod) == target % mod, 'least lift')
    return e

def parity(x):
    need(x.denominator % 2 == 1, '2-adic integer rational')
    return x.numerator % 2

def rational_step(x, m=3, c=1):
    return (m * x + c) / 2 if parity(x) else x / 2
def affine(word):
    A, B, D = (1, 0, 1)
    for bit in word:
        if bit == 'O':
            A, B = (3 * A, 3 * B + D)
        D *= 2
    return (A, B, D)

check=need
M=420
def symbolic_v3(u, v, e, n):
    """Exact v3 of (u*2^n+v)/3^e, not a precision-cap success."""
    check(u != 0 and abs(v).bit_length() < n, 'nonzero symbolic integer')
    precision = max(e + 8, 32)
    while True:
        mod = 3 ** precision
        residue = (u * pow(2, n, mod) + v) % mod
        if residue:
            val = 0
            while residue % 3 == 0:
                residue //= 3
                val += 1
            check(val >= e, 'nonintegral symbolic state')
            return val - e
        precision *= 2

def original_price(state, n):
    u, v, e = state
    p = D * u - 2 ** 34 * 3 ** e
    q = D * v - (D - C0) * 3 ** e
    check(abs(q).bit_length() < n, 'price separation needs more work')
    return (p > 0) - (p < 0) if p else (q > 0) - (q < 0)

def apply_inverse(state, word):
    u, v, e = state
    for c in word:
        u *= 2
        v *= 2
        if c == 'E':
            v -= 3 ** e
        else:
            e += 1
    return (u, v, e)
def v3(n, cap):
    if n == 0:
        return cap
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c

def priced(r, s, q):
    if r + s >= q:
        return False
    return 5 * 2 ** (r + s + q) < 3 ** q

def lift_run(Tg, start, stop, prec):
    """Least x>=start-class with 2^x = Tg mod 3^v, v=1,2,...; yields (x, full depth)."""
    mod = 3 ** prec
    x = next((c for c in start if (pow(2, c, 3) - Tg) % 3 == 0))
    t, g, period, v = (pow(2, x, mod), 4 % mod, 2, 1)
    while x < stop:
        d = (t - Tg) % mod
        w = v + v3(d // 3 ** v, prec - v) if d else prec
        if w >= prec - 8:
            raise RuntimeError('precision cap reached')
        yield (x, w)
        while v < w + 1:
            nm = 3 ** (v + 1)
            g2 = g * g % mod
            for k, gk in ((0, 1), (1, g), (2, g2)):
                if (t * gk - Tg) % nm == 0:
                    t, x = (t * gk % mod, x + k * period)
                    break
            else:
                raise RuntimeError('lift failed')
            g, period, v = (g2 * g % mod, period * 3, v + 1)

def exact_verify(j, r, u, s, v):
    n = N0 + P * j + 2
    st = (1, -4, 0)
    for letter in 'E' * r + 'O' * u + 'E' * s + 'O' * v:
        if letter == 'O':
            if not symbolic_v3(*st, n) >= 1:
                raise ArithmeticError('non-native O')
        st = apply_inverse(st, letter)
    return original_price(st, n) < 0

def run(j, TA, TB):
    global M
    N = N0 + P * j
    M = max(420, (N.bit_length() * 631) // 1000 + 260)
    mod = 3 ** M
    X = (pow(2, N + 2, mod) - 5) % mod
    Tg = -pow(X, -1, mod) % mod
    lam_lifts, last = ([], None)
    for x, w in lift_run(Tg, (0, 1), 3 * N + 2, M):
        lam_lifts += [x] * (w - len(lam_lifts))
    Ustar = len(lam_lifts)
    A = dict(TA=TA, cases=0, payers=[], necessary_one_wait=[], max_depth=0)
    two_r = 1
    for r in range(TA + 1):
        L = (two_r * X + 1) % mod
        two_r = 2 * two_r % mod
        lam = v3(L, M)
        if lam == 0:
            continue
        if priced(r, 0, lam):
            A['necessary_one_wait'].append((r, lam))
        for u in range(1, lam + 1):
            prec = M - u
            m2 = 3 ** prec
            y = (pow(2, u, m2) * (L // 3 ** u) - 1) % m2
            if y % 3 == 0:
                continue
            A['cases'] += 1
            for s, w in lift_run(-pow(y, -1, m2) % m2, (1, 2), N, prec):
                A['max_depth'] = max(A['max_depth'], w)
                if priced(r, s, u + w) and exact_verify(j, r, u, s, w):
                    A['payers'].append((r, u, s, w))
    B = dict(TB=TB, Ustar=Ustar, lam_lifts_head=lam_lifts[:9], cases=0, payers=[], max_depth=0)
    Xinv = pow(X, -1, mod)
    for s in range(1, TB + 1):
        e = v3(2 ** s - 1, 99)
        for u in range(1, Ustar + 1 - e):
            B['cases'] += 1
            c = (3 ** u * (2 ** s - 1) * pow(2, -(s + u), mod) - 1) % mod
            for r, w in lift_run(c * Xinv % mod, (0, 1), 3 * N + 2, M):
                B['max_depth'] = max(B['max_depth'], w)
                if w > u and priced(r, s, w) and exact_verify(j, r, u, s, w - u):
                    B['payers'].append((r, u, s, w - u))
    ver = [dict(word=p, exact=exact_verify(j, *p)) for p in A['payers'] + B['payers']]
    return dict(j=str(j) if j > 10 ** 9 else j, N_bits=N.bit_length(), A=A, B=B, verified=ver)
