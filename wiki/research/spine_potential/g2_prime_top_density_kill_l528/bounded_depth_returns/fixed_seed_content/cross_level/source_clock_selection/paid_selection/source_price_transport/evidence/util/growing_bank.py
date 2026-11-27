"""Exact source-aligned growing-bank scalar AND original coefficient price.
HNF supplies the least scalar in this bank; kernel descent gives an upper
price only, never a minimum-price or infinite-source assertion.
"""
from shared import need, OUTPUT
from math import gcd, lcm
from functools import reduce
from fractions import Fraction as F
from pathlib import Path
import json
from flint import fmpz_mat
from full_content_transport import rounding, direction, raw_output
from first_return_price import prefixes, near_odd

def dotrow(weights, rows):
    return [sum((w * row[j] for w, row in zip(weights, rows))) for j in range(len(rows[0]))]

def descend(c, kernels):
    if not kernels:
        return c
    ks = [[int(v) for v in row] for row in fmpz_mat(kernels).lll().tolist()]
    orth = []
    norms = []
    for v in ks:
        w = list(map(F, v))
        for u, nu in zip(orth, norms):
            mu = sum((a * b for a, b in zip(w, u))) / nu
            w = [a - mu * b for a, b in zip(w, u)]
        orth.append(w)
        norms.append(sum((a * a for a in w)))
    for v, u, nu in reversed(list(zip(ks, orth, norms))):
        mu = sum((a * b for a, b in zip(c, u))) / nu
        t = (mu + F(1, 2)).numerator // (mu + F(1, 2)).denominator
        c = [a - t * b for a, b in zip(c, v)]
    for _ in range(5):
        moved = False
        for v in ks:
            candidates = {0}
            for a, b in zip(c, v):
                if b:
                    t = -a // b
                    candidates.update([t, t + 1])
            t = min(candidates, key=lambda t: sum((abs(a + t * b) for a, b in zip(c, v))))
            if sum((abs(a + t * b) for a, b in zip(c, v))) < sum(map(abs, c)):
                c = [a + t * b for a, b in zip(c, v)]
                moved = True
        if not moved:
            break
    return c

def probe(bank, gain=0):
    z = bank[0]['z']
    T = bank[0]['T']
    end = bank[-1]['N']
    N = end + gain
    p = min(near_odd(F(-2 ** N, z)), key=lambda p: abs(p) + abs(-2 ** N - z * p))
    target = (p, -2 ** N - z * p)
    columns = [(r['scalar'] * r['f'][0], r['scalar'] * r['f'][1]) for r in bank]
    A = fmpz_mat(columns)
    H, U = A.hnf(transform=True)
    need(H == U * A and abs(int(U.det())) == 1, 'growing_bank: H == U * A and abs(int(U.det())) == 1')
    h0, h1 = ([int(v) for v in row] for row in H.tolist()[:2])
    need(h0[0] > 0 and h1[0] == 0 and (h1[1] > 0), 'growing_bank: h0[0] > 0 and h1[0] == 0 and (h1[1] > 0)')
    alpha = F(target[0], h0[0])
    beta = (F(target[1]) - alpha * h0[1]) / h1[1]
    sigma = lcm(alpha.denominator, beta.denominator)
    need(sigma % 2, 'growing_bank: sigma % 2')
    weights = [int(sigma * alpha) * int(U[0, j]) + int(sigma * beta) * int(U[1, j]) for j in range(len(bank))]
    rows = []
    for b in bank:
        c = [0] * (end - T + 1)
        offset = b['T'] - T
        c[offset:offset + len(b['cs'])] = b['cs']
        rows.append(c)
    cs = dotrow(weights, rows)
    kernels = [dotrow([int(U[i, j]) for j in range(len(bank))], rows) for i in range(2, len(bank))]
    raw_price = sum(map(abs, cs))
    cs = descend(cs, kernels)
    ps, _ = prefixes(z, end + 1)
    f0 = raw_output(ps, T, cs, 0)
    f1 = raw_output(ps, T, cs, 1)
    need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'growing_bank: f0[0] * z + f0[1] == 0 and f0[0] % 2')
    need(f1 == tuple((sigma * v for v in target)), 'growing_bank: f1 == tuple((sigma * v for v in target))')
    need(gcd(*f1) == sigma, 'growing_bank: gcd(*f1) == sigma')
    g = reduce(gcd, cs)
    need(g % 2 and sigma % g == 0, 'growing_bank: g % 2 and sigma % g == 0')
    return dict(z=z, T=T, end=end, n=len(bank), N=N, least_scalar=sigma, scalar_over_3a=str(F(sigma, 3 * bank[0]['a'])), raw_price=raw_price, price=sum(map(abs, cs)), row_gcd=g, reduced_price=sum(map(abs, cs)) // g, reduced_scalar=sigma // g, target=target, Q=str(F(2 ** N, sum(map(abs, target)))))

def main():
    seeds = [(61356, 0), (69026, 0), (4592, 0), (6812, 0), (397066, 0), (695043993217074413482397858526745180, 126)]
    results = []
    for z, T in seeds:
        bank = []
        for _ in range(10):
            row = rounding(z, T)
            if not row:
                break
            bank.append(row)
            T = row['N']
        if len(bank) < 2:
            continue
        fixed_N = bank[-1]['N'] + 16
        p = min(near_odd(F(-2 ** fixed_N, z)), key=lambda p: abs(p) + abs(-2 ** fixed_N - z * p))
        direct = direction(z, bank[0]['T'], p, 2 ** (fixed_N - bank[0]['N']))
        best_price = direct['reduced_price']
        for n in range(2, len(bank) + 1):
            sub = bank[:n]
            r = probe(sub, fixed_N - sub[-1]['N'])
            best_price = min(best_price or r['reduced_price'], r['reduced_price'])
            r['best_price_up_to_bank'] = best_price
            r['single_anchor_price'] = direct['reduced_price']
            r['single_anchor_scalar'] = direct['scalar']
            r['single_anchor_rowg'] = direct['row_gcd']
            results.append(r)
            print(json.dumps(r), flush=True)
    (OUTPUT / 'growing_bank.json').write_text(json.dumps(results, indent=2) + '\n')
    print('PASS', len(results), 'least-scalar and full-price checks', flush=True)
if __name__ == '__main__':
    main()
