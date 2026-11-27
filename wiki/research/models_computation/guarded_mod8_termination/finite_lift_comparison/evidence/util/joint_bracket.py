"""Joint brackets for crossings between the L1230 and L1232 C3 lifts on the actual K6/K8 tails."""
import sys, json
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import numpy as np
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
sys.path.insert(0, str(ROOT / 'wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/util'))
sys.path.insert(0, str(ROOT / 'wiki/research/models_computation/guarded_mod8_termination/reset_configurations/evidence/util'))
from group_words import compose, gen_group
from reader_checks import make_tail
F1 = ((1, 2, 0), (0, 0, 0))
F2 = ((1, 2, 0), (0, 1, 0))
R = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 0), (2, 2)]
RIX = {s: i for i, s in enumerate(R)}
PIJ = [Fraction(12, 35), Fraction(8, 35), Fraction(6, 35), Fraction(4, 35), Fraction(2, 35), Fraction(3, 35)]
PICOL = [Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)]
RHO = [Fraction(2, 7), Fraction(1, 7), Fraction(1, 14)]

def prefix_scan(labels, mul):
    pref = labels.copy()
    step = 1
    while step < len(pref):
        nxt = pref.copy()
        nxt[step:] = mul[pref[:-step], pref[step:]]
        pref, step = (nxt, 2 * step)
    return pref

