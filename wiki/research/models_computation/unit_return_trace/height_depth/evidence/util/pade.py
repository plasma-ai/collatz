"""First pole tests; floating diagnostics, exact congruence and orbit checks.

No approximant is used as a proof of an analytic continuation or a cycle.
All products go to ignored evidence output. Runs single threaded in a few seconds.
"""
import json
import math
from fractions import Fraction
from pathlib import Path
from checks import require
import numpy as np
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
K = 13
MOD = 3 ** K
points = [Fraction(x) for x in (1, 5, 7, 19, 25, 31, 47, 1025, 1027, 2429, 3077, -1, -5, -7, -17, -91)]
points += [Fraction(19, 5), Fraction(5, 7), Fraction(319, 13)]
shadows = {z: 2 * MOD + z for z in (-1, -5, -7, -17, -91)}
points += [Fraction(z) for z in shadows.values()]
coeffs = {str(z): [1.0] for z in points}
old = [1.0]
mean_errors = []
for k in range(1, K + 1):
    M = 3 ** k
    period = 2 * len(old)
    ys = [0] * period
    y = 1
    for t in range(period):
        ys[t] = y
        y = 2 * y % M
    f = [old[(v - 1) // 3] if v % 3 == 1 else 0.0 for v in ys]
    q = 3.0 ** (-period)
    S = 0.0
    for a in range(period, 0, -1):
        S = (S + f[(period - 1 + a) % period]) / 3.0
    new = [0.0] * M
    for t in range(period - 1, -1, -1):
        new[ys[t]] = 6 * S / (1 - q)
        S = (f[t] * (1 - q) + S) / 3
    for z in points:
        r = z.numerator * pow(z.denominator, -1, M) % M
        coeffs[str(z)].append(new[r])
    mean_errors.append(abs(math.fsum(new) / M - 1))
    old = new

def pade(c, L, M):
    mat = np.array([[c[n - j] if n >= j else 0.0 for j in range(1, M + 1)] for n in range(L + 1, L + M + 1)])
    rhs = -np.array(c[L + 1:L + M + 1])
    cond = float(np.linalg.cond(mat))
    q = np.r_[1.0, np.linalg.solve(mat, rhs)]
    p = np.array([sum((q[j] * c[n - j] for j in range(min(n, M) + 1))) for n in range(L + 1)])
    roots = np.roots(q[::-1])
    zeros = np.roots(p[::-1])
    out = []
    for z in sorted(roots, key=lambda z: abs(z)):
        out.append(dict(real=float(z.real), imag=float(z.imag), nearest_zero=float(min((abs(z - x) for x in zeros)))))
    return dict(degree=[L, M], condition=cond, poles=out)

def orbit_to_one(n):
    start = n
    edges = []
    seen = set()
    while n != 1:
        require(n not in seen, (start, n))
        require(len(edges) < 100000, 'failed check at source line 74')
        seen.add(n)
        t = 3 * n + 1
        a = (t & -t).bit_length() - 1
        nxt = t >> a
        edges.append([n, a, nxt])
        n = nxt
    return edges
results = {}
for z in points:
    key = str(z)
    results[key] = dict(coefficients=coeffs[key], approximants=[pade(coeffs[key], L, M) for L, M in ((4, 4), (5, 5), (6, 6), (6, 7))])
shadow_checks = []
for z, y in shadows.items():
    require(coeffs[str(z)] == coeffs[str(y)], 'failed check at source line 92')
    require(all(((y - z) % 3 ** k == 0 for k in range(K + 1))), 'failed check at source line 93')
    edges = orbit_to_one(y)
    shadow_checks.append(dict(negative=z, positive=y, equal_through=K, exact_forward_edges=edges))
out = dict(scope='Floating Pade diagnostics; exact shadow congruences and integer forward orbits.', max_mean_error=max(mean_errors), points=results, shadow_checks=shadow_checks, predicted_cycle_poles={'-1': 0.5, '-5,-7': (3 / 4) ** 0.5, '-17,-91': (81 / 128) ** (1 / 7), '1': 1.5, '19/5': (9 / 8) ** (1 / 3), '5/7': 1.5, '319/13': (27 / 32) ** (1 / 5)})
(BASE / 'pade.json').write_text(json.dumps(out, indent=2))
for key in ('-1', '-5', '-7', '-17', '-91', '1', '1025', '3077', '319/13'):
    print(key, [(a['degree'], [(round(p['real'], 5), round(p['imag'], 5), round(p['nearest_zero'], 6)) for p in a['poles'] if abs(p['imag']) < 1e-07 and p['real'] > 0]) for a in results[key]['approximants']])
print('Exact congruent positive shadows reach 1:', [(x['negative'], x['positive'], len(x['exact_forward_edges'])) for x in shadow_checks])
