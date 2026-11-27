"""Deterministic lattices checks; see the evidence index for scope."""
from checks import require
import itertools
import json
import math
from pathlib import Path
import random
import time
import flint
from lattice_basis import gamma_lattice, H, lam
OUT = Path(__file__).resolve().parents[1] / 'output' / 'lattices.json'

def rows(s, T, L):
    return [[s[i + r] - s[i] for i in range(T + 1)] for r in range(1, L)]

def sparse_relations(s, T, L):
    C = list(zip(*rows(s, T, L)))
    n = len(C)
    dup = n - len(set(C))
    triples = 0
    four = 0
    lookup = {}
    cset = set(C)
    for i in range(n):
        for j in range(i + 1, n):
            key = tuple((x + y for x, y in zip(C[i], C[j])))
            triples += key in cset or tuple((-x for x in key)) in cset
            for k, l in lookup.get(key, []):
                four += len({i, j, k, l}) == 4
            lookup.setdefault(key, []).append((i, j))
    return dict(duplicate_columns=dup, three_term=triples, four_term=four)

def dual_bound(B, W):
    A = flint.fmpz_mat([[g[i] * W[i] for i in range(len(W))] for g in B])
    G = A * A.transpose()
    dual = G.inv() * flint.fmpq_mat(A)
    den = 1
    for i in range(dual.nrows()):
        for j in range(dual.ncols()):
            den = math.lcm(den, int(dual[i, j].q))
    D = flint.fmpz_mat([[int(dual[i, j] * den) for j in range(dual.ncols())] for i in range(dual.nrows())]).lll()
    ds = [int(D[0, j]) for j in range(D.ncols())]
    for g in B:
        require(sum((ds[j] * g[j] * W[j] for j in range(len(W)))) % den == 0, 'lattices: sum((ds[j] * g[j] * W[j] for j in range(len(W)))) % den == 0')
    ss = sum((d * d for d in ds))
    require(ss > 0 and den > 0, 'lattices: nonzero exact dual certificate')
    require(all(2 * W[i] * 128**i <= 129 * 243**i for i in range(len(W))),
            'lattices: exact rounded-weight comparison')
    return dict(log2_lower=math.log2(den) - math.log2(ss) / 2 - math.log2(64.5), dual_den=str(den), dual_squared_numerator=str(ss))

def pivot_probe(C, rng, trials=50):
    r = len(C)
    n = len(C[0])
    if flint.fmpz_mat(C).rank() != r:
        return None
    best = None
    bestJ = None
    nonzero = 0
    for _ in range(trials):
        J = sorted(rng.sample(range(n), r))
        d = abs(int(flint.fmpz_mat([[row[j] for j in J] for row in C]).det()))
        if d:
            nonzero += 1
            if best is None or d < best:
                best, bestJ = (d, J)
    if best is None:
        return None
    return dict(trials=trials, nonzero=nonzero, min_det=str(best), min_log2_det=math.log2(best), columns=bestJ)

def one(s, L, name, dual=False):
    T = 2 * L
    t0 = time.monotonic()
    C = rows(s, T, L)
    cr = flint.fmpz_mat(C).rank()
    B = gamma_lattice(s, T, L)
    require(len(B) == T + 1 - cr, 'lattices: len(B) == T + 1 - cr')
    require(flint.fmpz_mat(B).rank() == len(B), 'lattices: flint.fmpz_mat(B).rank() == len(B)')
    require(all((all((sum((x * y for x, y in zip(row, g))) == 0 for row in C)) for g in B)), 'lattices: all((all((sum((x * y for x, y in zip(row, g))) == 0 for row in C)) for g in B))')
    D = int(flint.fmpz_mat([[s[i + j] for j in range(L + 1)] for i in range(L + 1)]).det())
    G = flint.fmpz_mat(C) * flint.fmpz_mat(C).transpose()
    detG = int(G.det())
    ans = dict(name=name, L=L, rank=len(B), H_upper_log2=max((math.log2(H(g)) for g in B)), floor_log2=T * math.log2(lam), nonzero_Hankel=D != 0, Hankel_log2=math.log2(abs(D)) if D else None, log2_gram_det=math.log2(detG) if detG else None, min_l1=min((sum(map(abs, g)) for g in B)), max_l1=max((sum(map(abs, g)) for g in B)), sparse=sparse_relations(s, T, L), pivot=pivot_probe(C, random.Random(100 + L)))
    if dual:
        W = [max(1, round(64 * lam ** i)) for i in range(T + 1)]
        ans['dual'] = dual_bound(B, W)
    ans['seconds'] = time.monotonic() - t0
    print(json.dumps({k: v for k, v in ans.items() if k != 'dual'}), flush=True)
    if dual:
        print('dual lower', name, L, ans['dual']['log2_lower'], flush=True)
    return ans

def main():
    rng = random.Random(10895)
    out = []
    for L in (8, 12, 16, 24, 32, 48, 64):
        s = [rng.randrange(2) for _ in range(9 * L + 10)]
        out.append(one(s, L, 'random', dual=L <= 48))
        distinct = {n: len({tuple(s[i:i + n]) for i in range(int(7.5 * n) + 1)}) == int(7.5 * n) + 1 for n in range(L, min(L + 8, (len(s) - 1) * 2 // 17) + 1)}
        out[-1]['finite_distinct_windows'] = distinct
    for L in (12, 24, 40, 64):
        for offset in (-1, 0, 1, 2):
            period = L + offset
            a = [rng.randrange(2) for _ in range(period)]
            s = [a[i % period] for i in range(3 * L + 1)]
            s[3 * L - 1] = 1 - s[3 * L - 1]
            out.append(one(s, L, 'period_%+d_defect' % offset, dual=L <= 40))
    OUT.write_text(json.dumps(out, indent=2) + '\n')
