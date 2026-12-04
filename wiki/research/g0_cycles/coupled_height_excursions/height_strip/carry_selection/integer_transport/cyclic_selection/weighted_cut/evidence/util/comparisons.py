"""Actual-forcing and signed/multiplier comparison controls."""
from fractions import Fraction as F


def need(condition, message):
    if not condition:
        raise ValueError(message)


def cycle(mu, f, start):
    x = start
    xs = []
    w = []
    while x not in xs:
        xs.append(x)
        v = mu * x + f
        need(v > 0, 'exact evidence condition')
        e = (v & -v).bit_length() - 1
        need(e > 0, 'exact evidence condition')
        w.append(e)
        x = v >> e
        need(len(w) <= 100, 'exact evidence condition')
    need(x == start, 'exact evidence condition')
    return (xs, w)

def bound(mu, f, xs, w):
    n = len(w)
    Rnum = 2 ** sum(w)
    Rden = mu ** n
    ps = []
    for i in range(n):
        for j in range(i + 1, n):
            l = c = b = 0
            while w[(i + l) % n] == w[(j + l) % n]:
                c += w[(i + l) % n]
                l += 1
                need(l < n, 'exact evidence condition')
            d = c + min(w[(i + l) % n], w[(j + l) % n])
            while w[(i - b - 1) % n] == w[(j - b - 1) % n]:
                b += 1
                need(b < n, 'exact evidence condition')
            den = 2 ** d * mu ** b
            q = F(abs(xs[i] - xs[j]), den)
            need(q.denominator == 1 and q >= 1, 'exact evidence condition')
            ps.append((i, j, den))
    if f < 0:
        need(Rnum < Rden, 'exact evidence condition')
        return dict(product_bound_applies=False, pair_count=len(ps))
    need(Rnum > Rden, 'exact evidence condition')
    roots = []
    for r in range(n):
        lam = F(1)
        beta = F(0)
        slopes = [None] * n
        offs = [None] * n
        upper = None
        for k in range(n):
            i = (r + k) % n
            slopes[i] = lam
            offs[i] = beta
            if lam < 1:
                upper = min(upper, beta / (1 - lam)) if upper is not None else beta / (1 - lam)
            lam = mu * lam / 2 ** w[i]
            beta = (mu * beta + f) / 2 ** w[i]
        C = sum((min(F(1), 1 / v) for v in slopes))
        ub = F(f, 2 * mu) * C * F(Rnum + Rden, Rnum - Rden)
        upper = min(upper, ub) if upper is not None else ub
        if r == xs.index(min(xs)):
            need(min(xs) < upper, 'exact evidence condition')
        if upper < 1:
            continue
        vals = [max((abs((slopes[i] - slopes[j]) * z + offs[i] - offs[j]) for z in [F(1), upper])) / den for i, j, den in ps]
        if vals:
            roots.append(min(vals))
    E = max(roots) if roots else None
    if ps:
        need(E is not None and E >= 1, 'exact evidence condition')
    return dict(product_bound_applies=True, pair_count=len(ps), envelope=E)
