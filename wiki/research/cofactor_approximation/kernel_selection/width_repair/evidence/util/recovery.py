"""Finite recovery test after recurrence-free annihilator extraction.

The extra affine recurrence equations are explicitly imposed in this second
stage; success does not prove that a persistent quotient supplies them.
"""
import json
import math
from fractions import Fraction as F
from pathlib import Path
import flint
from width_tools import kernel, matrix
ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / 'assets/width_fixtures.json').read_text())

def recover(eps, m, d, z):
    M = [list(map(int, r)) for r in matrix(eps, m, d).tolist()]
    hits = []
    delta = [eps[i + 1] - eps[i] for i in range(d)]
    for q in range(2, 8):
        for p in range(q + 1, 2 * q + 2):
            if math.gcd(p, q) > 1:
                continue
            DM = [[q * r[i + 1] - p * r[i] for i in range(d)] for r in M]
            Dz = [q * z[i + 1] - p * z[i] for i in range(d)]
            basis = DM + [delta]
            if flint.fmpz_mat(basis + [Dz]).rank() > flint.fmpz_mat(basis).rank():
                continue
            aug = flint.fmpq_mat([[basis[j][i] for j in range(len(basis))] + [Dz[i]] for i in range(d)])
            R, rk = aug.rref()
            if not rk == len(basis):
                raise AssertionError('exact obligation failed')
            sol = [F(str(R[i, len(basis)])) for i in range(rk)]
            mu = sol[-1]
            if not mu:
                continue
            w = [(F(z[i]) - sum((sol[j] * M[j][i] for j in range(m - 1)))) * q / mu for i in range(d + 1)]
            b = [w[i] - eps[i] for i in range(d + 1)]
            if not all((q * b[i + 1] == p * b[i] + (p - q) * eps[i] for i in range(d))):
                raise AssertionError('exact obligation failed')
            hits.append({'p': p, 'q': q, 'b0': str(b[0]), 'ordinary_positive': all((x.denominator == 1 and x > 0 for x in b))})
    return hits
eps = []
b = [1]
for i in range(180):
    e = -4 * b[-1] % 3
    eps.append(e)
    b.append((4 * b[-1] + e) // 3)
rows = []
for row in data['extract']:
    z = row['extracted_vector']
    hits = recover(eps, row['m'], row['d'], z)
    if not hits == [{'p': 4, 'q': 3, 'b0': '1', 'ordinary_positive': True}]:
        raise AssertionError('exact obligation failed')
    out = {'m': row['m'], 'd': row['d'], 'max_uncorrected_defect': max(map(abs, row['defects_4_3'])), 'hits': hits}
    rows.append(out)
    print(json.dumps(out), flush=True)
m, d = (20, 41)
M, K = kernel(eps, m, d)
rho = F(4, 3)
T0 = F(3 ** m, 1) / (3 * rho ** d + 2)
T1 = F(3 ** m, 1) / (3 * rho ** (d + 1) + 2)
g = min(K, key=lambda x: sum(map(abs, x)))
H = sum(map(abs, g))
mult = (T0.numerator - 1) // (T0.denominator * H)
if not T1 <= mult * H < T0:
    raise AssertionError('exact obligation failed')
if not sum((g[i] * (b[i] + eps[i]) for i in range(d + 1))) == 0:
    raise AssertionError('exact obligation failed')
counter = {'m': m, 'd': d, 'base_vector': [[i, x] for i, x in enumerate(g) if x], 'multiplier': mult, 'height': mult * H, 'T_d': str(T0), 'T_next': str(T1)}
print(json.dumps(counter), flush=True)
result = {'finite_recovery': rows, 'decreasing_cutoff_counterexample': counter}
b2 = [106]
eps2 = []
for i in range(100):
    e = -4 * b2[-1] % 3
    eps2.append(e)
    b2.append((4 * b2[-1] + e) // 3)
m, d0, d1 = (20, 41, 60)
M0, K0 = kernel(eps2, m, d0)
g0 = min(K0, key=lambda x: sum(map(abs, x)))
T0 = F(3 ** m, 1) / (108 * rho ** d0 + 2)
T1 = F(3 ** m, 1) / (108 * rho ** d1 + 2)
M1 = matrix(eps2, m, d1)
if not sum(map(abs, g0)) < T0:
    raise AssertionError('exact obligation failed')
if not all((any((M1[j, i] for j in range(m - 1))) for i in range(d1 + 1))):
    raise AssertionError('exact obligation failed')
if not T1 <= 2:
    raise AssertionError('exact obligation failed')
span_counter = {'m': m, 'b0': 106, 'd0': d0, 'd1': d1, 'T0': str(T0), 'T1': str(T1), 'initial_short_vector': [[i, x] for i, x in enumerate(g0) if x], 'initial_height': sum(map(abs, g0)), 'all_final_columns_nonzero': True, 'final_short_span_rank': 0}
result['decreasing_cutoff_span_counterexample'] = span_counter
print(json.dumps(span_counter), flush=True)
(ROOT / 'output/recovery.json').write_text(json.dumps(result, indent=2) + '\n')
