"""Add new actual-word support to an old compressed winner, then re-lift.

At each prefix the retained compressor and one newly selected Hankel
coordinate span a two- or three-dimensional positive pencil. All maximal
isotropic choices are kept up to an explicit frontier limit. Every fourth
lift bit is priced by the declared exact Gram row/pair selector. The final
coefficient gcd and fixed divisor on the unchanged source class are paid.
This is a finite search, not an exhaustive search of integer compressors.
"""
from checks import OUT, ASSETS, require
from pathlib import Path
from functools import cmp_to_key
import itertools
import json
import math
import sys
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
from isotropic_choices import all_maximal_lifts, canonical, compare_prices
from positive_compression import selected, matrix
from charged_compression import price
from module_scale import schedules, v2
from positive_certificate_ceiling import price_class, check_polynomial
sys.set_int_max_str_digits(0)

def exact_price(a, b, C, rho, K, V):
    p = price(a, b, C, rho, K, V)
    p['structural_paid_nu'] = p['paid_nu']
    p['structural_margin'] = p['margin_per_degree']
    p['paid_nu'] = p['nu']
    p['margin_per_degree'] = p['exact_margin']
    return p

def compress(a, b, B, rho, K, V):
    G = B * (a + b) * B.transpose()
    L, U = G.lll(transform=True, rep='gram', gram='exact')
    require(L == U * G * U.transpose() and abs(int(U.det())) == 1, 'growing_compression: L == U * G * U.transpose() and abs(int(U.det())) == 1')
    C = U * B
    rows = [[int(C[i, j]) for j in range(C.ncols())] for i in range(C.nrows())]
    candidates = [exact_price(a, b, fmpz_mat([r]), rho, K, V) for r in rows]
    for i, j in itertools.combinations(range(len(rows)), 2):
        for sign in (-1, 1):
            row = [x + sign * y for x, y in zip(rows[i], rows[j])]
            candidates.append(exact_price(a, b, fmpz_mat([row]), rho, K, V))
        candidates.append(exact_price(a, b, fmpz_mat([rows[i], rows[j]]), rho, K, V))
    return max(candidates, key=cmp_to_key(compare_prices))

def extend(name, runs, n, oldC):
    data, idx, ok = selected(runs, n)
    require(ok, 'growing_compression: ok')
    AA, BB, ss, Vs = data
    a, b = (matrix(AA, ss, idx), matrix(BB, ss, idx))
    h, E = (2 * idx[-1], ss[2 * idx[-1]])
    K = Vs[h] + 1
    rho = ((1 << Vs[h]) - BB[h]) * pow(AA[h], -1, 1 << K) % (1 << K)
    old = [[int(oldC[i, j]) if j < oldC.ncols() else 0 for j in range(n)] for i in range(oldC.nrows())]
    padded = fmpz_mat(old)
    C0 = fmpz_mat(old + [[int(j == n - 1) for j in range(n)]])
    ac, bc = (C0 * a * C0.transpose(), C0 * b * C0.transpose())
    R, Q = (ac * rho + bc, ac * (1 << K))
    k = C0.nrows()
    t0 = min((v2(int(x)) for X in (R, Q) for x in X.entries() if x))
    target = max(t0 + 16, E + K // 4)
    B0 = fmpz_mat([[int(i == j) for j in range(k)] for i in range(k)])
    key, B0 = canonical(B0)
    states = {key: B0}
    padV = min((v2(int(x)) for X in (padded * (a * rho + b) * padded.transpose(), padded * a * padded.transpose() * (1 << K)) for x in X.entries() if x))
    best = exact_price(a, b, padded, rho, K, padV)
    bestC = padded
    best_origin = dict(kind='padding', V=padV)
    prices, counts = ([], [])
    stopped_at_limit = False
    for t in range(t0, target + 1):
        if t == t0 or t == target or (t - t0) % 4 == 0:
            for B in states.values():
                p = compress(ac, bc, B, rho, K, t)
                D = fmpz_mat([[int(x) for x in row] for row in p['compressor']])
                finalC = D * C0
                verify = exact_price(a, b, finalC, rho, K, t)
                require(verify['coefficients'] == p['coefficients'], "growing_compression: verify['coefficients'] == p['coefficients']")
                require(verify['content'] == p['content'] and verify['nu'] == p['nu'], "growing_compression: verify['content'] == p['content'] and verify['nu'] == p['nu']")
                p['full_compressor'] = [[str(x) for x in row] for row in finalC.tolist()]
                prices.append(dict(V=t, lattice_index_bits=v2(abs(int(B.det()))), price=p))
                if compare_prices(p, best) > 0:
                    best, bestC = (p, finalC)
                    best_origin = dict(kind='new_selection', V=t, lattice_index_bits=v2(abs(int(B.det()))))
        if t == target:
            break
        nxt = {}
        for B in states.values():
            for P in all_maximal_lifts(B * R * B.transpose(), B * Q * B.transpose(), t):
                key, C = canonical(P * B)
                nxt[key] = C
        counts.append((t + 1, len(nxt)))
        if len(nxt) > 512:
            stopped_at_limit = True
            break
        states = nxt
    ceiling = price_class(K, rho)
    check_polynomial(list(map(int, best['coefficients'])), K, rho, int(ceiling['h']), int(ceiling['t']), tuple(map(int, ceiling['witness'])))
    summary = dict(schedule=name, n=n, indices=idx, K=K, E=E, t0=t0, target=target, stopped_at_frontier_limit=stopped_at_limit, max_lift_states=max((x[1] for x in counts), default=1), priced_lattices=len(prices), degree=best['degree'], margin=best['margin_per_degree'], affine_margin=ceiling['affine_margin'], origin=best_origin)
    print(summary, flush=True)
    return (bestC, dict(summary=summary, rho=str(rho), runs=runs[:h + 2], starting_compressor=[[str(x) for x in row] for row in C0.tolist()], winning_compressor=[[str(x) for x in row] for row in bestC.tolist()], best=best, counts=counts, prices=prices, ceiling=ceiling))

def main():
    old = json.loads((OUT / 'isotropic_choices.json').read_text())
    words = schedules()
    words['ladder'] = [4 + j for j in range(51)]
    words['slow_sqrt'] = [4 + math.isqrt(j) for j in range(131)]
    out = []
    for item in old:
        if item['n'] != 6:
            continue
        name = item['schedule']
        C = fmpz_mat([[int(x) for x in row] for row in item['best']['best']['compressor']])
        require(C.ncols() == 6, 'growing_compression: C.ncols() == 6')
        for n in range(7, 11):
            C, row = extend(name, words[name], n, C)
            out.append(row)
            (OUT / 'growing_compression.json').write_text(json.dumps(out, indent=1) + '\n')
if __name__ == '__main__':
    main()
