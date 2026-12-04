"""Exact integer rows, tail weights and shifted parity windows."""

from math import gcd
from functools import reduce
from checks import require


def make_rows(n, eps, first=0, last=None):
    m, ell = (9 * n, n // 2)
    if last is None:
        last = ell + 1
    ds = [0]
    for k in range(m + 2 * n + 10):
        ds.append(ds[-1] + eps(k + 2))
    rows, exponents, highs, lows, phi = ([], [], [], [], [])
    for i in range(first, last + 1):
        e = [j * (j + 1) // 2 - i * j + ds[m + i - j] - ds[m + i] for j in range(n + 1)]
        lo, hi = (min(e), max(e))
        row = [2 ** (3 * (v - lo)) * 3 ** (2 * (hi - v)) for v in e]
        rows.append(row)
        exponents.append(e)
        highs.append(hi)
        lows.append(lo)
        phi.append(3 * ((m + i) * (m + i - 1) // 2 + ds[m + i] + lo) + 10 * (m + i))
    return (rows, exponents, highs, lows, phi)


def build(n, eps, extra=2):
    ell, m = (n // 2, 9 * n)
    total = [0]
    for j in range(1, m + 2 * n + 30):
        total.append(total[-1] + eps(j))
    delta = [total[k + 1] - total[1] for k in range(len(total) - 1)]
    exps = [k * (k - 1) // 2 + d for k, d in enumerate(delta)]
    rows, phi = ([], [])
    for i in range(1, ell + extra + 1):
        k = m + i
        powers = [
            j * (j + 1) // 2 - i * j + delta[k - j] - delta[k] for j in range(n + 1)
        ]
        lo, hi = (min(powers), max(powers))
        row = [2 ** (3 * (e - lo)) * 3 ** (2 * (hi - e)) for e in powers]
        g = reduce(gcd, row)
        require(g % 2 == 1, 'g % 2 == 1')
        rows.append([v // g for v in row])
        phi.append(3 * (exps[k] + lo) + 10 * k - 0)
    return (ell, m, exps, rows, phi)


def window(n, eps):
    ell, m = (n // 2, 9 * n)
    w = 0 if eps(m + 2) == 0 else 1
    return (list(range(w, w + ell)), w + ell)
