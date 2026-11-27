"""Paired full native kernels versus the complete ordinary window kernel.
Least odd scalar is exact; reduced coefficient prices are upper bounds only.
The precision and actual endpoint norm are both charged.
"""
from shared import need, OUTPUT
from fractions import Fraction as F
from math import gcd, lcm
from functools import reduce
from pathlib import Path
import json
from flint import fmpz_mat
from first_return_price import prefixes, near_odd
from full_content_transport import rounding, direction, raw_output
from growing_bank import descend, dotrow

def literal_native(bank):
    T = bank[0]['T']
    end = bank[-1]['N']
    rows = []
    for r in bank:
        off = r['T'] - T
        e = r['e']
        b = 3 ** e
        q = r['q']
        c = [0] * (end - T + 1)
        c[off] = 1 + b * q
        c[off + e + 1] = -q
        rows.append(c)
        c = [0] * (end - T + 1)
        c[off] = -b
        c[off + e] = 1
        rows.append(c)
        for j in range(e - 1):
            c = [0] * (end - T + 1)
            c[off + j] = -3
            c[off + j + 1] = 1
            rows.append(c)
    return rows

def full_kernel(z, T, end):
    ps, ys = prefixes(z, end)
    values = [ps[t][0] * z + ps[t][1] for t in range(T, end + 1)]
    A = fmpz_mat([[v] for v in values])
    H, U = A.hnf(transform=True)
    need(H == U * A and abs(int(U.det())) == 1, 'complete_window_price: H == U * A and abs(int(U.det())) == 1')
    need(all((int(H[i, 0]) == 0 for i in range(1, len(values)))), 'complete_window_price: all((int(H[i, 0]) == 0 for i in range(1, len(values))))')
    return [[int(v) for v in row] for row in U.tolist()[1:]]

def solve(bank, N, kind):
    z = bank[0]['z']
    T = bank[0]['T']
    end = bank[-1]['N']
    m = 3 * bank[0]['a']
    p = min(near_odd(F(-2 ** N, z)), key=lambda p: abs(p) + abs(-2 ** N - z * p))
    target = (p, -2 ** N - z * p)
    rows = literal_native(bank) if kind == 'native' else full_kernel(z, T, end)
    ps, ys = prefixes(z, end + 1)
    outputs = [raw_output(ps, T, c, 1) for c in rows]
    need(all((raw_output(ps, T, c, 0)[0] * z + raw_output(ps, T, c, 0)[1] == 0 for c in rows)), 'complete_window_price: all((raw_output(ps, T, c, 0)[0] * z + raw_output(ps, T, c, 0)[1] == 0 for c in rows))')
    A = fmpz_mat(outputs)
    H, U = A.hnf(transform=True)
    need(H == U * A and abs(int(U.det())) == 1, 'complete_window_price: H == U * A and abs(int(U.det())) == 1')
    h0, h1 = ([int(v) for v in row] for row in H.tolist()[:2])
    alpha = F(p, h0[0])
    beta = (F(target[1]) - alpha * h0[1]) / h1[1]
    sigma = lcm(alpha.denominator, beta.denominator)
    need(sigma % 2 and sigma * p % m == 0 and sigma * p // m % 2, 'complete_window_price: sigma % 2 and sigma * p % m == 0 and sigma * p // m % 2')
    if kind == 'native':
        C = reduce(gcd, [4 * r['w'] - 3 for r in bank])
        expected = lcm(m // gcd(m, p), C)
        need(sigma == expected, 'complete_window_price: sigma == expected')
    weights = [int(sigma * alpha) * int(U[0, j]) + int(sigma * beta) * int(U[1, j]) for j in range(len(rows))]
    cs = dotrow(weights, rows)
    ks = [dotrow([int(U[i, j]) for j in range(len(rows))], rows) for i in range(2, len(rows))]
    cs = descend(cs, ks)
    f0 = raw_output(ps, T, cs, 0)
    f1 = raw_output(ps, T, cs, 1)
    need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'complete_window_price: f0[0] * z + f0[1] == 0 and f0[0] % 2')
    need(f1 == tuple((sigma * v for v in target)) and gcd(*f1) == sigma, 'complete_window_price: f1 == tuple((sigma * v for v in target)) and gcd(*f1) == sigma')
    rowg = reduce(gcd, cs)
    B = sum(map(abs, cs))
    actual_end = T + max((j for j, c in enumerate(cs) if c))
    K = sum(ps[actual_end + 1])
    need(rowg % 2 and sigma % rowg == 0, 'complete_window_price: rowg % 2 and sigma % rowg == 0')
    Q = F(2 ** N, sum(map(abs, target)))
    lower = F(2 ** N * sigma, K * B)
    need(lower <= Q <= z, 'complete_window_price: lower <= Q <= z')
    return dict(kind=kind, z=z, T=T, end=end, n=len(bank), N=N, scalar=sigma, scalar_over_m=str(F(sigma, m)), rowg=rowg, price=B // rowg, Q=str(Q), paid_bound=str(lower), endpoint_norm=K, actual_end=actual_end, raw_price=B, cs=cs)

def main():
    seeds = [(61356, 0), (69026, 0), (4592, 0), (6812, 0), (397066, 0), (695043993217074413482397858526745180, 126)]
    report = []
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
        N = bank[-1]['N'] + 16
        for size in range(2, len(bank) + 1):
            for kind in ['native', 'complete']:
                r = solve(bank[:size], N, kind)
                report.append(r)
                print(json.dumps({k: v for k, v in r.items() if k != 'cs'}), flush=True)
    (OUTPUT / 'complete_window_price.json').write_text(json.dumps(report, indent=2) + '\n')
    print('PASS', len(report), 'literal rows, full content, clocks and endpoint bounds', flush=True)
if __name__ == '__main__':
    main()
