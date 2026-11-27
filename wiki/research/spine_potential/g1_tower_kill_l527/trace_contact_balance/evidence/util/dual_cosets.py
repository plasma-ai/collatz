"""Exact dual-coset bounds for the complete pair metric.

Computes a certified lower bound from Gram--Schmidt and a Babai upper
bound on each specified dual coset. Neither is an asymptotic assertion.
"""
from common import *
from flint import fmpq_mat
import math
import time

def squared(v):
    return sum((x * x for x in v))

def run(k):
    start = time.monotonic()
    T, r, c, b, h = params(k)
    eps = M.signs(r)
    data = load_basis(k)
    rows = data['P']
    B = fmpz_mat(rows)
    G = B * B.transpose()
    Gi = fmpq_mat(G).inv()
    den = math.lcm(*(int(x.denominator) for row in Gi.tolist() for x in row))
    H = fmpz_mat([[int(x * den) for x in row] for row in Gi.tolist()])
    HL, trans = H.lll(transform=True, rep='gram', gram='exact')
    require(HL == trans * H * trans.transpose(), 'dual_cosets: HL == trans * H * trans.transpose()')
    n = B.nrows()
    mu = [[fmpq(int(i == j)) for j in range(n)] for i in range(n)]
    ds = []
    for i in range(n):
        for j in range(i):
            mu[i][j] = (fmpq(HL[i, j]) - sum((mu[i][l] * mu[j][l] * ds[l] for l in range(j)))) / ds[j]
        ds.append(fmpq(HL[i, i]) - sum((mu[i][l] * mu[i][l] * ds[l] for l in range(i))))
        require(ds[-1] > 0, 'dual_cosets: ds[-1] > 0')
    lower = min((0.5 * (log2(int(x.numerator)) - log2(int(x.denominator)) - log2(den)) for x in ds))
    lower_sq = min(ds) / den
    lower_exponent = math.ceil(-lower)
    require(lower_sq >= fmpq(1, 2 ** (2 * lower_exponent)), 'dual_cosets: lower_sq >= fmpq(1, 2 ** (2 * lower_exponent))')
    ti = fmpq_mat(trans).inv()
    ys = [sum((row[j] * eps[-j % T] for j in range(h + 1))) // 2 for row in rows]
    ts = [[row[0] for row in rows], ys, [row[0] + yy for row, yy in zip(rows, ys)]]
    ans = []
    for t in ts:
        coords = [int(x) for x in (fmpq_mat([t]) * ti).tolist()[0]]
        for i in range(n - 1, -1, -1):
            ci = sum((coords[j] * mu[j][i] for j in range(i, n))) / 2
            nearest = int((2 * ci.numerator + ci.denominator) // (2 * ci.denominator))
            coords[i] -= 2 * nearest
        original = (fmpz_mat([coords]) * trans).tolist()[0]
        require(any(original), 'dual_cosets: any(original)')
        require(all(((int(x) - expected) % 2 == 0 for x, expected in zip(original, t))), 'dual_cosets: all(((int(x) - expected) % 2 == 0 for x, expected in zip(original, t)))')
        norm2 = fmpq((fmpz_mat([coords]) * HL * fmpz_mat([coords]).transpose())[0, 0], den)
        ans.append({'upper_log2': 0.5 * (log2(int(norm2.numerator)) - log2(int(norm2.denominator))), 'norm2_num': str(norm2.numerator), 'norm2_den': str(norm2.denominator)})
    summary = {'k': k, 'T': T, 'rank': B.nrows(), 'certified_all_dual_nonzero_log2_lower': lower, 'certified_power_two_lower_exponent': lower_exponent, 'exact_lower_squared_num': str(lower_sq.numerator), 'exact_lower_squared_den': str(lower_sq.denominator), 'specified_cosets': ans, 'seconds': time.monotonic() - start}
    (OUTPUT / f'dual_cosets_{k}.json').write_text(json.dumps(summary))
    print(json.dumps({key: value for key, value in summary.items() if not key.startswith('exact_') and key != 'specified_cosets'} | {'specified_cosets': [{'upper_log2': x['upper_log2']} for x in ans]}), flush=True)
