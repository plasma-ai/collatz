"""Common-interval auxiliary word inventory: homogeneous second clock.

Enumerates formal shortcut paths with relaxed power guards and a homogeneous
second clock. The original coordinate is retained. Each leaf has an exact
rational interval and one residue class. Integer square-root enclosures of
weights and volumes are certified; the separate floats are diagnostics.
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
EPS = 1 << 44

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
    stack = [(0, 0, 1, 0, 1, 1, h, 0, 0, initial, None)]
    nodes = leaves = populated = total = 0
    native_lo = native_hi = 0
    qlo_total = qhi_total = vlo_total = vhi_total = count_volume_hi = 0
    projection_lo = projection_hi = 0
    core_qlo = core_qhi = core_plo = core_phi = 0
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
        s, t, p, C, r, b, H, s0, j, I, k0 = stack.pop()
        if j == 0 and s == h:
            k0 = t
        if s - s0 > H:
            if j == 0:
                if p * (EPS + 1) < (1 << s) * EPS:
                    continue
            elif p * (EPS + 1) ** 2 < (1 << s) * EPS ** 2:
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
                    M1 = 1 << s0 + 1
                    Nfirst, _, _ = count(I, r % M1, M1)
                    projection = F(Nfirst, 1 << s - s0)
                    pl = projection * wlo
                    pu = projection * whi
                    projection_lo += pl.numerator // pl.denominator
                    projection_hi += -(-pu.numerator // pu.denominator)
                    require(k0 is not None, 'common_intervals.py:88 k0 is not None')
                    if 100 * k0 < 99 * h and (EPS + 1) * 3 ** (k0 + 1) > 1 << h + 45:
                        core_qlo += N * wlo
                        core_qhi += N * whi
                        core_plo += pl.numerator // pl.denominator
                        core_phi += -(-pu.numerator // pu.denominator)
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
                        require((p * x + C) % (1 << s) == 0, 'common_intervals.py:109 (p * x + C) % (1 << s) == 0')
                        z = p * x + C >> s
                        require(x not in actual, 'common_intervals.py:111 x not in actual')
                        actual[x] = z
                        a = isqrt((z << 2 * P) // x)
                        native_lo += a
                        native_hi += a + 1
                    continue
                max_y = p * I[1] / (1 << s)
                Hmax = max_y.numerator.bit_length() - max_y.denominator.bit_length() + 1
                for H2 in range(h, Hmax + 1):
                    L = F(1 << s + H2, p)
                    U = F(1 << s + H2 + 1, p)
                    J = intersect(I, L=L, U=U)
                    if J is not None:
                        stack.append((s, t, p, C, r, b, H2, s, 1, J, k0))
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
            require(pn * rn + Cn >> sn & 1 == bit, 'common_intervals.py:134 pn * rn + Cn >> sn & 1 == bit')
            stack.append((sn, tn, pn, Cn, rn, bit, H, s0, j, I, k0))

    def shadow(x):
        n = x
        t = A = 0
        while A <= h:
            z = 3 * n + 1
            a = (z & -z).bit_length() - 1
            n = z >> a
            t += 1
            A += a
        p = 3 ** t
        if p * (EPS + 1) < (1 << A) * EPS:
            return None
        H = (p * x).bit_length() - 1 - A
        if H < h:
            return None
        D = 0
        while D <= H:
            z = 3 * n + 1
            a = (z & -z).bit_length() - 1
            n = z >> a
            t += 1
            D += a
        if 3 ** t * (EPS + 1) ** 2 < (1 << A + D) * EPS ** 2:
            return None
        return n
    direct = {x: z for x in range((1 << h) + 1, 1 << h + 1, 2) if (z := shadow(x)) is not None}
    require(actual == direct, 'common_intervals.py:150 actual == direct')
    group_l1 = fsum((abs(n - v) for n, v, l, a in groups.values()))
    high_budget = F(6, 5) * (1 << h - 1) * F(29, 30) ** (2 * h) * (1 << P)
    low_budget = F(3, 2) * (1 << h - 1) * F(29, 30) ** (2 * h) * (1 << P)
    require(projection_hi < low_budget, 'common_intervals.py:154 projection_hi < low_budget')
    return dict(h=h, complete=True, nodes=nodes, leaves=leaves, occupied_leaves=populated, native_count=total, continuous_volume=fsum(vterms), signed_discrepancy=total - fsum(vterms), absolute_leaf_error=fsum(absterms), squared_leaf_error=fsum(sqrterms), count_group_absolute_error=group_l1, homogeneous_volume=fsum(homvol), homogeneous_signed_error=fsum(signed_weight), homogeneous_native_lo_scaled=str(qlo_total), homogeneous_native_hi_scaled=str(qhi_total), homogeneous_volume_lo_scaled=str(vlo_total), homogeneous_volume_hi_scaled=str(vhi_total), first_projection_lo_scaled=str(projection_lo), first_projection_hi_scaled=str(projection_hi), signed_high_residual_lo_scaled=str(qlo_total - projection_hi), signed_high_residual_hi_scaled=str(qhi_total - projection_lo), high_residual_budget_passes=qhi_total - projection_lo < high_budget, core_Q_lo_scaled=str(core_qlo), core_Q_hi_scaled=str(core_qhi), core_projection_lo_scaled=str(core_plo), core_projection_hi_scaled=str(core_phi), core_high_residual_lo_scaled=str(core_qlo - core_phi), core_high_residual_hi_scaled=str(core_qhi - core_plo), core_high_residual_budget_passes=core_qhi - core_plo < high_budget, factor_three_certified=qhi_total < 3 * vlo_total, weighted_abs_error_lo_scaled=str(abs_weight_lo), weighted_triangle_bound_fails=abs_weight_lo > 2 * vhi_total, count_volume_hi_scaled=str(count_volume_hi), native_count_exceeds_volume_certified=total << P > count_volume_hi, native_weight_lo_scaled=str(native_lo), native_weight_hi_scaled=str(native_hi), scale_bits=P, seconds=monotonic() - start, groups=[{'t': t, 'A': s, 'count': n, 'volume': v, 'leaves': l, 'absolute_error': a} for (t, s), (n, v, l, a) in sorted(groups.items())])
rows = []
for h in range(3, 9):
    r = compute(h)
    rows.append(r)
    print({k: v for k, v in r.items() if k != 'groups'}, flush=True)
    (OUT / 'common_intervals.json').write_text(json.dumps(rows, indent=2) + '\n')
    if not r['complete']:
        break
