"""Exhaustive common-isotropic choices in a declared finite lift window.

All maximal subspaces (not just one largest dimension) are retained.
Every lattice index, full coefficient content and exact fixed divisor is
repriced. Real compression uses the declared finite row/pair selector.
"""
from checks import OUT, ASSETS, require
from pathlib import Path
import itertools
import json
import math
import sys
from functools import cmp_to_key
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
from isotropic_compression import rank_rref, pairing, isotropic_lift
from positive_compression import selected, matrix
from charged_compression import price
from module_scale import schedules, v2

def all_subspaces(n):
    spaces = {()}
    for size in range(n):
        for basis in [b for b in spaces if len(b) == size]:
            for v in range(1, 1 << n):
                rr = tuple((w for _, w in rank_rref(list(basis) + [v], n)))
                if len(rr) == size + 1:
                    spaces.add(rr)
    return sorted(spaces, key=lambda b: (-len(b), b))
SPACES = {n: all_subspaces(n) for n in (2, 3, 6)}
require([len(SPACES[n]) for n in (2, 3, 6)] == [5, 16, 2825], 'isotropic_choices: [len(SPACES[n]) for n in (2, 3, 6)] == [5, 16, 2825]')

def in_span(v, basis, n):
    return len(rank_rref(list(basis) + [v], n)) == len(basis)

def all_maximal_lifts(R, Q, t):
    n = R.nrows()
    require(all((int(x) % (1 << t) == 0 for X in (R, Q) for x in X.entries())), 'isotropic_choices: all((int(x) % (1 << t) == 0 for X in (R, Q) for x in X.entries()))')
    forms = [[sum(((int(X[i, j]) >> t & 1) << j for j in range(n))) for i in range(n)] for X in (R, Q)]
    maximal = []
    for basis in SPACES[n]:
        if any((not all((pairing(A, v, w, n) == 0 for A in forms)) for v in basis for w in basis)):
            continue
        if any((all((in_span(v, b, n) for v in basis)) for b in maximal)):
            continue
        maximal.append(basis)
    result = []
    for b in maximal:
        rr = rank_rref(b, n)
        pivots = {p for p, _ in rr}
        rows = [[v >> j & 1 for j in range(n)] for _, v in rr]
        rows += [[2 * int(i == j) for j in range(n)] for i in range(n) if i not in pivots]
        P = fmpz_mat(rows)
        require(abs(int(P.det())) == 1 << n - len(b), 'isotropic_choices: abs(int(P.det())) == 1 << n - len(b)')
        require(all((int(x) % (1 << t + 1) == 0 for X in (R, Q) for x in (P * X * P.transpose()).entries())), 'isotropic_choices: all((int(x) % (1 << t + 1) == 0 for X in (R, Q) for x in (P * X * P.transpose()).entries()))')
        result.append(P)
    return result

def canonical(B):
    H = B.hnf()
    require(abs(int(H.det())) == abs(int(B.det())), 'isotropic_choices: abs(int(H.det())) == abs(int(B.det()))')
    return (tuple((int(x) for x in H.entries())), H)

def compare_prices(p, q):
    """Compare (paid_nu-log2(H))/degree using integers only."""
    dp, dq = (p['degree'], q['degree'])
    power = dq * p['paid_nu'] - dp * q['paid_nu']
    left, right = (int(q['H']) ** dp, int(p['H']) ** dq)
    if power >= 0:
        left <<= power
    else:
        right <<= -power
    return (left > right) - (left < right)

