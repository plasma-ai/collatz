"""Finite guarded optimization and factorization-free odd lifts."""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from flint import fmpz_mat
from exact import require
from sources import prefix, record
from source_check import verify_forms, depths, source


def dot(v, w):
    return sum((a * b for a, b in zip(v, w)))

def gauss(rows):
    v, w = [r[:] for r in rows]
    cv, cw = ([1, 0], [0, 1])
    while True:
        if dot(w, w) < dot(v, v):
            v, w, cv, cw = (w, v, cw, cv)
        vv = dot(v, v)
        q = (2 * dot(v, w) + vv) // (2 * vv)
        if q == 0:
            break
        w = [x - q * y for x, y in zip(w, v)]
        cw = [x - q * y for x, y in zip(cw, cv)]
    require(dot(v, v) <= dot(w, w) and 2 * abs(dot(v, w)) <= dot(v, v), 'Gauss conditions')
    return (v, w, cv, cw)

def interval(v, w, j, H):
    lo = hi = None
    for a, b in zip(v, w):
        if a == 0:
            if abs(j * b) > H:
                return None
            continue
        x, y = sorted((F(-H - j * b, a), F(H - j * b, a)))
        lower = -(-x.numerator // x.denominator)
        upper = y.numerator // y.denominator
        lo = lower if lo is None else max(lo, lower)
        hi = upper if hi is None else min(hi, upper)
    require(lo is not None and hi is not None, 'nonzero first vector')
    return (lo, hi) if lo <= hi else None

def guarded(rows):
    v, w, cv, cw = gauss(rows)
    require(any((r[1] % 3 for r in rows)), 'guard unavailable')
    starts = [(max(map(abs, r)), r, c) for r, c in ((v, cv), (w, cw)) if r[1] % 3]
    H, best, coords = min(starts)
    det = abs(v[0] * w[1] - v[1] * w[0])
    vv = dot(v, v)
    bound = isqrt(2 * H * H * vv // (det * det))
    for j in range(-bound, bound + 1):
        points = {F(0)}
        for a, b in ((v[0], w[0]), (v[1], w[1]), (v[0] + v[1], w[0] + w[1]), (v[0] - v[1], w[0] - w[1])):
            if a:
                points.add(F(-j * b, a))
        candidates = set()
        for x in points:
            c = x.numerator // x.denominator
            candidates.update(range(c - 3, c + 5))
        for i in candidates:
            pair = [i * a + j * b for a, b in zip(v, w)]
            if pair[1] % 3 == 0:
                continue
            height = max(map(abs, pair))
            co = [i * a + j * b for a, b in zip(cv, cw)]
            if (height, pair, co) < (H, best, coords):
                H, best, coords = (height, pair, co)
    checkH = H - 1
    jbound = isqrt(2 * checkH * checkH * vv // (det * det))
    intervals = []
    for j in range(-jbound, jbound + 1):
        allowed = interval(v, w, j, checkH)
        intervals.append([j, list(allowed) if allowed else None])
        if allowed is None:
            continue
        lo, hi = allowed
        for i in range(lo, min(hi, lo + 2) + 1):
            require((i * v[1] + j * w[1]) % 3 == 0, 'smaller guarded point exists')
    require(best == [coords[0] * rows[0][k] + coords[1] * rows[1][k] for k in (0, 1)], 'coordinates')
    require(best[1] % 3 != 0 and max(map(abs, best)) == H, 'guard or height')
    return dict(minimum=str(H), vector=list(map(str, best)), coordinates=list(map(str, coords)), certificate=dict(reduced_basis=[list(map(str, v)), list(map(str, w))], unimodular_rows=[cv, cw], preceding_jbound=jbound, preceding_intervals=intervals))

def pull(rows, D, empty=False, family='p2'):
    a, b, t = (1, 0, 0) if empty else prefix(D, family)[:3]
    return [[-U * 3 ** D * a, -U * 3 ** D * (b + (1 << t)) + V * (1 << t + D)] for U, V in rows]

def v2(n):
    require(n != 0, 'zero valuation')
    return (abs(n) & -abs(n)).bit_length() - 1

def record_short(item, U, V):
    """Certify the needed precision from original bits before local summation."""
    family = item.get('family', 'p2')
    D = item['D']
    content = gcd(U, V)
    U //= content
    V //= content
    a, b, t = prefix(D, family)[:3]
    aa = -U * 3 ** D * a
    bb = -U * 3 ** D * (b + (1 << t)) + V * (1 << t + D)
    gg = gcd(aa, bb)
    A = aa // gg
    B = bb // gg
    ds, _ = depths(family, D)
    H = max((f['original']['valuation'] for f in item['forms'])) + 32
    for _ in range(5):
        value = (A * source(ds, H) + B) % (1 << H)
        if value:
            needed = v2(value) - t - D + v2(gg) + 1
            require(needed > 0, 'positive local certification horizon')
            return record(U, V, D, needed, family)
        H *= 2
    raise ArithmeticError('no finite nonzero value certified in the bounded extension')

def odd_saturated_guard_basis(base):
    det = abs(base[0][0] * base[1][1] - base[0][1] * base[1][0])
    Q = 1 << v2(det)
    h = fmpz_mat(base + [[Q, 0], [0, Q]]).hnf()
    rows = [[int(x) for x in row] for row in h.tolist() if any(row)]
    require(len(rows) == 2 and rows[1][0] == 0, 'odd saturation HNF')
    require(abs(rows[0][0] * rows[1][1]) == Q, 'odd saturation index')
    require(rows[0][0] % 3 != 0, 'odd saturation first projection')
    return ([[3 * x for x in rows[0]], rows[1]], Q)

def lift_back(vector, base):
    x, y = vector
    (a, b), (c, d) = base
    det = a * d - b * c
    coeff = [F(x * d - y * c, det), F(y * a - x * b, det)]
    m = lcm(*(v.denominator for v in coeff))
    require(m % 2 == 1, 'lift multiplier must be odd')
    co = [int(m * v) for v in coeff]
    require([co[0] * base[0][j] + co[1] * base[1][j] for j in (0, 1)] == [m * x, m * y], 'lift reconstructs original lattice vector')
    return (m, co)
