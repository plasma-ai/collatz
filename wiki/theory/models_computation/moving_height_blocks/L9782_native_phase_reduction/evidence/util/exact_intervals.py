"""Exact source-interval/CRT leaves for two native moving-height blocks.

Enumerates formal shortcut paths with both original-source guards. Each leaf
has an exact rational original interval and one residue class. Counts and
native square-root enclosures are exact; continuous volumes and signed error
norms are diagnostic floats, not certificates. Small-height construction test.
"""
from util.require import require
from fractions import Fraction as F
from math import isqrt, fsum, sqrt, log2
from pathlib import Path
from time import monotonic
import json
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
P = 48

def intersect(I, L=None, U=None, closed=False):
    lo, hi, hc = I
    if L is not None:
        lo = max(lo, L)
    if U is not None:
        if U < hi:
            hi, hc = (U, closed)
        elif U == hi:
            hc = hc and closed
    if lo > hi or (lo == hi and (not hc)):
        return None
    return (lo, hi, hc)

def survive(I, p, C, s):
    diff = (1 << s) - p
    if diff > 0:
        return intersect(I, U=F(C, diff), closed=True)
    if diff == 0:
        return I if C >= 0 else None
    return intersect(I, L=F(-C, -diff))

def count(I, r, M):
    lo, hi, hc = I
    a = (lo - r) / M
    b = (hi - r) / M
    qlo = -(-a.numerator // a.denominator)
    qhi = b.numerator // b.denominator
    if not hc and b.denominator == 1:
        qhi -= 1
    return (max(0, qhi - qlo + 1), qlo, qhi)

def block(x, m=3, c=1):
    y = x
    h = x.bit_length() - 1
    a = 0
    while a <= h and y != 1:
        z = m * y + c
        v = (z & -z).bit_length() - 1
        y = z >> v
        a += v
    return y

def compute(h, maxnodes=3000000):
    initial = (F(1 << h), F(1 << h + 1), False)
    stack = [(0, 0, 1, 0, 1, 1, h, 0, 0, initial)]
    nodes = leaves = populated = total = 0
    native_lo = native_hi = 0
    qlo_total = qhi_total = vlo_total = vhi_total = count_volume_hi = 0
    abs_weight_lo = 0
    vterms = []
    absterms = []
    sqrterms = []
    homvol = []
    signed_weight = []
    actual = {}
    groups = {}
    start = monotonic()
    while stack:
        nodes += 1
        if nodes > maxnodes:
            raise ValueError('word-tree node limit exhausted')
        s, t, p, C, r, b, H, s0, j, I = stack.pop()
        if s - s0 > H:
            I = survive(I, p, C, s)
            if I is None:
                continue
            if b:
                if j == 1:
                    M = 1 << s + 1
                    N, ql, qh = count(I, r, M)
                    exact_vol = (I[1] - I[0]) / M
                    vol = float(exact_vol)
                    whi = isqrt((p << 2 * P) // (1 << s)) + 1
                    wlo = whi - 1
                    qlo_total += N * wlo
                    qhi_total += N * whi
                    lower = wlo * exact_vol
                    upper = whi * exact_vol
                    vlo_total += lower.numerator // lower.denominator
                    vhi_total += -(-upper.numerator // upper.denominator)
                    cv = (1 << P) * exact_vol
                    count_volume_hi += -(-cv.numerator // cv.denominator)
                    err = N - vol
                    ae = wlo * abs(F(N) - exact_vol)
                    abs_weight_lo += ae.numerator // ae.denominator
                    leaves += 1
                    total += N
                    populated += bool(N)
                    vterms.append(vol)
                    absterms.append(abs(err))
                    sqrterms.append(err * err)
                    w = sqrt(p / (1 << s))
                    homvol.append(w * vol)
                    signed_weight.append(w * err)
                    key = (t, s)
                    old = groups.setdefault(key, [0, 0.0, 0, 0.0])
                    old[0] += N
                    old[1] += vol
                    old[2] += 1
                    old[3] += abs(err)
                    for q in range(ql, qh + 1):
                        x = r + M * q
                        require((p * x + C) % (1 << s) == 0, 'exact_intervals.py:92 (p * x + C) % (1 << s) == 0')
                        z = p * x + C >> s
                        require(x not in actual, 'exact_intervals.py:94 x not in actual')
                        actual[x] = z
                        a = isqrt((z << 2 * P) // x)
                        native_lo += a
                        native_hi += a + 1
                    continue
                max_y = (p * I[1] + C) / (1 << s)
                Hmax = max_y.numerator.bit_length() - max_y.denominator.bit_length() + 1
                for H2 in range(h, Hmax + 1):
                    L = F((1 << s + H2) - C, p)
                    U = F((1 << s + H2 + 1) - C, p)
                    J = intersect(I, L=L, U=U)
                    if J is not None:
                        stack.append((s, t, p, C, r, b, H2, s, 1, J))
                continue
        if b:
            pn = 3 * p
            Cn = 3 * C + (1 << s)
            tn = t + 1
        else:
            pn = p
            Cn = C
            tn = t
        sn = s + 1
        for bit in (0, 1):
            rn = r
            if pn * rn + Cn >> sn & 1 != bit:
                rn += 1 << sn
            require(pn * rn + Cn >> sn & 1 == bit, 'exact_intervals.py:117 pn * rn + Cn >> sn & 1 == bit')
            stack.append((sn, tn, pn, Cn, rn, bit, H, s0, j, I))
    direct = {x: block(block(x)) for x in range((1 << h) + 1, 1 << h + 1, 2) if block(x) >= x and block(block(x)) >= x}
    require(actual == direct, 'exact_intervals.py:121 actual == direct')
    group_l1 = fsum((abs(n - v) for n, v, l, a in groups.values()))
    return dict(h=h, complete=True, nodes=nodes, leaves=leaves, occupied_leaves=populated, native_count=total, continuous_volume=fsum(vterms), signed_discrepancy=total - fsum(vterms), absolute_leaf_error=fsum(absterms), squared_leaf_error=fsum(sqrterms), count_group_absolute_error=group_l1, homogeneous_volume=fsum(homvol), homogeneous_signed_error=fsum(signed_weight), homogeneous_native_lo_scaled=str(qlo_total), homogeneous_native_hi_scaled=str(qhi_total), homogeneous_volume_lo_scaled=str(vlo_total), homogeneous_volume_hi_scaled=str(vhi_total), factor_three_certified=qhi_total < 3 * vlo_total, weighted_abs_error_lo_scaled=str(abs_weight_lo), weighted_triangle_bound_fails=abs_weight_lo > 2 * vhi_total, count_volume_hi_scaled=str(count_volume_hi), native_count_exceeds_volume_certified=total << P > count_volume_hi, native_weight_lo_scaled=str(native_lo), native_weight_hi_scaled=str(native_hi), scale_bits=P, seconds=monotonic() - start, groups=[{'t': t, 'A': s, 'count': n, 'volume': v, 'leaves': l, 'absolute_error': a} for (t, s), (n, v, l, a) in sorted(groups.items())])
rows = []
for h in range(3, 9):
    r = compute(h)
    rows.append(r)
    print({k: v for k, v in r.items() if k != 'groups'}, flush=True)
    (OUT / 'exact_intervals.json').write_text(json.dumps(rows, indent=2) + '\n')
    if not r['complete']:
        break
