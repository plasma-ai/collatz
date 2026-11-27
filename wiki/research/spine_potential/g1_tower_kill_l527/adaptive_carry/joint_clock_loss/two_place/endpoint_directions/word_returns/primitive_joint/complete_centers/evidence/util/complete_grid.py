"""Complete finite cover below a specified paid price, no center-height cutoff.

The saturation guard is part of the certificate. This is a finite search,
not an assertion about cofinal points of a hypothetical integer orbit.
"""
from __future__ import annotations
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import math
import time
from center_grid import records, hist, convergents, grid, canonical, lg
from common import require
from paths import OUT, WORD_ASSET
HERE = OUT
ASSET = WORD_ASSET

def continuous_penalty(M, m, R):
    candidates = {F(M + 1), F(m + 1) / R}
    if M > 1:
        candidates.add(F(M - 1))
    if m > 1:
        candidates.add(F(m - 1) / R)

    def value(x):
        return (M + 1) * max(F(1), abs(x - M)) * max(F(1), abs(R * x - m)) / x
    return min(((value(x), x) for x in candidates))

@lru_cache(maxsize=None)
def divs(n):
    """Trial division: finite deterministic certificates, no probable primes."""
    original = n
    fac = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            power = 0
            while n % p == 0:
                n //= p
                power += 1
            fac.append((p, power))
        p = 3 if p == 2 else p + 2
    if n > 1:
        fac.append((n, 1))
    ds = [1]
    for p, a in fac:
        ds = [d * p ** z for d in ds for z in range(a + 1)]
    require(math.prod((p ** a for p, a in fac)) == original, 'math.prod((p ** a for p, a in fac)) == original')
    return sorted(ds)

def cover(name, M, m, N, S, bits=2):
    start = time.monotonic()
    threshold = 1 << N - bits
    require(threshold * (m + 1) <= (M + 1) * 3 ** S, 'threshold * (m + 1) <= (M + 1) * 3 ** S')
    stats = dict(cells=0, proper=0, canonical=0, quotient_candidates=0, grid_tuples=0, rational_pairs=0, cheap=0, extra_cheap=0)
    best = None
    kept = []
    if threshold > M + 1:
        for s in range(N):
            for z in range(S):
                stats['cells'] += 1
                for b, r in list(convergents(3 ** (S - z), 1 << N - s))[:-1]:
                    stats['proper'] += 1
                    if b <= 0 or r % 2 == 0 or b % 3 == 0:
                        continue
                    if s and b % 2 == 0 or (z and r % 3 == 0):
                        continue
                    r0, b0 = (r << s, b * 3 ** z)
                    require(math.gcd(r0, b0) == 1, 'math.gcd(r0, b0) == 1')
                    stats['canonical'] += 1
                    Q = (b << N - s) - 3 ** (S - z) * r
                    require(Q != 0 and math.gcd(Q, 6) == 1, 'Q != 0 and math.gcd(Q, 6) == 1')
                    Z, alpha = continuous_penalty(M, m, F(b0, r0))
                    require(Z >= 1, 'Z >= 1')
                    bound = F(threshold - 1, r0 * abs(Q)) / Z
                    cap = bound.numerator // bound.denominator
                    if cap < 1:
                        continue
                    stats['quotient_candidates'] += 1
                    erange, drange = (divs(r0), divs(b0))
                    for e, d in product(erange, drange):
                        f, c = (r0 // e, b0 // d)
                        for t in range(1, cap + 1):
                            if math.gcd(t, e * c) != 1:
                                continue
                            for k in range(1, cap // t + 1):
                                stats['grid_tuples'] += 1
                                if math.gcd(k, f * d * t) != 1:
                                    continue
                                H0 = max(abs(e * k - M * d * t), d * t)
                                Hj = max(abs(c * k - m * f * t), f * t)
                                W = (M + 1) * H0 * Hj * abs(Q)
                                require(F(W, r0 * k * t * abs(Q)) >= Z, 'F(W, r0 * k * t * abs(Q)) >= Z')
                                stats['rational_pairs'] += 1
                                if W >= threshold:
                                    continue
                                q0 = F(e * k - M * d * t, d * t)
                                qj = F(c * k - m * f * t, f * t)
                                check = canonical(M, m, N, S, q0, qj)
                                require(check is not None and check['W'] == W, "check is not None and check['W'] == W")
                                require(check['k'] == k and check['t'] == t, "check['k'] == k and check['t'] == t")
                                require(check['r0'] == r0 and check['b0'] == b0, "check['r0'] == r0 and check['b0'] == b0")
                                stats['cheap'] += 1
                                stats['extra_cheap'] += t > 1
                                witness = dict(check, r=r, b=b, Z=str(Z), alpha=str(alpha), cap=cap)
                                kept.append(witness)
                                if best is None or W < best['W']:
                                    best = witness
    elapsed = time.monotonic() - start
    answer = dict(name=name, M=M, m=m, N=N, S=S, threshold=threshold, exhaustive_below_threshold=True, stats=stats, best=best, witnesses=kept, seconds=elapsed)
    print(name, 'N', N, 'stats', stats, 'best margin', None if best is None else N - lg(best['W']), 'seconds', round(elapsed, 3), flush=True)
    return answer

def main():
    out = []
    selected = {'regular_ramp', 'shallow_burst', 'seed_seven', 'content_27', 'chronology_379', 'prefix_first_4099', 'source_lattice_507'}
    for name, original, es in records():
        if name not in selected:
            continue
        ms, ns, ss = hist(es)
        out.append(cover(name, ms[0], ms[-1], ns[-1], ss[-1]))
        (HERE / 'complete_grid.json').write_text(json.dumps(out, indent=2) + '\n')
    sat = canonical(1, 1, 6, 1, F(0), F(2))
    require(sat['saturated'] and sat['W'] == 28 and sat['cheap'], "sat['saturated'] and sat['W'] == 28 and sat['cheap']")
    (HERE / 'saturation_control.json').write_text(json.dumps(sat, indent=2) + '\n')
