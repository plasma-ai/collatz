"""Larger first test of the passed common-source polynomial module.

All 2^n row masks are retained. Coefficient positivity is a stronger
nonvanishing test than positivity only after translation to the residue.
The ambient exact-divisor lattice index diagnoses how much information
the word-derived module retains beyond an arbitrary source congruence.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import itertools
import json
import math
import sys
import random
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
import adapted_operators as ops
from polynomial_module import inspect, normalize
for A in ([[1, 2], [3, 4]], [[4, 5, 7], [3, 8, 9], [9, 10, 11]]):
    require(ops.det(A) == int(fmpz_mat(A).det()), 'module_scale: ops.det(A) == int(fmpz_mat(A).det())')
ops.det = lambda A: int(fmpz_mat(A).det())

def v2(x):
    require(x, 'module_scale: x')
    return (x & -x).bit_length() - 1

def schedules():
    rng = random.Random(217)
    rd = [4]
    for _ in range(50):
        rd.append(rd[-1] + 2 * rng.randrange(2))
    return {'thue_morse': [4 + j + j.bit_count() % 2 for j in range(51)], 'irrational_mechanical': [4 + j + math.isqrt(2 * (j + 1) ** 2) - math.isqrt(2 * j * j) - 1 for j in range(51)], 'slow_sqrt': [4 + math.isqrt(j) for j in range(51)], 'random_increments_0_2': rd}

def run(name, runs, n, base=3, toll=1, actual_M=None):
    labels = [(runs[j + 1] - 4 - j - 1) % 2 for j in range(len(runs) - 1)]
    rows = []
    for target in itertools.product((0, 1), repeat=n):
        p = ops.certificate(runs, n, labels, target, base, toll)
        if not p.get('identically_zero'):
            rows.append(p)
    orig = ops.certificate(runs, n, labels, None, base, toll)
    if not orig.get('identically_zero'):
        rows.append(orig)
    if not rows:
        return dict(summary=dict(schedule=name, n=n, generators=0, all_zero=True), runs=runs[:2 * n])
    r = int(rows[0]['source_residue'])
    K = rows[0]['K']
    require(all((int(p['source_residue']) == r and p['K'] == K for p in rows)), "module_scale: all((int(p['source_residue']) == r and p['K'] == K for p in rows))")
    V = max((p['nu'] for p in rows))
    generators = []
    for p in rows:
        co = list(map(int, p['coefficients'])) + [0] * (n - p['degree'])
        generators.append([x << V - p['nu'] for x in co])
    H = fmpz_mat(generators).hnf()
    B = [[int(H[i, j]) for j in range(n + 1)] for i in range(H.nrows())]
    B = [b for b in B if any(b)]
    rank = len(B)
    index = None
    if rank == n + 1:
        determinant = abs(int(fmpz_mat(B).det()))
        expected = sum((max(0, V - K * j - v2(math.factorial(j))) for j in range(n + 1)))
        require(v2(determinant) >= expected, 'module_scale: v2(determinant) >= expected')
        index = dict(ambient_log2_determinant=expected, index_2_valuation=v2(determinant) - expected, index_odd_part_bits=(determinant >> v2(determinant)).bit_length())
    BM = fmpz_mat(B)
    L, U = BM.lll(transform=True)
    require(L == U * BM, 'module_scale: L == U * BM')
    basis = [[int(L[i, j]) for j in range(n + 1)] for i in range(rank)]
    candidates = basis[:]
    for i, j in itertools.combinations(range(rank), 2):
        for sign in (-1, 1):
            candidates.append([x + sign * y for x, y in zip(basis[i], basis[j])])
    seen = set()
    tested = []
    for c in candidates:
        p = normalize(c[:])
        if p and p not in seen:
            seen.add(p)
            tested.append(inspect(p, r, K))
    good = [p for p in tested if p['nonzero_positive_class']]
    actual_roots = actual_nonzero = None
    if actual_M is not None:
        require((actual_M - r) % (1 << K) == 0, 'module_scale: (actual_M - r) % (1 << K) == 0')
        actual_roots = actual_nonzero = 0
        for p in tested:
            z = ops.value(list(map(int, p['coefficients'])), actual_M)
            if z:
                require(z % (1 << p['nu']) == 0, "module_scale: z % (1 << p['nu']) == 0")
                require(1 << p['nu'] <= int(p['H']) * actual_M ** p['degree'], "module_scale: 1 << p['nu'] <= int(p['H']) * actual_M ** p['degree']")
                actual_nonzero += 1
            else:
                require(not p['nonzero_positive_class'], "module_scale: not p['nonzero_positive_class']")
                actual_roots += 1
    positive = [p for p in good if len({1 if int(x) > 0 else -1 for x in p['coefficients'] if int(x)}) == 1]
    best = max(good, key=lambda p: p['margin_per_degree']) if good else None
    best_positive = max(positive, key=lambda p: p['margin_per_degree']) if positive else None
    summary = dict(schedule=name, n=n, source_modulus_bits=K, least_source_bits=r.bit_length(), generators=len(rows), rank=rank, common_valuation=V, original_margin=orig.get('margin_per_degree'), best_margin=None if best is None else best['margin_per_degree'], best_positive_margin=None if best_positive is None else best_positive['margin_per_degree'], admissible_roots=sum((p['root_at_least_source'] for p in tested)), actual_M=actual_M, actual_roots=actual_roots, actual_nonzero=actual_nonzero, lattice_index=index)
    return dict(summary=summary, runs=runs[:2 * n], source_residue=str(r), best=best, best_positive=best_positive, candidates=tested, reduced_basis=[[str(x) for x in row] for row in basis])

def main():
    data = []
    for name, runs in schedules().items():
        for n in (8, 10):
            row = run(name, runs, n)
            data.append(row)
            print(row['summary'], flush=True)
            (OUT / 'module_scale.json').write_text(json.dumps(data, indent=1))
if __name__ == '__main__':
    main()
