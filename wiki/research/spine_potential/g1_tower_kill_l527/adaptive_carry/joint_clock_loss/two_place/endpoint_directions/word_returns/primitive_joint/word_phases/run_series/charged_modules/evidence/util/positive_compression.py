"""Source-positive rectangular Gram compression of paid Hankel matrices.

This differs from invertible square changes of basis: one or two rows are
retained from a larger positive matrix. Both coefficient matrices are
positive definite, so every retained full-row-rank compression has a
positive determinant for all M>0. Every row denominator and content is paid.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import itertools
import json
import math
import sys
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
from sparse_positive import arrays
from module_scale import schedules
from polynomial_module import inspect, normalize
from adapted_operators import interpolate
sys.set_int_max_str_digits(0)

def matrix(AA, ss, idx):
    E = ss[2 * idx[-1]]
    return fmpz_mat([[AA[i + j] << E - ss[i + j] for j in idx] for i in idx])

def selected(runs, n):
    data = arrays(runs)
    A, B, ss, V = data
    idx = [0]
    for size in range(2, n + 1):
        for k in range(idx[-1] + 1, (len(ss) + 1) // 2):
            trial = idx + [k]
            if matrix(A, ss, trial).det() > 0 and matrix(B, ss, trial).det() > 0:
                idx = trial
                break
        else:
            return (data, idx, False)
    return (data, idx, True)

def price(a, b, C, rho, K):
    AA = C * a * C.transpose()
    BB = C * b * C.transpose()
    k = C.nrows()
    require(AA.det() > 0 and BB.det() > 0, 'positive_compression: AA.det() > 0 and BB.det() > 0')
    P = interpolate([int((AA * x + BB).det()) for x in range(k + 1)])
    P = normalize(P)
    require(P and all((x > 0 for x in P)), 'positive_compression: P and all((x > 0 for x in P))')
    item = inspect(P, rho, K)
    require(item['nonzero_positive_class'], "positive_compression: item['nonzero_positive_class']")
    item['compressor'] = [[str(C[i, j]) for j in range(C.ncols())] for i in range(k)]
    return item

def run(name, runs, n):
    data, idx, ok = selected(runs, n)
    if not ok:
        return dict(summary=dict(schedule=name, n=n, selection_failed=True, indices=idx))
    AA, BB, ss, V = data
    a = matrix(AA, ss, idx)
    b = matrix(BB, ss, idx)
    h = 2 * idx[-1]
    K = V[h] + 1
    rho = ((1 << V[h]) - BB[h]) * pow(AA[h], -1, 1 << K) % (1 << K)
    G = a + b
    L, U = G.lll(transform=True, rep='gram', gram='exact')
    require(L == U * G * U.transpose() and abs(int(U.det())) == 1, 'positive_compression: L == U * G * U.transpose() and abs(int(U.det())) == 1')
    rows = [[int(U[i, j]) for j in range(n)] for i in range(n)]
    singles = rows[:]
    for i, j in itertools.combinations(range(n), 2):
        for sign in (-1, 1):
            singles.append([x + sign * y for x, y in zip(rows[i], rows[j])])
    candidates = []
    for row in singles:
        candidates.append(price(a, b, fmpz_mat([row]), rho, K))
    for i, j in itertools.combinations(range(n), 2):
        candidates.append(price(a, b, fmpz_mat([rows[i], rows[j]]), rho, K))
    identity = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    original = price(a, b, identity, rho, K)
    best = max(candidates, key=lambda p: p['margin_per_degree'])
    summary = dict(schedule=name, n=n, indices=idx, K=K, original=original['margin_per_degree'], compressed=best['margin_per_degree'], best_degree=best['degree'], candidates=len(candidates))
    print(summary, flush=True)
    return dict(summary=summary, runs=runs[:h + 2], rho=str(rho), best=best, original=original, candidates=candidates, transform=[[str(x) for x in r] for r in rows])

def main():
    output = []
    inputs = schedules()
    inputs['ladder'] = [4 + j for j in range(51)]
    for name in ('ladder', 'thue_morse', 'slow_sqrt'):
        for n in (6, 10):
            output.append(run(name, inputs[name], n))
            (OUT / 'positive_compression.json').write_text(json.dumps(output, indent=1))
if __name__ == '__main__':
    main()
