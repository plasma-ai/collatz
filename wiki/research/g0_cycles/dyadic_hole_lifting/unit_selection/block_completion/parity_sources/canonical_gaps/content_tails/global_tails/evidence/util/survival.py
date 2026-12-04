"""Maximum-height amplitude inequalities and exact large deletion losses."""
import json
from collections import defaultdict
from itertools import combinations, product

from gmpy2 import mpq, mpz

from window_probe import OUTPUT, need, unit, val, strip, lg, zero_group
from response import Source


def expansion(src, first, second):
    values, labs_of_terms = [], []
    us = []
    for row in (first, second):
        z = row[2]
        us.append((1 if z > 0 else -1)*unit(-val(z, 2), -val(z, 3)))
    G = first[3][3]*second[3][3]
    for i, (sg, row) in enumerate(zip((1, -1), (first, second))):
        labs, pcs, dd, gg = row[3]
        other = (second, first)[i][3]
        mul = [(1, 0)] if other[3] == 1 else [(1, other[2]), (-1, 0)]
        for t, pieces in zip(labs, pcs):
            for s1, a1 in pieces:
                for s2, a2 in mul:
                    values.append(sg*us[i]*s1*s2*(mpz(1) << (a1+a2))*src.P(t))
                    labs_of_terms.append(t)
    R = sum(values, mpq(0))/G
    actual = sum((sg*u*c*src.P(t) for sg, u, row in zip((1, -1), us, (first, second))
                  for t, c in row[1]), mpq(0))
    need(R == actual, 'literal primitive-divisor unit expansion')
    return values, G, R, us


def optimal_survival(values):
    need(len(values) <= 16, 'declared exhaustive residual domain')
    common = mpz(1)
    import gmpy2 as g
    for v in values:
        common = g.lcm(common, v.denominator)
    zz = [int(v*common) for v in values]
    sums = [0]
    for z in zz:
        sums += [s+z for s in sums]
    total = sum(zz)
    need(total != 0, 'nonalias leading coefficient in optimal-survival test')
    zeros = [m for m, s in enumerate(sums) if m and not s]
    candidates = [m for m, s in enumerate(sums) if s == total and m
                  and not any((m & z) == z for z in zeros)]
    need(candidates, 'a zero-subsum-free residual exists')
    maximum = max(abs(z) for z in zz)
    best = max(candidates, key=lambda m: max(abs(z) for i, z in enumerate(zz) if m >> i & 1))
    theta = mpq(max(abs(z) for i, z in enumerate(zz) if best >> i & 1), maximum)
    return theta, dict(terms=len(values), subsets=len(sums), zero_subsets=len(zeros),
                       zero_free_residuals=len(candidates), optimal_mask=best)


def check_bounds(src, first, second):
    values, G, R, us = expansion(src, first, second)
    peak = 4*src.mc
    ref = mpq(src.n[peak], src.D)/src.P(peak)
    amp = max(abs(z) for z in values)*ref/G
    Bu = max(abs(u*c) for u, row in zip(us, (first, second)) for t, c in row[1])
    labels = [t for row in (first, second) for t, c in row[1]]
    H, J = min(src.h[t] for t in labels), max(src.h[t] for t in labels)
    L = max((mpz(1) << val(row[2], 2))*mpz(3)**val(row[2], 3) for row in (first, second))
    Z = mpq(first[0]-second[0], src.D)
    C = Z-R*ref
    need(amp*16*L >= mpz(1) << J, 'maximum-height absolute amplitude')
    need(amp*32 >= Bu**2*(mpz(1) << H), 'coefficient-dominant height amplitude')
    need((amp/Bu)**2*512*L >= mpz(1) << (J+H), 'combined maximum-height amplitude ratio')
    need(abs(C) <= 384*Bu, 'complete peak constant retained')
    return dict(H=H, J=J, W=J-H, log_A_over_B=lg(amp/Bu), log_peak_constant_over_B=lg(C/Bu))


def main():
    src = Source()
    checked = []
    data = json.loads((OUTPUT/'response.json').read_text())
    profiles = data['retained_profiles'] + [r for f in data['wide_families'] for r in f['nearest']]
    for r in profiles:
        if any(len(r[name]) != 3 for name in ('first', 'second')):
            continue
        first = src.form([t for t, c in r['first']])
        second = src.form([t for t, c in r['second']])
        checked.append(check_bounds(src, first, second))
    losses = []
    low = [t for t in range(src.K) if src.h[t] == 17]
    mid = [t for t in range(src.K) if src.h[t] == 25]
    for w in (31, 61, 127, 251):
        top = next(t for t in range(src.K) if src.h[t] == 17+w)
        groups = defaultdict(list)
        for a, b in product(low, mid):
            row = src.form((a, b, top))
            need(row[3][3] == 1, 'prime width clears no extra divisor')
            if row[2]:
                key = (val(row[2], 2), val(row[2], 3), 1 if row[2] > 0 else -1)
                groups[key].append(row)
        pair = None
        for group in groups.values():
            for a, b in combinations(group, 2):
                if len({t for row in (a, b) for t, c in row[1]}) == 5 and a[0] != b[0]:
                    pair = a, b
                    break
            if pair:
                break
        need(pair is not None, 'two nonalias forms share only the high vertex and actual branch')
        first, second = pair
        values, G, R, us = expansion(src, first, second)
        theta, scan = optimal_survival(values)
        bound = check_bounds(src, first, second)
        response = src.profile(first, second)[0]
        need(us[0] == us[1], 'actual normalizers agree')
        need(first[1] != second[1], 'distinct canonical forms')
        out = dict(width=w, first=first[1], second=second[1], branches=response['branches'],
                   theta=str(theta), loss_bits=-lg(theta), close=response['close'],
                   log_gap=response['log_gap'], response_coins=response['response_coins'],
                   subset_check=scan, amplitude_bounds=bound)
        losses.append(out)
        print(json.dumps(out), flush=True)
    out = dict(amplitude_checks=len(checked), checked=checked, wide_losses=losses)
    (OUTPUT/'survival.json').write_text(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
