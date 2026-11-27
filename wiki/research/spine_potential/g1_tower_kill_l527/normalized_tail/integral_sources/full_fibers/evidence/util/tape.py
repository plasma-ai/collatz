"""Tape: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from math import gcd, lcm, isqrt
from flint import fmpq, fmpq_mat, fmpq_poly


def v2(n):
    n = abs(int(n))
    return (n & -n).bit_length() - 1


def tape(spec, K):
    p = spec.split(':')
    kind = p[0]
    d = []
    if kind == 'ramp':
        h, d0 = (int(p[1]), int(p[2]))
        d = [d0 + (j + h - 1) // h for j in range(K)]
    elif kind == 'thue':
        h, d0 = (int(p[1]), int(p[2]))
        d = [d0 + (j + h - 1) // h + (bin(j).count('1') & 1) for j in range(K)]
    elif kind == 'plateau':
        c = int(p[1])
        D = 1
        while len(d) < K:
            d += [D] * (c * D)
            D += 1
        d = d[:K]
    elif kind == 'sqrt':
        d0 = int(p[1])
        d = [d0 + isqrt(2 * j) for j in range(K)]
    return d


def seq(d, K):
    q = fmpq(3, 2)
    aa = [None] * K
    bb = [None] * K
    pa, pb = (fmpq(-1), fmpq(0))
    for k in range(K):
        r = q ** d[k]
        pa, pb = (r * pa, r * pb - 2**k)
        aa[k], bb[k] = (pa, pb)
    return (aa, bb)


def seed_mod(d, prec):
    mod = 2**prec
    S = 0
    tot = 0
    for j in range(len(d)):
        S += d[j]
        if j + S >= prec:
            break
        tot = (tot + pow(2, j + S, mod) * pow(pow(3, S, mod), -1, mod)) % mod
    return -tot % mod


def certified_seed(spec, prec):
    count = 32
    while True:
        d = tape(spec, count)
        omitted_lower = count + sum(d)
        if omitted_lower >= prec:
            return (seed_mod(d, prec), omitted_lower)
        count *= 2


def entry_val(d, k):
    return k + 1 + d[k + 1]


def perm_min(vals):
    n = len(vals)
    import itertools

    if n <= 9:
        return min(
            (
                sum((vals[i][s[i]] for i in range(n)))
                for s in itertools.permutations(range(n))
            )
        )
    INF = 10**18
    u = [0] * (n + 1)
    v = [0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [INF] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = INF
            j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = vals[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    return sum((vals[p[j] - 1][j - 1] for j in range(1, n + 1)))


def pencil(aa, bb, n, s, a, r=1):
    idx = [[a + r * i + s * j for j in range(n)] for i in range(n)]
    A = fmpq_mat([[aa[t] for t in row] for row in idx])
    B = fmpq_mat([[bb[t] for t in row] for row in idx])
    da = A.det()
    if da:
        pp = (-A.solve(B)).charpoly() * da
    else:
        vals = [(A * M + B).det() for M in range(n + 1)]
        pp = fmpq_poly(0)
        binom = fmpq_poly(1)
        X = fmpq_poly([0, 1])
        for k in range(n + 1):
            pp += vals[0] * binom
            vals = [y - x for x, y in zip(vals, vals[1:])]
            binom = binom * (X - k) / (k + 1)
    den = 1
    for c in pp:
        den = lcm(den, int(c.denominator))
    cs = [int(c * den) for c in pp]
    while len(cs) > 1 and cs[-1] == 0:
        cs.pop()
    g = gcd(*cs)
    return ([c // g for c in cs], den, g, idx)
