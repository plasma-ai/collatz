from block_redistribution import need
"""Unbounded normalized-height native controls rejecting every two-level lag.

w = u^4 v, u=(1^(h-1), E), v=(1^(h-1), E+4), B=h+E-1.
h odd, B == 3h mod 4, and 2^(5B+4)>3^(5h).
The only eligible lags are h,2h,3h,4h, with gap 4. All reject at 5.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, log2
import json
OUT = Path(__file__).resolve().parents[1] / 'output'

def check(h, B):
    E = B - h + 1
    need(h % 2 and B % 4 == 3 * h % 4 and (E > 1), 'exact arithmetic check')
    u = (1,) * (h - 1) + (E,)
    w = u * 4 + (1,) * (h - 1) + (E + 4,)
    K, A = (5 * h, 5 * B + 4)
    a, b = (3 ** h, 2 ** B)
    Cu = a - 2 ** h
    C = Cu * sum((a ** (4 - i) * b ** i for i in range(5)))
    D = 2 ** A - 3 ** K
    need(D > 0 and D % 5 == 0 and (D % 25 != 0) and (C % 5 == 0), 'exact arithmetic check')
    d = D // gcd(D, C)
    need(d % 5, 'exact arithmetic check')
    x = C // gcd(D, C)
    X = []
    for e in w:
        X.append(x)
        q, r = divmod(3 * x + d, 2 ** e)
        need(r == 0 and q % 2, 'exact arithmetic check')
        x = q
    need(x == X[0] and len(set(X)) == K, 'exact arithmetic check')
    prefix = [0]
    for e in w * 2:
        prefix.append(prefix[-1] + e)
    eligible = []
    level_counts = {}
    for t in range(1, K):
        events = {0}
        for j in range(h - 1, K, h):
            events.add((j + 1) % K)
            events.add((j + t + 1) % K)
        levels = {prefix[j + K] - prefix[j + K - t] for j in events}
        level_counts[len(levels)] = level_counts.get(len(levels), 0) + 1
        if len(levels) != 2:
            continue
        lo, hi = sorted(levels)
        if hi - lo < 2:
            continue
        need(t % h == 0 and hi - lo == 4 and (pow(2, lo, 5) * pow(3, -t, 5) % 5 == 1), 'exact arithmetic check')
        diffs = [(X[j] - X[(j - t) % K]) % 5 for j in range(K)]
        need(all(diffs), 'exact arithmetic check')
        targets = []
        I = [int(prefix[j + K] - prefix[j + K - t] == hi) for j in range(K)]
        for r in (1, 2, 3):
            aa, cc, L = (2 ** r - 1, 16 - 2 ** r, 15)
            Y = [F(aa * X[j] + cc * X[(j - t) % K], L) if I[j] == 0 else F(2 ** (4 - r) * aa * X[j] + (2 ** (4 - r) - 1) * X[(j - t) % K], L) for j in range(K)]
            f = [w[(j - t) % K] + r * (I[(j + 1) % K] - I[j]) for j in range(K)]
            need(all((fj >= 1 for fj in f)) and sum(f) == A, 'exact arithmetic check')
            need(all((3 * Y[j] + d == 2 ** f[j] * Y[(j + 1) % K] for j in range(K))), 'exact arithmetic check')
            need(all((y.denominator == 5 for y in Y)), 'exact arithmetic check')
            need(min(X) < min(Y) and max(Y) < max(X), 'exact arithmetic check')
            targets.append(dict(r=r, denominator=5))
        eligible.append(dict(t=t, levels=[lo, hi], targets=targets))
    need(len(eligible) == 4, 'exact arithmetic check')
    floor = (3 ** K - 2 ** K) // D
    need(F(min(X), d) > floor, 'exact arithmetic check')
    return dict(h=h, B=B, E=E, K=K, A=A, gcd_counts=gcd(K, A), minimum_over_forcing_floor=min(X) // d, universal_floor=floor, forcing_digits=len(str(d)), eligible=eligible, level_counts=level_counts)
if __name__ == '__main__':
    out = [check(h, B) for h, B in ((3, 5), (11, 17), (1769, 2803))]
    (OUT / 'resonant_family.json').write_text(json.dumps(dict(samples=out), indent=2) + '\n')
