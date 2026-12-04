"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from .exact import zstar, N

P = (1, 2, 1, 2, 2)
Q = (1, 2, 1, 2, 1, 2, 2)
ZMIN = 759037952
T = (F(16 * 93312, 39), F(16 * 319, 39) - F(4, 3))


def source(pat):
    n, E, C = (0, 0, 0)
    for s in pat:
        ns, es, cs = (5, 8, 0) if s == 'P' else (7, 11, 1)
        C = 3**ns * C + 2**E * cs
        n += ns
        E += es
    return (n, E, C)


def decode(y, E, n):
    if y % 2 != 1:
        return None
    word = []
    used = 0
    for j in range(n):
        pr = 3 * y + 1
        a = (pr & -pr).bit_length() - 1
        if a < 1 or used + a > E:
            return None
        word.append(a)
        used += a
        y = pr // 2**a
    return tuple(word) if used == E else None


def good_lines(word, mu, nu):
    a, b = (mu, nu)
    out = []
    for e in word:
        a, b = (3 * a, 3 * b + 1)
        out.append((a, b))
        if a > T[0] or (T[0] - a) * ZMIN + T[1] - b <= 0:
            return (False, out)
        a, b = (a / 2**e, b / 2**e)
    return (True, out)


def run_one(mu, pat, nxt):
    require(mu.denominator % 2, 'macro_test: mu.denominator % 2')
    n, E, C = source(pat)
    mod = 2 ** (E + 1)
    end_parity = int(nxt == 'Q')
    r = (2**E * end_parity - C) * pow(3**n, -1, mod) % mod
    base = -mu * zstar['Q']
    out = []
    counts = dict(inputs=0, native_same_type=0, integral_output=0, safe=0)
    k0 = (-150 - base).__ceil__()
    k1 = (220 - base).__floor__()
    for k in range(k0, k1 + 1):
        nu = base + k
        counts['inputs'] += 1
        y = mu * r + nu
        yr = y.numerator * pow(y.denominator, -1, mod) % mod
        w = decode(yr, E, n)
        if w is None:
            continue
        counts['native_same_type'] += 1
        nu2 = (3**n * nu + N(w) - mu * C) / 2**E
        if (nu2 + mu * zstar[pat[-1]]).denominator != 1:
            continue
        counts['integral_output'] += 1
        ok, lines = good_lines(w, mu, nu)
        if not ok:
            continue
        counts['safe'] += 1
        out.append(
            dict(
                nu=str(nu),
                nu_out=str(nu2),
                target=list(w),
                max_slope=str(max((a for a, b in lines))),
                output_in_window=-150 <= nu2 <= 220,
            )
        )
    return dict(mu=str(mu), pattern=pat, next=nxt, counts=counts, rows=out)


def run():
    slopes = [
        F(3109588, 351),
        F(93312, 13),
        F(93312, 13) - F(1, 3159),
        F(93312, 13) + F(1, 3159),
    ]
    rows = [
        run_one(mu, pat, nxt)
        for mu in slopes
        for pat in ('PP', 'PPQ', 'PPPQ', 'PPQQ')
        for nxt in 'PQ'
    ]
    for row in rows:
        print(row['mu'], row['pattern'], row['next'], row['counts'])
