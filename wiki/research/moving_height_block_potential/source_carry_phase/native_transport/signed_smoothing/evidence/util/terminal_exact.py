"""Exact terminal debts, source exchange smoothing, and uniform carry envelope.

All populations are native originals. This supplies finite evidence and checks
constants in the separate analytic envelope proof; it is not a uniform bound
on the residual terminal debt.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import os
import sys
import json
import numpy as np
from shared import OUT, need
from common import lam, raw_block
from local_transport import native
from carried_certificate import moment, carried, ROOT_SCALE, OUT_SCALE
from moment_norm import q, power_bounds

def constants():
    mlo, mhi = ((1 + q[0]) / 2, (1 + q[1]) / 2)
    need(F(3 ** 363) < (F(989, 1000) * mlo) ** 1280, 'exact obligation: F(3 ** 363) < (F(989, 1000) * mlo) ** 1280')
    need(F(3 ** 363 * 2 ** 18) < (F(999, 1000) * mlo) ** 1280, 'exact obligation: F(3 ** 363 * 2 ** 18) < (F(999, 1000) * mlo) ** 1280')
    need(F(3 ** 341 * 2 ** 40) < (F(124, 125) * mlo) ** 1280, 'exact obligation: F(3 ** 341 * 2 ** 40) < (F(124, 125) * mlo) ** 1280')
    need(F(989, 1000) < F(5953, 6000) < 1, 'exact obligation: F(989, 1000) < F(5953, 6000) < 1')
    H, w = (4096, 2304)
    y = (1 << 4097) - ((1 << 1793) + 1) // 3
    need(y.bit_length() - 1 == H and y & 1, 'exact obligation: y.bit_length() - 1 == H and y & 1')
    state = (3 * y + 1) // 2
    need(state == (1 << 1792) * (3 * (1 << 2304) - 1), 'exact obligation: state == (1 << 1792) * (3 * (1 << 2304) - 1)')
    for bit in [0] * 1792 + [1] * 2304:
        need(state & 1 == bit, 'exact obligation: state & 1 == bit')
        state = (3 * state + 1) // 2 if bit else state // 2
    need(F(3 ** (33 * w) * 2 ** (2 * 1790)) > F(6001) ** 64 * mhi ** (64 * H), 'exact obligation: F(3 ** (33 * w) * 2 ** (2 * 1790)) > F(6001) ** 64 * mhi ** (64 * H)')
    return dict(theta='11/20', A_upper='989/1000', B_upper='999/1000', C_upper='124/125', uniform_Y_ratio_upper='5953/6000', all_word_counterexample=dict(H=H, w=w, R0='1/3', Z0='2/3', source='2^4097-(2^1793+1)/3', word='0^1792 1^2304', Y0_upper=6001, YH_lower=6001), scope='An actual positive integer after its forced odd step; no claim that it belongs to the two-block native core.')

def terminal(z, bins):
    x, t, A, H = (z['x'], z['t'], z['A'], z['H'])
    y, tt, aa, last = raw_block(x, x.bit_length() - 1, 3, 1)
    need((tt, aa) == (t, A), 'exact obligation: (tt, aa) == (t, A)')
    cc = 3 * ((y << A) - 3 ** t * x) + (1 << A)
    TT = t + 1
    AA = A + 1
    v = (3 * y + 1) // 2
    M0 = moment(t, A, H, bins)
    Y0 = carried(M0, cc, TT, AA)
    for b in z['bits']:
        need(b == v & 1, 'exact obligation: b == v & 1')
        if b:
            cc = 3 * cc + (1 << AA)
            TT += 1
        AA += 1
        v = (3 * v + 1) // 2 if b else v // 2
        need(v << AA == 3 ** TT * x + cc, 'exact obligation: v << AA == 3 ** TT * x + cc')
    w = sum(z['bits'])
    MH = moment(t + w, A + H, 0, bins)
    YH = carried(MH, cc, TT, AA)
    bounds = [(MH[0] - M0[1], MH[1] - M0[0]), (YH[0] - Y0[1], YH[1] - Y0[0])]
    if 20 * w <= 11 * H:
        need(all((hi < 0 for lo, hi in bounds)), 'exact obligation: all((hi < 0 for lo, hi in bounds))')
        need(F(YH[1], Y0[0]) < F(5953, 6000), 'exact obligation: F(YH[1], Y0[0]) < F(5953, 6000)')
    return (bounds, w, (M0, Y0), (MH, YH))

def census(h, rounds=4):
    size = 1 << h - 1
    arr = np.zeros((size, 2), dtype=np.int64)
    counts = np.array([u.bit_count() for u in range(size)], dtype=np.int64)
    degrees = counts * (h - 1 - counts)
    bins = {}
    N = low = 0
    fam = [0, 0]
    errs = [0, 0]
    signedlo = [0, 0]
    signedhi = [0, 0]
    errors_by_slice = [[0, 0] for _ in range(h)]
    for x in range((1 << h) + 1, 1 << h + 1, 2):
        z = native(x, h)
        if z is None:
            continue
        bounds, w, initial, final = terminal(z, bins)
        N += 1
        fam[z['t'] - z['k']] += 1
        low += 20 * w <= 11 * z['H']
        for a, (lo, hi) in enumerate(bounds):
            arr[z['word'] >> 1, a] = hi
            errs[a] += hi - lo
            signedlo[a] += lo
            signedhi[a] += hi
            errors_by_slice[z['k'] - 1][a] += hi - lo
    original = np.array(arr, copy=True)
    ids = np.arange(size, dtype=np.int64)
    pairs = []
    for i in range(h - 1):
        for j in range(i + 1, h - 1):
            left = ids[(ids >> i & 1 == 0) & (ids >> j & 1 == 1)]
            pairs.append((left, left ^ 1 << i ^ 1 << j))
    scales = (ROOT_SCALE, OUT_SCALE)
    allows = (F(1 << h - 2) * lam[0] ** (2 * h), 18002 * F(1 << h - 1) * lam[0] ** (2 * h))
    rows = []
    variance_tests = []
    for step in range(rounds + 1):
        costs = []
        norms = []
        for a in range(2):
            total = F(0)
            norm = F(0)
            for k in range(h):
                g = [int(v) for v in arr[counts == k, a]]
                den = (k * (h - 1 - k) or 1) ** step
                net = sum(g)
                sq = sum((v * v for v in g))
                need(net == sum(map(int, original[counts == k, a])) * den, 'exact obligation: net == sum(map(int, original[counts == k, a])) * den')
                total += F(sum((max(v, 0) for v in g)), den * scales[a])
                rad = isqrt(len(g) * sq)
                if rad * rad < len(g) * sq:
                    rad += 1
                norm += F(net + rad, 2 * den * scales[a])
                if step == 2 and len(g) > 1 and (den > 1):
                    n = h - 1
                    d = k * (n - k)
                    NN = len(g)
                    base = [int(v) for v in original[counts == k, a]]
                    S0 = NN * sum((v * v for v in base)) - sum(base) ** 2
                    S2 = NN * sq - net ** 2
                    ret = F(d + (n - 2) ** 2 + 4 * (k - 1) * (n - k - 1), d ** 3)
                    tau = (NN * ret - 1) / (NN - 1)
                    if S0 > 0 and tau > 0:
                        E = errors_by_slice[k][a]
                        er = E * (isqrt(NN) + 1)
                        lower = max(F(0), F(isqrt(S2), den) - er)
                        upper = isqrt(S0) + 1 + er
                        ratio = lower ** 2 / (tau * upper ** 2)
                        variance_tests.append(dict(mode=a, k_prime=k, N=NN, isotropic_coefficient=str(tau), norm_over_isotropic_lower_exact=str(ratio), norm_over_isotropic_lower=float(ratio), certified_violation=ratio > 1))
            need(total <= norm, 'exact obligation: total <= norm')
            if step:
                need(total <= F(rows[-1]['costs'][a]), "exact obligation: total <= F(rows[-1]['costs'][a])")
                need(norm < allows[a], 'exact obligation: norm < allows[a]')
            costs.append(total)
            norms.append(norm)
        rows.append(dict(step=step, costs=list(map(str, costs)), residual_upper_ratios=[float(costs[a] / allows[a]) for a in range(2)], norm_costs=list(map(str, norms)), Cauchy_upper_ratios=[float(norms[a] / allows[a]) for a in range(2)]))
        print('h', h, 'step', step, 'terminal residual and Cauchy ratios', rows[-1]['residual_upper_ratios'], rows[-1]['Cauchy_upper_ratios'], flush=True)
        if step == rounds:
            break
        need(int(np.max(np.abs(arr))) * int(max(degrees)) < 2 ** 63, 'exact obligation: int(np.max(np.abs(arr))) * int(max(degrees)) < 2 ** 63')
        nxt = np.zeros_like(arr)
        for left, right in pairs:
            nxt[left] += arr[right]
            nxt[right] += arr[left]
        nxt[degrees == 0] = arr[degrees == 0]
        arr = nxt
    out = dict(h=h, N=N, families=fam, low_terminal_count=low, capacity_error_units=errs, scales=scales, signed_debt_intervals_units=list(zip(signedlo, signedhi)), signed_debt_upper_ratios=[float(F(signedhi[a], scales[a]) / allows[a]) for a in range(2)], rows=rows, centered_isotropy_tests=variance_tests, standing='Exact finite terminal transport; no uniform arithmetic estimate.')
    (OUT / f'terminal_exact_h{h}.json').write_text(json.dumps(out, indent=2))
    return out

def cells():
    bins = {}
    out = []
    for h, m, r in [(75, 73, 3558041424740990114919), (90, 88, 8261535110399321114279479)]:
        xs = [r + (1 << m) * j for j in range(4, 8)]
        init = [[0, 0], [0, 0]]
        debt = [[0, 0], [0, 0]]
        records = []
        for x in xs:
            z = native(x, h)
            need(z is not None, 'exact obligation: z is not None')
            bounds, w, initial, final = terminal(z, bins)
            for a in range(2):
                for side in range(2):
                    init[a][side] += initial[a][side]
                    debt[a][side] += bounds[a][side]
            records.append(dict(x=str(x), t=z['t'], A=z['A'], H=z['H'], w=w, debt_bounds=[list(map(str, b)) for b in bounds]))
        out.append(dict(h=h, records=records, net_debt_over_initial_interval=[[float(F(debt[a][0], init[a][1])), float(F(debt[a][1], init[a][0]))] for a in range(2)]))
    return out

def separate_modes():
    x = 4328551
    z = native(x, 22)
    need(z is not None, 'exact obligation: z is not None')
    bounds, w, initial, final = terminal(z, {})
    need(bounds[0][1] < 0 < bounds[1][0], 'exact obligation: bounds[0][1] < 0 < bounds[1][0]')
    return dict(x=x, h=22, t=z['t'], A=z['A'], H=z['H'], w=w, terminal_over_initial_intervals=[[float(F(final[a][0], initial[a][1])), float(F(final[a][1], initial[a][0]))] for a in range(2)], exact_debt_bounds=[list(map(str, b)) for b in bounds], scope='Actual native source: p terminal debt negative, Y terminal debt positive.')
if __name__ == '__main__':
    result = dict(constants=constants(), high_cells=cells(), different_terminal_signs=separate_modes())
    (OUT / 'terminal_constants_cells.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result), flush=True)
    for h in map(int, sys.argv[1:] or ['12', '16']):
        census(h)
