"""Rigorous fixed-point enclosures of the all-depth arithmetic densities.

Every entry L represents L/2**40 <= h_k <= (L+E)/2**40.
Integer floor convolutions and an explicit geometric tail bound propagate E.
The ordinary-height samples do not define the densities or their recurrence.
"""
from checks import require
from fractions import Fraction
import json
import math
from pathlib import Path

import numpy as np

from density import next_density

BASE = Path(__file__).resolve().parents[1] / "output"
BASE.mkdir(exist_ok=True)
SCALE = 2**40
TERMS = 40
HEIGHTS = (255, 1023, 4095, 16383)
POINTS = (1, 5, 7, 11, 19, 25, 31, 103, 161, 167, 251, 395, 593, 2051, 3053, 3077)


def two_orbit(modulus):
    x = 1
    for _ in range(2 * modulus // 3):
        yield x
        x = 2 * x % modulus
    require(x == 1, 'density_bounds.py: x == 1')


def step(old, error):
    modulus = 3 * len(old)
    orbit = np.fromiter(two_orbit(modulus), dtype=np.int64, count=2*modulus//3)
    f = np.zeros_like(orbit)
    mask = orbit % 3 == 1
    f[mask] = old[(orbit[mask]-1)//3]
    maximum = int(f.max())
    require(9*maximum < 2**63, 'density_bounds.py: 9*maximum < 2**63')
    value = np.zeros_like(orbit)
    # floor nesting loses < sum_{j>=0}3^-j = 3/2 scaled units.
    for a in range(TERMS, 0, -1):
        value = (value + 6*np.roll(f, -a)) // 3
    new = np.zeros(modulus, dtype=np.int64)
    new[orbit] = value
    tail = (3*maximum + 3**TERMS-1)//3**TERMS
    new_error = 3*error + 2 + tail
    return new, new_error


def succ(n):
    y = 3*n+1
    while y % 2 == 0:
        y //= 2
    return y


def main():
    old = np.array([SCALE], dtype=np.int64)
    err = 0
    exact, exact_den = [1], 1
    rows = []
    # Numerical Green-sum tests are separately labelled; density bounds are exact.
    beta = 1001/1000
    exponent = math.log2(3)
    maximum_height = max(HEIGHTS)
    ns = np.arange(maximum_height+1, dtype=np.int64)
    green_lo = np.ones(maximum_height+1)
    green_hi = green_lo.copy()
    beta2 = Fraction(21,20)
    green2_lo = green_lo.copy()
    green2_hi = green_lo.copy()
    exact_green = {n: [Fraction(1), Fraction(1)] for n in POINTS}
    exact_green2 = {n: [Fraction(1), Fraction(1)] for n in POINTS}
    for k in range(1, 16):
        old, err = step(old, err)
        if k <= 7:
            exact, exact_den = next_density(3, 1, exact, exact_den)
            for n in range(len(old)):
                a = int(old[n])
                require(a * exact_den <= len(old) * exact[n] * SCALE, 'density_bounds.py: a * exact_den <= len(old) * exact[n] * SCALE')
                require(len(old) * exact[n] * SCALE <= (a+err) * exact_den, 'density_bounds.py: len(old) * exact[n] * SCALE <= (a+err) * exact_den')
        vals = old[ns % len(old)] / SCALE
        error = err/SCALE
        green_lo += beta**(-k) * vals
        green_hi += beta**(-k) * (vals+error)
        green2_lo += float(beta2**(-k)) * vals
        green2_hi += float(beta2**(-k)) * (vals+error)
        row = dict(k=k, modulus=len(old), scaled_error=err,
                   absolute_error=error, points={}, heights={})
        for n in POINTS:
            v = int(old[n % len(old)])
            row['points'][n] = dict(lower=v/SCALE, upper=(v+err)/SCALE,
                                    scaled_lower=v)
            for discount, dest in ((Fraction(1001,1000), exact_green), (beta2, exact_green2)):
                dest[n][0] += discount**(-k)*Fraction(v,SCALE)
                dest[n][1] += discount**(-k)*Fraction(v+err,SCALE)
        for H in HEIGHTS:
            domain = [n for n in range(11, H+1, 2) if n%3]
            max_n = max(domain, key=lambda n: int(old[n % len(old)]))
            inc_lo = {n: 0.0 for n in domain}
            inc_hi = {n: 0.0 for n in domain}
            for n in domain:
                y = succ(n)
                if y in inc_lo:
                    inc_lo[y] += green_lo[n]/(n+1/3)**exponent
                    inc_hi[y] += green_hi[n]/(n+1/3)**exponent
            drift_lo = {n: green_lo[n]/(n+1/3)**exponent - inc_hi[n] for n in domain}
            drift_hi = {n: green_hi[n]/(n+1/3)**exponent - inc_lo[n] for n in domain}
            bad = [n for n in domain if drift_hi[n] < -1e-10]
            least = min(domain, key=lambda n: drift_lo[n])
            row['heights'][H] = dict(max_density_n=max_n,
                  max_density_lower=int(old[max_n%len(old)])/SCALE,
                  numerical_bad_drift_count=len(bad), numerical_worst_n=least,
                  numerical_worst_drift=[drift_lo[least], drift_hi[least]])
            domain2 = [n for n in domain if n>=1025]
            if domain2:
                incoming = {n:0.0 for n in domain2}
                for n in domain2:
                    y = succ(n)
                    if y in incoming:
                        incoming[y] += green2_lo[n]/(n+1/3)**exponent
                bad2 = [n for n in domain2 if green2_hi[n]/(n+1/3)**exponent-incoming[n] < -1e-10]
                row['heights'][H]['beta_21_20_bad'] = bad2
        row['pair_25_19'] = dict(g25=green_lo[25]/(25+1/3)**exponent,
                                 g19=green_lo[19]/(19+1/3)**exponent)
        rows.append(row)
        print(k, len(old), 'error', error,
              'h103', row['points'][103],
              'bad', [row['heights'][H]['numerical_bad_drift_count'] for H in HEIGHTS], flush=True)
    (BASE/'density_bounds.json').write_text(json.dumps(rows, indent=2))
    witnesses = {}
    # Exact counterexample to the finite K=15 correction: one internal edge
    # already reverses the needed inequality at H=255.
    a,b = 167,251
    require(succ(a)==b, 'density_bounds.py: succ(a)==b')
    ratio = exact_green[a][0]/exact_green[b][1]
    base = Fraction(3*a+1,3*b+1)
    # s=log_2 3 > 15849/10000, and base<1. Small rational rounding keeps
    # the integer-power check modest while retaining a conservative lower bound.
    require(2**15849 < 3**10000, 'density_bounds.py: 2**15849 < 3**10000')
    ratio_lo = Fraction((ratio*10**9).__floor__(),10**9)
    require(ratio_lo**10000 > base**15849, 'density_bounds.py: ratio_lo**10000 > base**15849')
    witnesses['K15_internal_edge'] = dict(edge=[a,b], H=255, K=15,
        ratio_lower=str(ratio_lo), base=str(base), exponent_lower='15849/10000')
    witnesses['green_intervals'] = {str(n):[str(v) for v in pair] for n,pair in exact_green.items()}
    witnesses['beta_21_20_green_intervals'] = {str(n):[str(v) for v in pair] for n,pair in exact_green2.items()}
    (BASE/'green_witness.json').write_text(json.dumps(witnesses,indent=2))


if __name__ == '__main__':
    main()
