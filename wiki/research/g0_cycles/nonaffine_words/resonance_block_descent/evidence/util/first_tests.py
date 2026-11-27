from block_redistribution import need
"""Exact first tests of the current supplier candidates."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
import sys
TMP = Path(__file__).resolve().parents[1] / 'output'
from corank import factor, C, matrix_mod, rank_mod_p, polygcd_deg

def necklaces(k, a):
    buf = [1] * (k + 1)

    def rec(t, period, used):
        if t > k:
            if used == a and period == k:
                yield tuple(buf[1:])
            return
        lo = buf[t - period]
        hi = a - used - (k - t)
        if lo <= hi:
            buf[t] = lo
            yield from rec(t + 1, period, used + lo)
        for e in range(lo + 1, hi + 1):
            buf[t] = e
            yield from rec(t + 1, t, used + e)
    yield from rec(1, 1, 0)

def orbit(w, d=1, m=3):
    c = lambda v: sum((m ** (len(v) - 1 - j) * 2 ** sum(v[:j]) for j in range(len(v))))
    D = 2 ** sum(w) - m ** len(w)
    X = tuple((F(d * c(w[j:] + w[:j]), D) for j in range(len(w))))
    need(all((m * X[j] + d == 2 ** w[j] * X[(j + 1) % len(w)] for j in range(len(w)))), 'exact arithmetic check')
    return X

def lag_rows(w):
    k = len(w)
    for t in range(1, k):
        B = [sum((w[(j - h) % k] for h in range(1, t + 1))) for j in range(k)]
        lev = sorted(set(B))
        if len(lev) != 2 or lev[1] - lev[0] < 2:
            continue
        lo, hi = lev
        g = hi - lo
        I = [int(b == hi) for b in B]
        for r in range(1, g):
            f = tuple((w[(j - t) % k] + r * (I[(j + 1) % k] - I[j]) for j in range(k)))
            yield dict(t=t, lo=lo, g=g, r=r, N=(2 ** g - 1) // (2 ** gcd(g, r) - 1), f=f)

def first_controls():
    controls = [(11, (1, 1, 2, 2, 1, 1, 3, 3)), (59, (1, 2, 1, 2, 1, 3)), (59, (1, 1, 2, 2, 2, 2)), (209, (1, 1, 3, 1, 2, 1, 3, 2)), (149, (1, 1, 1, 2, 1, 2, 2, 1, 1, 1, 3, 2, 1, 2, 1, 1, 1, 3, 1, 1, 2, 2, 1, 4, 1, 3))]
    out = []
    for d, w in controls:
        k, A = (len(w), sum(w))
        t, R = (k // 2, A // 2)
        h = next((i for i in range(k) if sum((w + w)[i:i + t]) == R))
        v = w[h:] + w[:h]
        Dh, E = (2 ** R - 3 ** t, 2 ** R + 3 ** t)
        cu, cv = (C(v[:t]), C(v[t:]))
        rows = list(lag_rows(v))
        X = orbit(v)
        out.append(dict(d=d, word=v, Dh=Dh, E=E, cu=cu, cv=cv, lower_cancel=(cu + cv) % Dh == 0, upper_cancel=(cu - cv) % E == 0, source_denominator=X[0].denominator, rows=rows, p_integral_E_primes=[p for p in factor(E) if X[0].denominator % p]))
    return out

def ordinary_type_spectral(kmax):
    stats = dict(words=0, incidences=0, high_corank=0, p_gt_k=0, half_root=0, no_period_divisibility=0)
    witnesses = []
    for k in range(2, kmax + 1):
        for a in range((3 ** k).bit_length(), 2 * k):
            D = 2 ** a - 3 ** k
            fac = factor(D)
            for w in necklaces(k, a):
                stats['words'] += 1
                c = C(w)
                for p, s in fac.items():
                    if c % p ** s:
                        continue
                    stats['incidences'] += 1
                    cr = polygcd_deg(w, p)
                    if cr < 2:
                        continue
                    stats['high_corank'] += 1
                    if p <= k:
                        continue
                    stats['p_gt_k'] += 1
                    S = [sum(w[:j]) for j in range(k)]
                    half = k % 2 == 0 and sum((pow(2, S[j], p) * pow(-pow(3, -1, p), j, p) for j in range(k))) % p == 0
                    stats['half_root'] += half
                    stats['no_period_divisibility'] += gcd(k, a) == 1
                    if len(witnesses) < 20:
                        need(k - rank_mod_p(matrix_mod(w, p), p) == cr, 'exact arithmetic check')
                        witnesses.append(dict(w=w, k=k, a=a, D=D, p=p, s=s, corank=cr, half_root=half, rank_divisors=gcd(k, a), C=c, native=D // gcd(D, c)))
        print('spectral through', k, stats, flush=True)
    return dict(stats=stats, witnesses=witnesses)
if __name__ == '__main__':
    control = first_controls()
    print('equal-half controls', json.dumps(control), flush=True)
    spectral = ordinary_type_spectral(12)
    (TMP / 'first_tests.json').write_text(json.dumps(dict(controls=control, spectral=spectral), indent=2) + '\n')
