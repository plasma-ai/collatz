"""Exact block bounds, one-excursion exclusion and source-slack diagnostics."""
import json
import importlib.util
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
MODEL = ROOT / 'wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/util/model.py'
_spec = importlib.util.spec_from_file_location('literal_window_model', MODEL)
_model = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_model)
analyze, least, need, numerator = _model.analyze, _model.least, _model.need, _model.numerator



def ordered_below(values, word, depth):
    classes = []
    for i in range(len(word)):
        w = [word[(i+j) % len(word)] for j in range(depth)]
        classes.append((least(w), 1 << (sum(w)+1)))
    order = sorted(range(len(word)), key=values.__getitem__)
    assigned = [0]*len(word)
    next_value = None
    for i in reversed(order):
        cap = values[i] if next_value is None else min(values[i], next_value-2)
        r, m = classes[i]
        chosen = r+m*((cap-r)//m)
        if chosen < r:
            return None
        assigned[i] = next_value = chosen
    need(all(assigned[a] < assigned[b] for a,b in zip(order,order[1:])),
         'strict ordered assignment')
    return assigned, classes


def slack_test():
    word = [1]*7+[2]*10
    data = analyze(word)
    y = data['y']
    need(min(y) > 1 and len(set(y)) == len(y), 'simple positive rational cycle')
    p, classes = ordered_below(y, word, 1)
    q = [(v-a)/a for v,a in zip(y,p)]
    defects = [(1 << word[i])*p[(i+1)%len(p)]-3*p[i]-1 for i in range(len(p))]
    increases = []
    for i, defect in enumerate(defects):
        j = (i+1)%len(p)
        need(defect % classes[i][1] == 0, 'integer row defect')
        need(q[j]-q[i] == (-q[i]-(1+q[i])*defect)/(3*p[i]+1+defect),
             'relative slack identity')
        if q[j] > q[i]:
            increases.append(i)
            need(defect < 0, 'slack increase needs a negative row defect')
    need(increases, 'nontrivial cyclic slack resets')
    need(data['t'] == 9 and len(data['bad']) == 15
         and max(data['exposures']) < 1, 'toy diagnostic is flat and fails adaptive windows')
    need(p[4] == 251 and p[5] == 375 and defects[4] == -4,
         'reported depth-one reset')
    return dict(word=word, denominator=data['D'], numerators=[int(v*data['D']) for v in y],
                selected=p, defects=defects, slack_increases=increases,
                H=str(data['H']), adaptive_depth=data['t'],
                adaptive_failures=data['bad'], records=data['records'],
                adaptive_exposure=[str(x) for x in data['exposures']])


def single_dip_test():
    data = json.loads((ROOT / 'wiki/theory/g0_cycles/L10323_literal_window_cost/evidence/assets/blocks.json').read_text())
    p, q = data['prefix'], data['suffix']
    anchor = data['anchor']
    need(least(p[:38]) == anchor, 'fixed-prefix depth-38 source')
    u = F(3**len(p), 1 << sum(p))
    s0 = F(numerator(p),3**len(p))+1/u
    beta_q = F(numerator(q),1 << sum(q))
    cap = s0+beta_q
    need(s0-2/(3*u) > 0, 'positive shift for all nonnegative ascents')
    k_max = (3*cap*2**37)//anchor
    successes = []
    closest = None
    for k in range(len(p)+len(q)+1, k_max+1):
        a_len = k-len(p)-len(q)-1
        e_min = (3**k).bit_length()
        drop = max(1,e_min-sum(p)-a_len-sum(q))
        e_min = sum(p)+a_len+sum(q)+drop
        s = s0-2/(3*F(3,2)**a_len*u)
        c = s+beta_q
        a = F(3**k,1 << e_min)
        x = c/(1-a)-s
        full_word = p+[1]*a_len+[drop]+q
        need(x == F(numerator(full_word),(1 << e_min)-3**k),
             'affine fixed-source formula')
        if closest is None or x > closest[0]:
            closest = (x,k,a_len,drop)
        if x >= anchor:
            successes.append(k)
    need(not successes, 'no one-dip fixed source reaches its anchor at depth 38')
    need(k_max == 545 and 1825 < closest[0] < 1826
         and closest[1:] == (306,124,47), 'reported complete one-dip bound')
    return dict(prefix_length=len(p), suffix_length=len(q),
                minimum_K=len(p)+len(q)+1, maximum_K=k_max,
                cap=str(cap), best=dict(fixed=str(closest[0]), K=closest[1],
                                       ascent=closest[2],drop=closest[3]))


def native_controls():
    rows = []
    for seed,m,c in ((1,3,1),(5,3,-1),(17,3,-1),(13,5,1),
                     (17,5,1),(187,3,5),(217,3,59)):
        seen = set()
        n = seed
        while n not in seen:
            need(len(seen) < 1000, 'native cycle length')
            seen.add(n)
            raw = m*n+c
            e = (raw & -raw).bit_length()-1
            p_next = raw >> e
            need(e > 0 and p_next % 2, 'native exact valuation')
            need((1 << e)*p_next-m*n-c == 0, 'native shared unit row')
            # Perturb one row, with both exact dyadic exponents preserved.
            delta = F(1 << (e+1),(1 << (e+1))+1)
            y, y_next = F(n)+delta, (m*(F(n)+delta)+c)/(1 << e)
            odd_raw = m*y.numerator+c*y.denominator
            need(((odd_raw & -odd_raw).bit_length()-1) == e,
                 'perturbed rational exact valuation')
            q, q_next = delta/n, (y_next-p_next)/p_next
            need(q_next-q == -c*q/(m*n+c), 'native signed slack identity')
            need((q_next < q) == (c > 0), 'positive versus negative forcing')
            n = p_next
        need(n == seed, 'native closure')
        rows.append(dict(seed=seed,multiplier=m,offset=c,rows=len(seen)))
    return rows


def actual_high_segment():
    path = (ROOT / 'wiki/theory/g0_cycles/L10323_literal_window_cost/evidence')
    spec = importlib.util.spec_from_file_location('compressed_certificate', path/'util/certificate.py')
    cert = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cert)
    data = json.loads((path/'assets/blocks.json').read_text())
    bounds = cert.certify(data)
    lo, hi = bounds['fixed']
    for e in data['prefix']:
        lo, hi = (3*lo+1)/(1 << e), (3*hi+1)/(1 << e)
    depth = data['depth']
    modulus = 1 << (depth+1)
    selected, slack = [], []
    for _ in range(data['ascent']-depth+1):
        k_lo, k_hi = (lo+1)//modulus, (hi+1)//modulus
        need(k_lo == k_hi, 'unique certified upper-nearest representative')
        p = modulus*k_lo-1
        need(p > 0 and p <= lo and (p+1) % modulus == 0,
             'high-segment source passes its actual window')
        need(not selected or selected[-1] < p, 'ordered injectivity along high segment')
        selected.append(p)
        slack.append(((lo-p)/p,(hi-p)/p))
        lo, hi = (3*lo+1)/2, (3*hi+1)/2
    resets = []
    for i in range(len(selected)-1):
        r = 2*selected[i+1]-3*selected[i]-1
        need(r % modulus == 0, 'high defect divisibility')
        if r < 0:
            need(r == -modulus, 'unit negative reset size')
            need(slack[i+1][0] > slack[i][1], 'certified strict relative-slack reset')
            need(selected[i] > 4*bounds['height'][1]/3,
                 'reset lies above the adaptive height cutoff')
            resets.append(i)
    need(resets, 'actual adaptive-depth high resets exist')
    need(len(selected) == 83 and len(resets) == 15, 'reported high-segment counts')
    need(selected[resets[0]] == 6361738544184033279
         and selected[resets[0]+1] == 9542607541398142975,
         'reported first adaptive reset')
    return dict(depth=depth, vertices=len(selected), modulus=modulus,
                first_selected=selected[0], reset_positions=resets,
                first_reset_source=selected[resets[0]],
                first_reset_target=selected[resets[0]+1])


