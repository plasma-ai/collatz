"""Exact deterministic source and polynomial inputs for the finite tests.

The critical word uses the stated fixed pseudorandom seed; no integer
realization of that infinite formal word is asserted.
"""
from math import gcd
import random
from tools import Checker

CHECKER = Checker(quiet=True)

def norm1(a, b, q, k, D):
    up, um = a + b, b - a
    return max((up*k + q)**2 + D*up*up, (um*k + q)**2 + D*um*um)

def content(a, b, q, k, D):
    c2 = (k*a)**2 + D*a*a
    c1 = 2*(k*a)*(k*b + q) + 2*D*a*b
    c0 = (k*b + q)**2 + D*b*b
    return gcd(gcd(c2, c1), c0), (c2, c1, c0)

def adaptive_D(C):
    return 3*C - 1 if C % 4 == 1 else 9*C - 1

def climbs_of_seed(M, steps):
    x, a, b, t, sigma = M, 1, 0, 0, 0
    out = []
    xs = []
    for _ in range(steps):
        xs.append((x, a, b, t, sigma))
        if x % 2: x, a, b, sigma = (3*x + 1)//2, 3*a, 3*b + 2**t, sigma + 1
        else: x = x//2
        t += 1
        if x == 1: break
    for (x, a, b, t, sigma) in xs:
        if x % 2 and t >= 1:
            d = ((x + 1) & -(x + 1)).bit_length() - 1
            if d >= 2: out.append((x, a, b, t, sigma, d))
    return out

def critical_entropic(count, seed):
    rng = random.Random(seed)
    word, stages = [], []
    q, odds, evens = 20, 0, 0
    while len(word) < count:
        while True:
            choices = [rng.randrange(2) for _ in range(q)]
            if sum(choices) <= q // 2:
                break
        h = sum(choices)
        for bit in choices:
            word += [1, bit, 0]
        anchor = len(word)
        odds += 4 * q + h
        target = (3**odds).bit_length() - 1 - odds - 5 * (q - 19)
        e = target - evens - (2 * q - h)
        if not CHECKER.check('critical reset length is positive', e >= 1):
            raise AssertionError('critical reset length')
        word += [1] * (3 * q) + [0] * e
        stages.append(dict(q=q, anchor=anchor, depth=3 * q, e=e))
        evens, q = target, q + 1
    return word, stages
