"""Native quinary control: the local content collapse does not exclude divergence."""

from fractions import Fraction as F
from math import gcd
from pathlib import Path


def need(x, msg):
    if not x:
        raise ArithmeticError(msg)


def v2(x):
    need(x != 0, "nonzero evaluation")
    return (abs(x) & -abs(x)).bit_length() - 1


def native(m):
    n = (2**m - 1) // 3
    need(3 * n + 1 == 2**m, "ordinary quinary source")
    x = n
    s = 0
    c = 0
    rows = {}
    for t in range(m + 5):
        need(
            x >= n and 5**s * n + c == 2**t * x, "actual quinary original floor and row"
        )
        if t in (m - 1, m, m + 3, m + 4):
            rows[t] = dict(N=t, s=s, C=c, X=x)
        if x % 2:
            c = 5 * c + 2**t
            s += 1
            x = (5 * x + 1) // 2
        else:
            x //= 2

    def data(u, v, d):
        dp, dm = max(d, 0), max(-d, 0)
        a = 2**dp * 5 ** u["s"] - 2**dm * 5 ** v["s"]
        b = 2**dp * u["C"] - 2**dm * v["C"]
        e = a * n + b
        need(e != 0, "control remains nonzero in tested pair")
        g = gcd(a, b)
        aa, bb = a // g, b // g
        nu = v2(e // g)
        q = F(2**nu, abs(aa) + abs(bb))
        need(q <= n, "native integer consumer")
        return aa, bb, nu, q, g

    old = data(rows[m - 1], rows[m + 3], 1)
    need(old[:4] == (-3, -1, m, F(2**m, 4)), "old quinary row")
    u, v = rows[m], rows[m + 4]
    o = v["s"] - u["s"]
    power = 5**o
    dep = (v["C"] - power * u["C"]) // 2 ** u["N"]
    need(o == 1 and dep == 8, "one-odd native deposit")
    vi, vj = v2(u["X"]), v2(v["X"])
    pos = max(
        1,
        v["N"] - u["N"] + vj - vi + 1,
        (power + 2 ** (v["N"] + vj) * dep).bit_length(),
    )
    neg = max(1, u["N"] + vi - v["N"] - vj + 1)
    while 2**neg * power <= 1 + 2 ** (u["N"] + vi) * dep:
        neg += 1
    rows_found = []
    best = None
    for d in range(1 - neg, pos):
        row = data(u, v, d)
        g = row[-1]
        for p in (2, 5):
            while g % p == 0:
                g //= p
        need(g == 1, "no prime-to-ten odd content")
        if row[3] >= 1:
            rows_found.append(d)
        if best is None or row[3] > best[1]:
            best = (d, row[3])
    for d in (-neg, -neg - 1, pos, pos + 1):
        need(data(u, v, d)[3] < 1, "native cutoff check")
    return dict(
        m=m,
        n=n,
        old_Q=str(old[3]),
        interval=[1 - neg, pos - 1],
        weights=pos + neg - 1,
        useful_weights=rows_found,
        best_searched=dict(d=best[0], Q=str(best[1])),
    )
