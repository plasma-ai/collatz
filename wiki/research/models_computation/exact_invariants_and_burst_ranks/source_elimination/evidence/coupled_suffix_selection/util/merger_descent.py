"""Complete finite first-merger and first-descent comparison through 10^6.

The trajectory cap is a failure, never a termination conclusion.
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

def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def run():
    owner = {1: (2, 0), 2: (2, 1)}
    counts = Counter()
    examples = []
    maxlead = (0, None)
    for R in range(4, 1000001, 2):
        if R % 3 == 0:
            continue
        x = R - 1
        path = []
        while x not in owner:
            path.append(x)
            x = step(x)
            if len(path) > 10000:
                raise RuntimeError('undecided ordinary trajectory')
        s = len(path)
        Q, t = owner[x]
        if not 0 < Q < R:
            raise RuntimeError('strict original canonical price')
        for i, v in enumerate(path):
            owner[v] = (R, i)
        n = R - 1
        d = 0
        while n >= R - 1:
            n = step(n)
            d += 1
            if d > 10000:
                raise RuntimeError('uncompleted first descent')
        counts['canonical_ranks'] += 1
        counts['strictly_before' if s < d else 'at_descent' if s == d else 'after_descent'] += 1
        if s == 0:
            counts['cut_zero'] += 1
        if 0 < s < d:
            counts['positive_cut_before'] += 1
            if len(examples) < 12:
                examples.append(dict(R=R, Q=Q, s=s, t=t, meeting=x, first_descent=d))
        if d - s > maxlead[0]:
            maxlead = (d - s, dict(R=R, Q=Q, s=s, t=t, meeting=x, first_descent=d))
    data = dict(counts=dict(counts), examples=examples, max_clock_lead=maxlead, basin_values=len(owner))
    return data
