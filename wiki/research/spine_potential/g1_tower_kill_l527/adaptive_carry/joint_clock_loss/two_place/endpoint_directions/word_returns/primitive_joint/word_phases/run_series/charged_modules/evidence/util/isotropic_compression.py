"""Lift simultaneous binary isotropic subspaces, not the full radical.

At each bit retain a sublattice whose pairings for H(rho) and 2^K A are
even. This can pay fewer than n index bits per extra valuation bit. Real
Gram reduction changes its integer basis only. Every resulting positive
compression is repriced exactly, including the complete coefficient gcd.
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
from charged_compression import price
from module_scale import schedules, v2
sys.set_int_max_str_digits(0)

def rank_rref(vectors, n):
    rows = []
    for v in vectors:
        for p, w in rows:
            if v >> p & 1:
                v ^= w
        if v:
            p = (v & -v).bit_length() - 1
            rows = [(q, w ^ v if w >> p & 1 else w) for q, w in rows]
            rows.append((p, v))
            rows.sort()
    return rows

def pairing(A, v, w, n):
    z = 0
    for i in range(n):
        if v >> i & 1:
            z ^= A[i]
    return (z & w).bit_count() % 2

def isotropic_lift(R, Q, G, t):
    n = G.nrows()
    mod = 1 << t
    require(all((int(x) % mod == 0 for X in (R, Q) for x in X.entries())), 'isotropic_compression: all((int(x) % mod == 0 for X in (R, Q) for x in X.entries()))')
    forms = []
    for X in (R, Q):
        forms.append([sum(((int(X[i, j]) >> t & 1) << j for j in range(n))) for i in range(n)])
    candidates = []
    for v in range(1, 1 << n):
        if all((pairing(A, v, v, n) == 0 for A in forms)):
            weight = sum((int(G[i, j]) for i in range(n) for j in range(n) if v >> i & 1 and v >> j & 1))
            candidates.append((weight, v))
    chosen = []
    for _, v in sorted(candidates):
        if len(rank_rref(chosen + [v], n)) == len(chosen):
            continue
        if all((pairing(A, v, w, n) == 0 for A in forms for w in chosen)):
            chosen.append(v)
    rr = rank_rref(chosen, n)
    pivots = {p for p, _ in rr}
    rows = [[v >> j & 1 for j in range(n)] for _, v in rr]
    rows += [[2 * int(i == j) for j in range(n)] for i in range(n) if i not in pivots]
    P = fmpz_mat(rows)
    require(abs(int(P.det())) == 1 << n - len(rr), 'isotropic_compression: abs(int(P.det())) == 1 << n - len(rr)')
    for X in (R, Q):
        Y = P * X * P.transpose()
        require(all((int(x) % (mod * 2) == 0 for x in Y.entries())), 'isotropic_compression: all((int(x) % (mod * 2) == 0 for x in Y.entries()))')
    return (P, len(rr))

def run(name, runs, n):
    data, idx, ok = selected(runs, n)
    require(ok, 'isotropic_compression: ok')
    AA, BB, ss, Vs = data
    a = matrix(AA, ss, idx)
    b = matrix(BB, ss, idx)
    G = a + b
    h = 2 * idx[-1]
    K = Vs[h] + 1
    E = ss[h]
    rho = ((1 << Vs[h]) - BB[h]) * pow(AA[h], -1, 1 << K) % (1 << K)
    R = a * rho + b
    Q = a * (1 << K)
    B = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    t = min((v2(int(x)) for X in (R, Q) for x in X.entries() if x))
    targets = sorted({max(t, K), max(t, E + K // 4), max(t, K + K // 4)})
    steps = []
    results = []
    while t <= max(targets):
        if t in targets:
            J = B * G * B.transpose()
            L, U = J.lll(transform=True, rep='gram', gram='exact')
            require(L == U * J * U.transpose() and abs(int(U.det())) == 1, 'isotropic_compression: L == U * J * U.transpose() and abs(int(U.det())) == 1')
            B = U * B
            rows = [[int(B[i, j]) for j in range(n)] for i in range(n)]
            candidates = [price(a, b, fmpz_mat([row]), rho, K, t) for row in rows]
            for i, j in itertools.combinations(range(n), 2):
                for sign in (-1, 1):
                    candidates.append(price(a, b, fmpz_mat([[x + sign * y for x, y in zip(rows[i], rows[j])]]), rho, K, t))
                candidates.append(price(a, b, fmpz_mat([rows[i], rows[j]]), rho, K, t))
            best = max(candidates, key=lambda p: p['margin_per_degree'])
            covol = abs(int(B.det()))
            require(covol == 1 << v2(covol), 'isotropic_compression: covol == 1 << v2(covol)')
            volume = t - math.log2(n) - (math.log2(int(G.det())) + 2 * v2(covol)) / n
            summary = dict(schedule=name, n=n, indices=idx, K=K, E=E, V=t, index_bits=v2(covol), minkowski_margin=volume, paid_margin=best['margin_per_degree'], exact_margin=best['exact_margin'], degree=best['degree'])
            print(summary, flush=True)
            results.append(dict(summary=summary, best=best, candidates=candidates, basis=[[str(x) for x in r] for r in rows]))
        if t == max(targets):
            break
        Rb = B * R * B.transpose()
        Qb = B * Q * B.transpose()
        Gb = B * G * B.transpose()
        P, dim = isotropic_lift(Rb, Qb, Gb, t)
        B = P * B
        steps.append(dict(bit=t, dimension=dim, index_cost=n - dim))
        t += 1
        if t % 4 == 0:
            J = B * G * B.transpose()
            L, U = J.lll(transform=True, rep='gram', gram='exact')
            require(L == U * J * U.transpose() and abs(int(U.det())) == 1, 'isotropic_compression: L == U * J * U.transpose() and abs(int(U.det())) == 1')
            B = U * B
    return dict(schedule=name, n=n, runs=runs[:h + 2], rho=str(rho), K=K, steps=steps, results=results)

def main():
    inputs = schedules()
    inputs['ladder'] = [4 + j for j in range(51)]
    output = []
    for name in ('ladder', 'thue_morse', 'slow_sqrt'):
        output.append(run(name, inputs[name], 6))
        (OUT / 'isotropic_compression.json').write_text(json.dumps(output, indent=1))
if __name__ == '__main__':
    main()
