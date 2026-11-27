"""Exact gcd-free coordinates and ranks for fixed ordinary paths."""

from audit import need
from collections import deque
from fractions import Fraction as Q
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys


def step(x):
    z, a = (3 * x + 1, 0)
    while z % 2 == 0:
        z //= 2
        a += 1
    return (z, a)


def factor(n):
    ans = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] = ans.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        ans[n] = ans.get(n, 0) + 1
    return ans


def val(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def span_basis(columns):
    pivots = {}
    for col in columns:
        x = col
        while x:
            p = x.bit_length() - 1
            if p not in pivots:
                pivots[p] = x
                break
            x ^= pivots[p]
    return pivots


def in_span(x, basis):
    while x:
        p = x.bit_length() - 1
        if p not in basis:
            return False
        x ^= basis[p]
    return True


def gcd_basis(numbers):
    bases = set((n for n in numbers if n > 1))
    while True:
        ordered = sorted(bases)
        changed = False
        for i, a in enumerate(ordered):
            for b in ordered[i + 1 :]:
                g = gcd(a, b)
                if g > 1:
                    bases.remove(a)
                    bases.remove(b)
                    bases.update((x for x in (g, a // g, b // g) if x > 1))
                    changed = True
                    break
            if changed:
                break
        if not changed:
            need(
                all(
                    (
                        gcd(a, b) == 1
                        for i, a in enumerate(ordered)
                        for b in ordered[i + 1 :]
                    )
                ),
                'all((gcd(a, b) == 1 for i, a in enumerate(ordered) for b in ordered[i + 1:]))',
            )
            return ordered


def coords(n, bases):
    remaining = n
    aa = []
    for b in bases:
        a = 0
        while remaining % b == 0:
            remaining //= b
            a += 1
        aa.append(a)
    need(
        remaining == 1 and prod((b**a for a, b in zip(aa, bases))) == n,
        'remaining == 1 and prod((b ** a for a, b in zip(aa, bases))) == n',
    )
    return aa


def rank(columns):
    pivots = {}
    for col in columns:
        col = list(map(Q, col))
        for i in range(len(col)):
            if col[i] == 0:
                continue
            if i not in pivots:
                pivots[i] = [x / col[i] for x in col]
                break
            scale = col[i]
            col = [x - scale * y for x, y in zip(col, pivots[i])]
    return len(pivots)


def mask(n):
    return sum(
        (
            (val(3 * n, p) + val(3 * n + 1, p)) % 2 << i
            for i, p in enumerate(project_primes)
        )
    )


def rowcoords(n, np, a):
    return [
        a * v2 - v3 + vnp - vn for v2, v3, vnp, vn in zip(vc[2], vc[3], vc[np], vc[n])
    ]


def fullmask(col):
    return sum(
        (x % 2 << i for i, (x, b) in enumerate(zip(col, bases)) if isqrt(b) ** 2 != b)
    )


def prodq(xs):
    ans = Q(1)
    for x in xs:
        ans *= x
    return ans