def anchored_block_cut():
    path = (ROOT / 'wiki/theory/g0_cycles/L10323_literal_window_cost/evidence')
    spec = importlib.util.spec_from_file_location('compressed_certificate', path/'util/certificate.py')
    cert = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cert)
    data = json.loads((path/'assets/blocks.json').read_text())
    bounds = cert.certify(data)
    n,t = data['anchor'], data['depth']
    p,q = data['prefix'], data['suffix']
    # Prefix values never fall below their positive starting value.
    gain = F(1)
    for e in p:
        gain *= F(3,1 << e)
        need(gain >= 1, 'all prefix gains at least one')
    # Every inverse suffix point stays above its endpoint for endpoints >=n.
    value, gain = n,F(1)
    for e in reversed(q):
        raw = (value << e)-1
        need(raw % 3 == 0, 'inverse integer suffix')
        value = raw//3
        gain *= F(1 << e,3)
        need(value >= n and gain >= 1, 'inverse suffix dominates its endpoint')
    word = p+[1]*data['ascent']+[data['drops'][0]]+q
    a,b = F(3**len(word),1 << sum(word)),F(numerator(word),1 << sum(word))
    need(1 < a < 2 and a*a < 3 and b < 4, 'uniform next-two-dip ceilings')
    need(a*a > 2, 'mixed two-block word is expanding')
    need(F(2*len(word),3)/(1-a*a/4) < 2**36,
         'contracting one- and two-block words have small height')
    need(len(p)+data['ascent'] == 263 and len(word) == 302,
         'two source-word classes through depth 565')
    modulus = 1 << (sum(p[:t])+1)
    need(least(p[:t]) == n and (1 << 38)+4 < n+modulus,
         'two singleton dip sets below the second representative')
    # This bounds the reduced denominator of the particular rational witness.
    lo,hi = bounds['fixed']
    max_q = 1 << 18
    for denominator in range(1,max_q+1):
        lower_integer = -((-lo.numerator*denominator)//lo.denominator)
        upper_integer = (hi.numerator*denominator)//hi.denominator
        need(lower_integer > upper_integer, 'no small denominator in source enclosure')
    need(max_q*a*bounds['height'][0] > 2*modulus,
         'integer clearing violates the unit-height singleton ceiling')
    return dict(modulus=modulus, anchor=n, height_ceiling=1 << 37,
                next_dip_ceiling=(1 << 38)+4, lower_denominator=max_q,
                adaptive_depth_range=[38,565], period_independent=True)
