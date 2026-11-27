"""Impose binary kernel constraints before positive Gram compression.

Every compressed matrix value is divisible by 2^V on the full source class.
The determinant of a k-row compression therefore keeps kV before the full
coefficient content is removed. The covolume comparison is an independent
Minkowski upper bound for a positive linear certificate, never an LLL claim.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import itertools
import json
import math
import sys
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
from positive_compression import selected, matrix
from adapted_operators import interpolate
from polynomial_module import inspect, normalize
from module_scale import schedules, v2
sys.set_int_max_str_digits(0)

def kernel(a, b, rho, K, V):
    n = a.nrows()
    q = 1 << V
    R = a * rho + b
    D = fmpz_mat([[int(R[i, j]) for j in range(n)] + [int(a[i, j]) << K for j in range(n)] for i in range(n)] + [[q * int(i == j) for j in range(2 * n)] for i in range(2 * n)])
    H, T = D.hnf(transform=True)
    require(H == T * D and abs(int(T.det())) == 1, 'charged_compression: H == T * D and abs(int(T.det())) == 1')
    rows = []
    for i in range(H.nrows()):
        if all((H[i, j] == 0 for j in range(H.ncols()))):
            rows.append([int(T[i, j]) for j in range(n)])
    B = fmpz_mat(rows)
    require(B.nrows() == n and B.det() != 0, 'charged_compression: B.nrows() == n and B.det() != 0')
    for C in (B * R, B * a * (1 << K)):
        require(all((int(x) % q == 0 for x in C.entries())), 'charged_compression: all((int(x) % q == 0 for x in C.entries()))')
    return B

def price(a, b, C, rho, K, V):
    A = C * a * C.transpose()
    B = C * b * C.transpose()
    k = C.nrows()
    require(A.det() > 0 and B.det() > 0, 'charged_compression: A.det() > 0 and B.det() > 0')
    raw = interpolate([int((A * x + B).det()) for x in range(k + 1)])
    g = math.gcd(*raw)
    P = normalize(raw)
    require(P and all((x > 0 for x in P)), 'charged_compression: P and all((x > 0 for x in P))')
    p = inspect(P, rho, K)
    paid = max(0, k * V - v2(g))
    require(p['nu'] >= paid, "charged_compression: p['nu'] >= paid")
    p.update(paid_nu=paid, exact_margin=p['margin_per_degree'], content=str(g), margin_per_degree=(paid - math.log2(int(p['H']))) / k, compressor=[[str(C[i, j]) for j in range(C.ncols())] for i in range(k)])
    return p

def run(name, runs, n):
    data, idx, ok = selected(runs, n)
    require(ok, 'charged_compression: ok')
    AA, BB, ss, Vs = data
    a = matrix(AA, ss, idx)
    b = matrix(BB, ss, idx)
    G = a + b
    h = 2 * idx[-1]
    K = Vs[h] + 1
    E = ss[h]
    rho = ((1 << Vs[h]) - BB[h]) * pow(AA[h], -1, 1 << K) % (1 << K)
    detG = int(G.det())
    require(detG > 0, 'charged_compression: detG > 0')
    raw_det = interpolate([int((a * x + b).det()) for x in range(n + 1)])
    original = inspect(normalize(raw_det), rho, K)
    require(all((x > 0 for x in raw_det)) and sum(raw_det) == detG, 'charged_compression: all((x > 0 for x in raw_det)) and sum(raw_det) == detG')
    results = []
    for V in sorted({E + K // 4, E + K // 2, E + K, E + 2 * K, 2 * E + K}):
        B = kernel(a, b, rho, K, V)
        covol = abs(int(B.det()))
        require(covol == 1 << v2(covol), 'charged_compression: covol == 1 << v2(covol)')
        J = B * G * B.transpose()
        L, U = J.lll(transform=True, rep='gram', gram='exact')
        require(L == U * J * U.transpose() and abs(int(U.det())) == 1, 'charged_compression: L == U * J * U.transpose() and abs(int(U.det())) == 1')
        C = U * B
        rows = [[int(C[i, j]) for j in range(n)] for i in range(n)]
        singles = rows[:]
        for i, j in itertools.combinations(range(n), 2):
            for sign in (-1, 1):
                singles.append([x + sign * y for x, y in zip(rows[i], rows[j])])
        candidates = [price(a, b, fmpz_mat([c]), rho, K, V) for c in singles]
        for i, j in itertools.combinations(range(n), 2):
            candidates.append(price(a, b, fmpz_mat([rows[i], rows[j]]), rho, K, V))
        best = max(candidates, key=lambda p: p['margin_per_degree'])
        predicted = V - math.log2(n) - (math.log2(detG) + 2 * v2(covol)) / n
        require((1 << n * V) * int(original['H']) <= (1 << original['nu']) * detG * covol * covol, "charged_compression: (1 << n * V) * int(original['H']) <= (1 << original['nu']) * detG * covol * covol")
        summary = dict(schedule=name, n=n, indices=idx, K=K, E=E, V=V, kernel_index_bits=v2(covol), minkowski_margin=predicted, original_positive_determinant_margin=original['margin_per_degree'], selected_margin=best['margin_per_degree'], degree=best['degree'])
        print(summary, flush=True)
        results.append(dict(summary=summary, best=best, candidates=candidates, kernel_basis=[[str(B[i, j]) for j in range(n)] for i in range(n)]))
    return dict(schedule=name, runs=runs[:h + 2], n=n, K=K, rho=str(rho), gram_determinant=str(detG), results=results)

def main():
    inputs = schedules()
    inputs['ladder'] = [4 + j for j in range(51)]
    output = []
    for name in ('ladder', 'thue_morse', 'slow_sqrt'):
        output.append(run(name, inputs[name], 6))
        (OUT / 'charged_compression.json').write_text(json.dumps(output, indent=1))
if __name__ == '__main__':
    main()