def run(K, period=None, *, tail_data=None, parameters=None):
    if tail_data is None:
        if period is None:
            period = {6: 545746, 8: 13485010}[K]
        word, pre = make_tail(K, period)
    else:
        word, pre = tail_data
        if not period == len(word):
            raise ValueError('Failed mathematical obligation: period == len(word)')
    w = word.tolist()
    P = len(w)
    l1, l2 = (0, 0)
    for b in w:
        l1, l2 = (F1[b][l1], F2[b][l2])
    start = (l1, l2)
    sidx = np.empty(P, dtype=np.uint8)
    q1a = np.empty(P, dtype=np.uint8)
    q2a = np.empty(P, dtype=np.uint8)
    q1 = q2 = 0
    for i, b in enumerate(w):
        sidx[i] = RIX[l1, l2]
        q1a[i] = q1
        q2a[i] = q2
        if b == 0:
            q1 = (q1 + (l1 == 2)) % 3
            q2 = (q2 + (l2 == 2)) % 3
        l1, l2 = (F1[b][l1], F2[b][l2])
    if not (l1, l2) == start:
        raise ValueError('Failed mathematical obligation: (l1, l2) == start')
    tw1, tw2 = (q1, q2)
    c = 0
    for i in range(P - 1, -1, -1):
        c = F2[w[i]][c]
    col = np.empty(P, dtype=np.uint8)
    c0 = c
    for i in range(P - 1, -1, -1):
        col[i] = c
        c = F2[w[i]][c]
    if not c == c0:
        raise ValueError('Failed mathematical obligation: c == c0')
    t = 0
    for _ in range(2):
        tt = np.empty(P, dtype=np.uint8)
        for i in range(P - 1, -1, -1):
            nxt = w[(i + 1) % P]
            t = 0 if nxt == 1 else (t + 1) % 3
            tt[i] = t
    tcls = tt
    gs, gi = gen_group([(1, 0, 2), (1, 2, 0)])
    gm = np.array([[gi[compose(x, y)] for y in gs] for x in gs], dtype=np.uint8)
    gp = prefix_scan(np.array([gi[1, 0, 2], gi[1, 2, 0]], dtype=np.uint8)[word], gm)
    total_g = int(gp[-1])
    order, st = (1, total_g)
    while st:
        order, st = (order + 1, int(gm[st, total_g]))
    before_g = np.empty(P, dtype=np.uint8)
    before_g[0], before_g[1:] = (0, gp[:-1])
    del gp
    cycles = lcm(order, 3 // gcd(3, tw1), 3 // gcd(3, tw2))
    c12 = np.zeros(1944, dtype=np.int64)
    c21 = np.zeros(1944, dtype=np.int64)
    supp = np.zeros(54, dtype=np.int64)
    g0 = a0 = b0 = 0
    wd = word.astype(np.int64)
    for _ in range(cycles):
        base = (gm[g0, before_g].astype(np.int64) * 3 + (a0 + q1a) % 3) * 3 + (b0 + q2a) % 3
        supp += np.bincount(base, minlength=54)
        head = (base * 6 + sidx) * 2 + wd
        c12 += np.bincount(head * 3 + col, minlength=1944)
        c21 += np.bincount(head * 3 + tcls, minlength=1944)
        g0, a0, b0 = (int(gm[g0, total_g]), (a0 + tw1) % 3, (b0 + tw2) % 3)
    if not g0 == a0 == b0 == 0:
        raise ValueError('Failed mathematical obligation: g0 == a0 == b0 == 0')
    total = P * cycles
    k, m = (2 * K + 1, 3 * K + 2) if parameters is None else parameters
    if parameters is None and K in (6, 8):
        lo, hi = (Fraction(5151, 250), Fraction(5152, 250)) if K == 6 else (Fraction(26944, 1000), Fraction(26945, 1000))
    else:
        lower_numerator = (3 ** (k * 10000)).bit_length() - 1
        lo, hi = (Fraction(lower_numerator, 10000), Fraction(lower_numerator + 1, 10000))
    if not (3 ** (k * lo.denominator) > 2 ** lo.numerator and 3 ** (k * hi.denominator) < 2 ** hi.numerator):
        raise ValueError('Failed mathematical obligation: 3 ** (k * lo.denominator) > 2 ** lo.numerator and 3 ** (k * hi.denominator) < 2 ** hi.numerator')

    def dec(code):
        last = code % 3
        code //= 3
        b = code % 2
        code //= 2
        s = code % 6
        code //= 6
        q2 = code % 3
        code //= 3
        q1 = code % 3
        g = code // 3
        return (g, q1, q2, s, b, last)
    out = {'K': K, 'period': P, 'preperiod': pre, 'phase_twists': [tw1, tw2], 'ordinary_order': order, 'ones': k, 'parity_length': m, 'log_lower': str(lo), 'log_upper': str(hi), 'cycles': cycles, 'joint_period': total, 'joint_group_support': int((supp > 0).sum()), 'support_min_freq': str(Fraction(int(supp.min()), total))}
    for name, counts, rate_of in (('1to2', c12, lambda d: PIJ[d[3]] * PICOL[d[5]] / 108), ('2to1', c21, lambda d: PIJ[d[3]] * RHO[d[5]] / 54)):
        rates = [rate_of(dec(x)) for x in range(1944)]
        if not sum(rates) == 1:
            raise ValueError('Failed mathematical obligation: sum(rates) == 1')
        margins = [lo * a - m * Fraction(int(n), total) for a, n in zip(rates, counts)]
        worst = min(range(1944), key=margins.__getitem__)
        ratio = max((Fraction(int(n), total) / a for a, n in zip(rates, counts)))
        out[name] = {'positive': sum((x > 0 for x in margins)), 'worst_decoration': list(dec(worst)), 'worst_count': int(counts[worst]), 'worst_rate': str(rates[worst]), 'worst_lower_margin': str(margins[worst]), 'worst_upper_margin': str(hi * rates[worst] - m * Fraction(int(counts[worst]), total)), 'max_freq_over_rate': float(ratio), 'allowed_ratio': float(lo / m), 'nonpositive_count': sum((x <= 0 for x in margins))}
        out[name + '_counts'] = counts.tolist()
    return out
if __name__ == '__main__':
    res = [run(int(K)) for K in sys.argv[1:]]
    print(json.dumps([{k: v for k, v in r.items() if not k.endswith('_counts')} for r in res], indent=1))
    (Path(__file__).resolve().parents[1] / 'output').joinpath('joint_bracket_out.json').write_text(json.dumps(res, indent=1))
