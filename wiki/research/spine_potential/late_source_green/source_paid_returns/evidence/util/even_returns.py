"""Exact even-return conjugation and finite fixed-source norm first tests.

Finite norm sums are floating diagnostics; all source prices, paths, return
clocks, and source identities are retained.  Native tails are never killed.
"""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import exp2, log2
from pathlib import Path
import json
import sys
from joint_likelihood import val3
from quarter_renewal import val2, renewal_data, mon, mul
from source_structure import iroot

@lru_cache(None)
def even_return(e):
    if not (e >= 2 and (not e % 2)):
        raise ValueError('Failed mathematical obligation: e >= 2 and (not e % 2)')
    l = val2(e + 2) - 1
    y = 3 ** l * ((e + 2) // 2 ** (l + 1)) - 1
    if not (y >= 2 and y % 2 == 0):
        raise ValueError('Failed mathematical obligation: y >= 2 and y % 2 == 0')
    return (y, l + 1, l)

def band(H, G=128):
    mass = 0.0
    unweighted_mass = 0.0
    norms = [0.0] * (G + 1)
    unweighted = [0.0] * (G + 1)
    for e in range(2 ** H, 2 ** (H + 1), 2):
        if not e:
            continue
        v = val3(e + 1)
        source = exp2(1.75 * v * log2(1.5) - 1.25 * log2(e + 1))
        source0 = exp2(1.75 * v * log2(1.5) - 1.5 * log2(e + 1))
        mass += source
        unweighted_mass += source0
        x = e
        O = K = 0
        norms[0] += source
        unweighted[0] += source0
        for g in range(1, G + 1):
            x, k, o = even_return(x)
            K += k
            O += o
            tilt = 0.25 * (O * log2(3) - K + log2(x + 1) - log2(e + 1))
            norms[g] += source * exp2(tilt)
            unweighted[g] += source0 * exp2(0.25 * (O * log2(3) - K))
    ratios = [n / mass for n in norms]
    rho = F(31, 32)
    scaled = [ratios[g] / float(rho) ** g for g in range(G + 1)]
    return dict(H=H, G=G, initial_weighted_mass=mass, initial_unweighted_mass=unweighted_mass, unweighted_norms_over_initial=[n / unweighted_mass for n in unweighted], norms_over_initial=ratios, max_scaled=max(scaled), max_scaled_age=scaled.index(max(scaled)))

def exact_checks():
    count = 0
    for m in range(1, 8193):
        if (m + 1) % 3 == 0:
            continue
        f, r, v, n = renewal_data(m)
        E = 3 ** r * ((m + 1) // 2 ** r) - 1
        rf = val2(f + 1)
        Ef = 3 ** rf * ((f + 1) // 2 ** rf) - 1
        y, k, o = even_return(E)
        if not (y, o, k) == (Ef, rf - v, 1 + rf - v):
            raise ValueError('Failed mathematical obligation: (y, o, k) == (Ef, rf - v, 1 + rf - v)')
        d = mon(-(r + 1 - v), r - v)
        if not mul(d, mon(-(rf - r), rf - r)) == mon(-k, o):
            raise ValueError('Failed mathematical obligation: mul(d, mon(-(rf - r), rf - r)) == mon(-k, o)')
        if not F(3, 2) ** (7 * r) / F(E + 1) ** 6 == F(3, 2) ** r / F(m + 1) ** 6:
            raise ValueError('Failed mathematical obligation: F(3, 2) ** (7 * r) / F(E + 1) ** 6 == F(3, 2) ** r / F(m + 1) ** 6')
        count += 1
    direct = {}
    for e in range(2, 8193, 2):
        y, _, _ = even_return(e)
        if y <= 2048:
            direct.setdefault(y, set()).add(e)
    for y in range(2, 2049, 2):
        r = val3(y + 1)
        parents = [2 ** (l + 1) * ((y + 1) // 3 ** l) - 2 for l in range(r + 1)]
        if not all((even_return(e) == (y, l + 1, l) for l, e in enumerate(parents))):
            raise ValueError('Failed mathematical obligation: all((even_return(e) == (y, l + 1, l) for l, e in enumerate(parents)))')
        if not direct.get(y, set()) == {e for e in parents if e <= 8192}:
            raise ValueError('Failed mathematical obligation: direct.get(y, set()) == {e for e in parents if e <= 8192}')
    failures = []
    for n in (1, 3, 5, 9, 17, 33, 65, 129):
        source = 3 ** n - 1
        target = (3 ** (n + 1) - 1) // 4
        if not even_return(source) == (target, 2, 1):
            raise ValueError('Failed mathematical obligation: even_return(source) == (target, 2, 1)')
        if not (val3(source + 1) == n and val3(target + 1) == 1):
            raise ValueError('Failed mathematical obligation: val3(source + 1) == n and val3(target + 1) == 1')
        ratio4 = F(3, 4) ** 7 * F(3, 2) ** (7 * (n - 1)) * (1 + F(1, 3 ** n)) ** 6
        failures.append(dict(n=n, source=str(source), target=str(target), ratio_fourth_power=str(ratio4)))
    crt = []
    for H in (4, 8, 12):
        counts = Counter(((val3(e + 1), val2(e + 2) - 1) for e in range(2 ** H, 2 ** (H + 1), 2)))
        for (v, l), n in counts.items():
            if not n <= 2 ** H // (3 ** v * 2 ** (l + 1)) + 1:
                raise ValueError('Failed mathematical obligation: n <= 2 ** H // (3 ** v * 2 ** (l + 1)) + 1')
        crt.append(dict(H=H, cells=len(counts), sources=sum(counts.values())))
    if not (3 ** 5 < 2 ** 8 and 2 * F(8, 5) ** 2 + F(8, 5) < 7):
        raise ValueError('Failed mathematical obligation: 3 ** 5 < 2 ** 8 and 2 * F(8, 5) ** 2 + F(8, 5) < 7')
    return dict(conjugations=count, predecessor_targets=1024, crt_counts=crt, power_profile_failure=failures)

def native(e, a, b, G=128):
    x = e
    O = K = 0
    rows = []
    for g in range(1, G + 1):
        if not x % 2 == 0:
            raise ValueError('Failed mathematical obligation: x % 2 == 0')
        x //= 2
        K += 1
        while x % 2:
            x = (a * x + b) // 2
            K += 1
            O += 1
        n = 0.25 * (O * log2(a) - K + log2(x + 1) - log2(e + 1))
        rows.append(dict(g=g, K=K, O=O, endpoint=str(x), norm_log2=n))
    return dict(e=e, a=a, b=b, trace=rows)

def fourth_bounds(q, B=160):
    r = iroot((q.numerator << 4 * B) // q.denominator, 4)
    lo, hi = (F(r, 2 ** B), F(r + 1, 2 ** B))
    if not lo ** 4 <= q < hi ** 4:
        raise ValueError('Failed mathematical obligation: lo ** 4 <= q < hi ** 4')
    return (lo, hi)

def exact_band_witness(H=7, G=11):
    nl = nh = dl = dh = F(0)
    for e in range(2 ** H, 2 ** (H + 1), 2):
        v = val3(e + 1)
        sl, sh = fourth_bounds(F(3, 2) ** (7 * v) / F(e + 1) ** 5)
        dl += sl
        dh += sh
        x = e
        O = K = 0
        for _ in range(G):
            x, k, o = even_return(x)
            K += k
            O += o
        tl, th = fourth_bounds(F(3, 2) ** (7 * v) * F(3 ** O, 2 ** K) * F(x + 1, (e + 1) ** 6))
        nl += tl
        nh += th
    lower = nl / dh * F(32, 31) ** G
    upper = nh / dl * F(32, 31) ** G
    if not lower > 2:
        raise ValueError('Failed mathematical obligation: lower > 2')
    return dict(H=H, G=G, scaled_lower=str(lower), scaled_upper=str(upper), lower_float=float(lower), upper_float=float(upper))

def distinct_return(z, cap=4096):
    r = val2(z + 1)
    e = 3 ** r * ((z + 1) // 2 ** r) - 1
    if not (e >= 2 and e % 2 == 0):
        raise ValueError('Failed mathematical obligation: e >= 2 and e % 2 == 0')
    x = e
    seen = set()
    prod = F(1)
    K = O = 0
    slow = F(0)
    checks = []
    while x not in seen and len(seen) < cap:
        g = len(seen)
        seen.add(x)
        lam = F(3 ** O, 2 ** K)
        if not lam == F(x + 1, e + 1) / prod:
            raise ValueError('Failed mathematical obligation: lam == F(x + 1, e + 1) / prod')
        if not prod ** 2 <= g + 1:
            raise ValueError('Failed mathematical obligation: prod ** 2 <= g + 1')
        lo, _ = fourth_bounds(lam * (x + 1))
        slow += lo
        prod *= F(x + 2, x + 1)
        x, k, o = even_return(x)
        K += k
        O += o
        G = len(seen)
        if G in (1, 8, 32, 128, 512) or x in seen:
            if not slow ** 8 >= F(2 ** 12 * G ** 11, 3 ** 8 * (e + 1) ** 2):
                raise ValueError('Failed mathematical obligation: slow ** 8 >= F(2 ** 12 * G ** 11, 3 ** 8 * (e + 1) ** 2)')
            checks.append(G)
    return dict(z=str(z), first_even=str(e), prefix_odds=r, distinct_returns=len(seen), ended_at_repeat=x in seen, coercivity_checks=checks)

def main():
    out = {'exact': exact_checks(), 'rho': '31/32', 'bands': []}
    print('conjugation and exact inverse guards PASS', flush=True)
    for H in range(1, int(sys.argv[2]) + 1):
        row = band(H)
        out['bands'].append(row)
        print('H', H, 'max scaled', row['max_scaled'], 'at', row['max_scaled_age'], flush=True)
    out['native'] = [native(10, 3, -1), native(208, 5, 1)]
    mw = sum((r['initial_weighted_mass'] for r in out['bands']))
    mu = sum((r['initial_unweighted_mass'] for r in out['bands']))
    weighted = [sum((r['initial_weighted_mass'] * r['norms_over_initial'][g] for r in out['bands'])) / mw for g in range(129)]
    unweighted = [sum((r['initial_unweighted_mass'] * r['unweighted_norms_over_initial'][g] for r in out['bands'])) / mu for g in range(129)]
    out['truncated_source_pairing'] = dict(maximum_source=2 ** (int(sys.argv[2]) + 1) - 2, initial_weighted_mass=mw, initial_unweighted_mass=mu, weighted_over_initial=weighted, unweighted_over_initial=unweighted, max_weighted=max(weighted), max_unweighted=max(unweighted))
    out['unit_constant_counterexample'] = exact_band_witness()
    panel = [13, 20, 27, 31, 81809, 63728127]
    panel.extend((2 ** (H + 1) - 1 for H in (4, 8, 12, 20, 40, 80, 160, 320)))
    out['distinct_return_coercivity'] = [distinct_return(z) for z in panel]
    if not F(9, 8) > 1:
        raise ValueError('Failed mathematical obligation: F(9, 8) > 1')
    if not F(125, 128) > F(31, 32) ** 16:
        raise ValueError('Failed mathematical obligation: F(125, 128) > F(31, 32) ** 16')
    if not F(3, 4) < F(31, 32) ** 4:
        raise ValueError('Failed mathematical obligation: F(3, 4) < F(31, 32) ** 4')
    if not F(18, 19) > F(31, 32) ** 2:
        raise ValueError('Failed mathematical obligation: F(18, 19) > F(31, 32) ** 2')
    for z in (1, 3, 5):
        x = z
        for _ in range(8):
            if x == 1:
                break
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        if not x == 1:
            raise ValueError('Failed mathematical obligation: x == 1')
    Path(sys.argv[1]).write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    main()