def best_compression(a, b, B, rho, K, V):
    n = B.nrows()
    G = B * (a + b) * B.transpose()
    L, U = G.lll(transform=True, rep='gram', gram='exact')
    require(L == U * G * U.transpose() and abs(int(U.det())) == 1, 'isotropic_choices: L == U * G * U.transpose() and abs(int(U.det())) == 1')
    C = U * B
    rows = [[int(C[i, j]) for j in range(n)] for i in range(n)]
    candidates = [price(a, b, fmpz_mat([row]), rho, K, V) for row in rows]
    for i, j in itertools.combinations(range(n), 2):
        for sign in (-1, 1):
            row = [x + sign * y for x, y in zip(rows[i], rows[j])]
            candidates.append(price(a, b, fmpz_mat([row]), rho, K, V))
        candidates.append(price(a, b, fmpz_mat([rows[i], rows[j]]), rho, K, V))
    return max(candidates, key=cmp_to_key(compare_prices))

def run(name, runs, n, steps, baseline=None):
    data, idx, ok = selected(runs, n)
    require(ok, 'isotropic_choices: ok')
    AA, BB, ss, Vs = data
    a = matrix(AA, ss, idx)
    b = matrix(BB, ss, idx)
    h = 2 * idx[-1]
    K = Vs[h] + 1
    rho = ((1 << Vs[h]) - BB[h]) * pow(AA[h], -1, 1 << K) % (1 << K)
    R, Q = (a * rho + b, a * (1 << K))
    if baseline is None:
        B0 = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
        t0 = min((v2(int(x)) for X in (R, Q) for x in X.entries() if x))
    else:
        B0 = fmpz_mat([[int(x) for x in row] for row in baseline['basis']])
        t0 = baseline['summary']['V']
    if steps is None:
        steps = max(8, K + K // 4 - t0)
    start_key, start = canonical(B0)
    states = {start_key: start}
    counts = []
    greedy = start
    for t in range(t0, t0 + steps):
        nxt = {}
        arcs = 0
        for B in states.values():
            for P in all_maximal_lifts(B * R * B.transpose(), B * Q * B.transpose(), t):
                arcs += 1
                key, C = canonical(P * B)
                nxt[key] = C
        require(len(nxt) < 20000, 'isotropic_choices: len(nxt) < 20000')
        P, _ = isotropic_lift(greedy * R * greedy.transpose(), greedy * Q * greedy.transpose(), greedy * (a + b) * greedy.transpose(), t)
        _, greedy = canonical(P * greedy)
        states = nxt
        counts.append(dict(bit=t + 1, states=len(states), arcs=arcs))
        print(name, n, 'bit', t + 1, 'states', len(states), flush=True)
    V = t0 + steps
    priced = []
    for B in states.values():
        p = best_compression(a, b, B, rho, K, V)
        priced.append(dict(index_bits=v2(abs(int(B.det()))), best=p, basis=[[str(B[i, j]) for j in range(n)] for i in range(n)]))
    greedy_price = best_compression(a, b, greedy, rho, K, V)
    best = max(priced, key=cmp_to_key(lambda x, y: compare_prices(x['best'], y['best'])))
    result = dict(schedule=name, n=n, indices=idx, K=K, rho=str(rho), t0=t0, V=V, fixed_greedy_initial_segment=baseline is not None, counts=counts, final_lattices=len(states), runs=runs[:h + 2], starting_basis=[[str(B0[i, j]) for j in range(n)] for i in range(n)], best=best, greedy=greedy_price, gain=best['best']['margin_per_degree'] - greedy_price['margin_per_degree'], all_prices=priced)
    print('RESULT', name, n, 'lattices', len(states), 'best', best['best']['margin_per_degree'], 'greedy', greedy_price['margin_per_degree'], flush=True)
    return result

def main():
    words = schedules()
    words['ladder'] = [4 + j for j in range(51)]
    out = []
    for n in (2, 3):
        for name in ('ladder', 'thue_morse', 'slow_sqrt'):
            out.append(run(name, words[name], n, None))
            (OUT / 'isotropic_choices.json').write_text(json.dumps(out, indent=1))
    previous = json.loads((ASSETS / 'isotropic_baselines.json').read_text())
    for old in previous:
        name = old['schedule']
        out.append(run(name, words[name], 6, 3, old['results'][0]))
        (OUT / 'isotropic_choices.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
