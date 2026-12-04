"""Exact source-word bounds; no universal source admission is assumed."""
from fractions import Fraction as F
from functools import reduce


def need(condition, message):
    if not condition:
        raise ValueError(message)


def bound_min(n, s):

    def excludes(b):
        return (3 * b + 1) ** n < 2 ** s * b ** n
    hi = 1
    while not excludes(hi):
        hi *= 2
    lo = 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if excludes(mid):
            hi = mid
        else:
            lo = mid
    return hi

def contexts(p):
    w, x = (p['w'], p['x'])
    n = len(w)
    out = []
    for l in range(n):
        groups = {}
        for i in range(n):
            key = tuple((w[(i + j) % n] for j in range(l)))
            groups.setdefault(key, []).append(i)
        for key, ids in groups.items():
            if len(ids) < 2:
                continue
            vals = [x[(i + l) % n] for i in ids]
            W = max(vals) - min(vals)
            den = 2 * 3 ** l * (len(vals) - 1)
            out.append(dict(l=l, k=len(vals), ids=ids, word=key, W=W, den=den, ratio=W / den))
    return out

def cyclotomic_at(X, Y, d):
    out = {}
    for j in range(1, d + 1):
        if d % j:
            continue
        value = X ** j - Y ** j
        for k, v in out.items():
            if j % k == 0:
                value //= v
        out[j] = value
    need(reduce(lambda a, b: a * b, out.values(), 1) == X ** d - Y ** d, 'exact evidence condition')
    return out

def exact_prefix_envelope(p, B):
    w = p['w']
    n = len(w)
    env = []
    for r in range(n):
        slopes = [None] * n
        offsets = [None] * n
        lam = F(1)
        beta = F(0)
        for j in range(n):
            i = (r + j) % n
            slopes[i] = lam
            offsets[i] = beta
            lam = 3 * lam / 2 ** w[i]
            beta = (3 * beta + 1) / 2 ** w[i]
        env.append((slopes, offsets))
    rows = []
    for c in contexts(p):
        best_by_root = []
        for slopes, offsets in env:
            ids = [(i + c['l']) % n for i in c['ids']]
            width = max((abs((slopes[i] - slopes[j]) * m + offsets[i] - offsets[j]) for i in ids for j in ids for m in (0, B)))
            best_by_root.append(width / c['den'])
        rows.append((max(best_by_root), c['l'], c['k']))
    return (min(rows), env)

def pairs(w):
    n = len(w)
    rows = []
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
            rows.append((i, j, 2 ** d * 3 ** b, l, b, d))
    return rows

def bounds(p, minimum=3, weighted=True):
    w = p['w']
    n = len(w)
    ps = pairs(w)
    B = F(bound_min(n, sum(w)))
    roots = []
    actual = min(((abs(p['x'][i] - p['x'][j]) / den, i, j, l, b, d) for i, j, den, l, b, d in ps))
    for r in range(n):
        lam = F(1)
        beta = F(0)
        slopes = [None] * n
        offsets = [None] * n
        upper = B
        for k in range(n):
            i = (r + k) % n
            slopes[i] = lam
            offsets[i] = beta
            if lam < 1:
                upper = min(upper, beta / (1 - lam))
            lam = 3 * lam / 2 ** w[i]
            beta = (3 * beta + 1) / 2 ** w[i]
        C = sum((min(F(1), 1 / v) for v in slopes))
        if weighted:
            upper = min(upper, C * F(2 ** sum(w) + 3 ** n, 6 * (2 ** sum(w) - 3 ** n)))
        if upper < minimum:
            continue
        vals = []
        for i, j, den, l, b, d in ps:
            dl = slopes[i] - slopes[j]
            do = offsets[i] - offsets[j]
            v = max(abs(dl * minimum + do), abs(dl * upper + do)) / den
            vals.append((v, i, j, l, b, d))
        roots.append(dict(root=r, upper=upper, weight=C, certificate=min(vals)))
    return dict(bound=max((r['certificate'][0] for r in roots), default=F(0)), actual=actual, roots=roots)
