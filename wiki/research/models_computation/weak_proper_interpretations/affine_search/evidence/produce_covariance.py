"""Exact convex-order first test for the q=3 quadratic phase class.

Find nonnegative weights on literal edges whose first moments balance and
whose target-minus-source second moment is diagonal nonnegative, positive
in the trailing-ones coordinate. Such a witness kills that Gram row and
hence proper growth credit on the all-ones family.
"""
from pathlib import Path
from fractions import Fraction as Q
import json
import numpy as np
from scipy.optimize import linprog

def require(test, label):
    if not test:
        raise AssertionError(label)
HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
OUT.mkdir(parents=True, exist_ok=True)
q = 3
d = 2 * q + 4
limit = 12288
phi = np.zeros((limit + 1, d), dtype=np.int64)
phi[1, 0] = phi[1, 2] = 1
for n in range(2, limit + 1):
    p = phi[n // 2].copy()
    if n % 2:
        p[3 + q] += 1
    else:
        p[1] += 1
        p[3:3 + q] = np.roll(p[3:3 + q], 1)
        p[4] += p[2]
        p[2] = 0
        p[4 + q:] = np.roll(p[4 + q:], 1)
        p[5 + q] += p[3 + q]
        p[3 + q] = 0
    phi[n] = p
src = np.arange(2, 8193)
dst = np.where(src % 2, (3 * src + 1) // 2, src // 2)
off = [(i, j) for i in range(d) for j in range(i + 1, d)]
eq = np.array([phi[dst, i] * phi[dst, j] - phi[src, i] * phi[src, j] for i, j in off])
di = np.array([phi[dst, i] ** 2 - phi[src, i] ** 2 for i in range(d)])
need = np.zeros(d)
need[3 + q] = 1
fit = linprog(np.ones(len(src)), A_ub=-di.astype(float), b_ub=-need, A_eq=eq.astype(float), b_eq=np.zeros(len(eq)), bounds=(0, None), method='highs')
out = dict(q=q, source_limit=8192, status=int(fit.status), message=fit.message, exact_certificate=None)
if fit.success:
    support = np.flatnonzero(fit.x > 1e-08)
    active = np.flatnonzero(np.abs(di @ fit.x - need) < 1e-07)
    from sympy import Matrix
    mat = np.vstack([eq[:, support], di[active][:, support]])
    rhs = np.r_[np.zeros(len(eq), dtype=np.int64), need[active].astype(np.int64)]
    sol, free = Matrix(mat.tolist()).gauss_jordan_solve(Matrix(rhs.tolist()))
    if not free.rows:
        weights = [Q(str(x)) for x in sol]
        require(min(weights) >= 0, 'min(weights) >= 0')
        moment = [sum((w * int(row[j]) for w, j in zip(weights, support))) for row in di]
        require(min(moment) >= 0 and moment[3 + q] >= 1, 'min(moment) >= 0 and moment[3 + q] >= 1')
        require(all((sum((w * int(row[j]) for w, j in zip(weights, support))) == 0 for row in eq)), 'all((sum((w * int(row[j]) for w, j in zip(weights, support))) == 0 for row in eq))')
        out['exact_certificate'] = dict(edges=[[int(src[j]), int(dst[j])] for j in support], weights=list(map(str, weights)), diagonal=list(map(str, moment)))
    else:
        out['exact_reconstruction'] = 'nonunique support; no certificate claimed'
(OUT / 'phase_covariance_certificate.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out), flush=True)
