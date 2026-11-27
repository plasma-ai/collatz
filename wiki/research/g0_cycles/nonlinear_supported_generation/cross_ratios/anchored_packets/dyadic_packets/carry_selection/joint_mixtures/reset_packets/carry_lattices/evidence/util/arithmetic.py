"""Exact elementary word arithmetic for short literal packet evidence."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def carry(w, q=3):
    c, power = 0, 1
    for a in w:
        c = q*c + power
        power *= 2**a
    return c


def disc(w, q=3):
    return 2**sum(w) - q**len(w)


def orbit(w, q=3, k=1):
    x = F(k*carry(w, q), disc(w, q))
    z, out = x, []
    for a in w:
        out.append(z)
        z = (q*z+k)/2**a
    need(z == x, "rational fixed point")
    return out


def decode(c, n, A, q=3):
    w = []
    while n > 1:
        e = c-q**(n-1)
        if e <= 0 or e % 2:
            return None
        a = (e & -e).bit_length()-1
        w.append(a)
        A -= a
        c = e >> a
        n -= 1
        if A < n:
            return None
    if c != 1 or A < 1:
        return None
    return tuple(w+[A])


def solve(A, b):
    a = [[F(t) for t in row] + [F(x)] for row, x in zip(A, b)]
    n = len(b)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return None
        a[j], a[pivot] = a[pivot], a[j]
        q = a[j][j]
        a[j] = [x / q for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                q = a[i][j]
                a[i] = [x - q*y for x, y in zip(a[i], a[j])]
    return [r[-1] for r in a]


def clock_sum(w, p, n):
    return sum(w[(p + i) % len(w)] for i in range(n))


def block(w, p, i, j):
    return tuple(w[(p + z) % len(w)] for z in range(i, j))


def cls(w):
    return abs(disc(w)) // gcd(carry(w), abs(disc(w)))


def compositions(n, total):
    if n == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total-n+2):
        for rest in compositions(n-1, total-first):
            yield (first,)+rest


def native_controls():
    out = []
    for label, word, q, k in [("M5", "12", 3, -1), ("M17", "1112114", 3, -1),
                              ("F13", "115", 5, 1), ("F17", "133", 5, 1),
                              ("negative3_5", "12", 3, 1), ("negative3_17", "1112114", 3, 1),
                              ("positive1", "2", 3, 1)]:
        w = tuple(map(int, word))
        xs = orbit(w, q, k)
        need(all(x.denominator == 1 and x.numerator % 2 for x in xs), "native ordinary control")
        for i, a in enumerate(w):
            need(q*xs[i] + k == 2**a*xs[(i+1) % len(w)], "native exponent")
        out.append(dict(label=label, q=q, k=k, w=w, states=xs))
    return out



def write_json(name, result):
    """Write only disposable reconstructed output beside this evidence owner."""
    output = Path(__file__).resolve().parents[1] / "output"
    output.mkdir(exist_ok=True)
    (output / (name + ".json")).write_text(json.dumps(result, indent=2, default=str) + "\n")
