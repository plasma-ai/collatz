"""Preserve a word-derived valuation before doing primitive reduction.

Tropical determinant valuations use the exact odd-bank valuations of every
entry, without evaluating the source residue. Odd saturation removes only
denominators that are units at two. The primitive valuation lower bound is
reduced by the complete binary content of the output.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import itertools
import json
import math
import sys
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
import adapted_operators as ops
from module_scale import schedules, v2
from polynomial_module import inspect, normalize
from root_filters import family
sys.set_int_max_str_digits(0)

def tropical(runs, n, labels, target):
    aa, bb, ss, vv = ops.arrays(runs, n)
    dp = {0: 0}
    for i in range(n):
        nxt = {}
        for used, cost in dp.items():
            for j in range(n):
                if used >> j & 1 or (target is not None and labels[i + j] != target[i]):
                    continue
                mask = used | 1 << j
                z = cost + runs[i + j + 1]
                if mask not in nxt or z < nxt[mask]:
                    nxt[mask] = z
        dp = nxt
    if not dp:
        return None
    return sum((ss[i + n - 1] for i in range(n))) + n * (n - runs[0]) + dp[(1 << n) - 1]

def reduction(B, V, rho, K, actual_M, odd_saturation):
    dim = B.ncols()
    rank = B.nrows()
    before = None
    if rank == dim:
        det = abs(int(B.det()))
        t = v2(det)
        before = dict(v2=t, odd_bits=(det >> t).bit_length())
        if odd_saturation:
            require(t >= V, 'structural_module: t >= V')
            extra = [[int(i == j) << t for j in range(dim)] for i in range(dim)]
            H = fmpz_mat([[int(B[i, j]) for j in range(dim)] for i in range(rank)] + extra).hnf()
            b = [[int(H[i, j]) for j in range(dim)] for i in range(H.nrows())]
            B = fmpz_mat([r for r in b if any(r)])
            require(abs(int(B.det())) == 1 << t, 'structural_module: abs(int(B.det())) == 1 << t')
    L, U = B.lll(transform=True)
    require(L == U * B, 'structural_module: L == U * B')
    basis = [[int(L[i, j]) for j in range(dim)] for i in range(rank)]
    raw = basis[:]
    for i, j in itertools.combinations(range(rank), 2):
        for s in (-1, 1):
            raw.append([x + s * y for x, y in zip(basis[i], basis[j])])
    candidates = []
    seen = set()
    for c in raw:
        p = normalize(c[:])
        if p is None or p in seen:
            continue
        seen.add(p)
        g = math.gcd(*c)
        paid = max(0, V - v2(g))
        item = inspect(p, rho, K)
        require(item['nu'] >= paid, "structural_module: item['nu'] >= paid")
        item.update(exact_margin=item['margin_per_degree'], paid_nu=paid, content=str(g), margin_per_degree=(paid - math.log2(int(item['H']))) / max(1, item['degree']))
        if actual_M is not None and ops.value(p, actual_M):
            require(1 << paid <= int(item['H']) * actual_M ** item['degree'], "structural_module: 1 << paid <= int(item['H']) * actual_M ** item['degree']")
        candidates.append(item)
    good = [p for p in candidates if p['nonzero_positive_class'] and p['degree']]
    best = max(good, key=lambda p: p['margin_per_degree']) if good else None
    gcd_family = family(candidates, actual_M)
    return dict(rank=rank, index=before, odd_saturated=odd_saturation, best=best, gcd_family=gcd_family, candidates=candidates, reduced_basis=[[str(x) for x in r] for r in basis])

def run(name, runs, n, actual_M=None):
    labels = [(runs[j + 1] - 4 - j - 1) % 2 for j in range(len(runs) - 1)]
    polys = []
    for target in list(itertools.product((0, 1), repeat=n)) + [None]:
        p = ops.certificate(runs, n, labels, target)
        if p.get('identically_zero'):
            continue
        raw_nu = tropical(runs, n, labels, target)
        require(raw_nu is not None, 'structural_module: raw_nu is not None')
        low = max(0, raw_nu - v2(int(p['content'])))
        require(p['nu'] >= low, "structural_module: p['nu'] >= low")
        p.update(structural_nu=low, raw_lower=raw_nu)
        polys.append(p)
    rho = int(polys[0]['source_residue'])
    K = polys[0]['K']
    cases = []
    for mode in ('exact', 'tropical'):
        key = 'nu' if mode == 'exact' else 'structural_nu'
        V = max((p[key] for p in polys))
        gens = []
        for p in polys:
            co = list(map(int, p['coefficients'])) + [0] * (n - p['degree'])
            gens.append([x << V - p[key] for x in co])
        H = fmpz_mat(gens).hnf()
        b = [[int(H[i, j]) for j in range(n + 1)] for i in range(H.nrows())]
        B = fmpz_mat([r for r in b if any(r)])
        for sat in (False, True):
            case = reduction(B, V, rho, K, actual_M, sat)
            case.update(mode=mode, V=V)
            brief = dict(schedule=name, n=n, K=K, mode=mode, sat=sat, V=V, rank=case['rank'], best=None if case['best'] is None else case['best']['margin_per_degree'], gcd_bound=None if case['gcd_family'] is None else case['gcd_family']['margin'], index=case['index'])
            print(brief, flush=True)
            cases.append(dict(summary=brief, **case))
    return dict(schedule=name, n=n, runs=runs[:2 * n], source_residue=str(rho), K=K, actual_M=actual_M, cases=cases)

def main():
    output = []
    inputs = [(name, schedules()[name], 8, None) for name in ('thue_morse', 'slow_sqrt')]
    x = 7
    runs = []
    for _ in range(24):
        d = v2(x + 1)
        runs.append(d)
        for _ in range(d):
            require(x % 2, 'structural_module: x % 2')
            x = (3 * x + 1) // 2
        require(x % 2 == 0, 'structural_module: x % 2 == 0')
        x //= 2
    inputs.append(('unchanged_seed_seven', runs, 6, 1))
    for args in inputs:
        output.append(run(*args))
        (OUT / 'structural_module.json').write_text(json.dumps(output, indent=1))
if __name__ == '__main__':
    main()
