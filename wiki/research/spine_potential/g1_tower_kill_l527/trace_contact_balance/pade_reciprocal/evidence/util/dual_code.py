"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
from math import gcd, isqrt, log2, pi, gamma
from fractions import Fraction
import json, sys
from flint import fmpz_mat
sys.set_int_max_str_digits(0)
HERE = ASSETS

def hnf(rows):
    return [[int(x) for x in r] for r in fmpz_mat(rows).hnf(transform=True)[0].tolist() if any(r)]

def nthroot(x, n):
    y = 1 << (x.bit_length() + n - 1) // n
    while True:
        z = ((n - 1) * y + x // y ** (n - 1)) // n
        if z >= y:
            break
        y = z
    while (y + 1) ** n <= x:
        y += 1
    while y ** n > x:
        y -= 1
    return y

def enumerate_ball(B, R, weights=None):
    n = len(B)
    weights = weights or [1] * n
    gr = [[sum((w * x * y for w, x, y in zip(weights, a, b))) for b in B] for a in B]
    mu = [[Fraction(0) for _ in B] for _ in B]
    norms = []
    for i in range(n):
        for j in range(i):
            mu[i][j] = (gr[i][j] - sum((mu[i][l] * mu[j][l] * norms[l] for l in range(j)))) / norms[j]
        norms.append(Fraction(gr[i][i]) - sum((mu[i][l] ** 2 * norms[l] for l in range(i))))
    count = 0
    nodes = 0
    best = None
    coeffs = [0] * n

    def visit(i, rem):
        nonlocal count, nodes, best
        nodes += 1
        if i < 0:
            count += 1
            if any(coeffs):
                v = [sum((coeffs[j] * B[j][l] for j in range(n))) for l in range(n)]
                nn = sum((w * x * x for w, x in zip(weights, v)))
                require(nn <= R * R, 'nn <= R * R')
                best = nn if best is None else min(best, nn)
            return
        cen = sum((mu[j][i] * coeffs[j] for j in range(i + 1, n)))
        u, v = (cen.numerator, cen.denominator)
        rr = rem / norms[i]
        L = isqrt(rr.numerator * v * v // rr.denominator)
        low = -((L + u) // v)
        high = (L - u) // v
        for z in range(low, high + 1):
            coeffs[i] = z
            left = rem - (z + cen) ** 2 * norms[i]
            require(left >= 0, 'left >= 0')
            visit(i - 1, left)
        coeffs[i] = 0
    visit(n - 1, Fraction(R * R))
    return (count, nodes, best)
reports = []
for k in (3, 4, 5):
    dat = json.loads((HERE / f'pencil_{k}.json').read_text())
    d = int(dat['d'])
    m0, m1, n0, n1 = map(int, dat['pencil'])
    for b in (2, 4):
        shift = []
        for i in range(b - 1):
            row = [0] * (2 * b)
            row[i] = m0
            row[i + 1] = m1
            row[b + i] = n0
            row[b + i + 1] = n1
            shift.append(row)
        dI = [[d * int(i == j) for j in range(2 * b)] for i in range(2 * b)]
        L = hnf(dI + shift)
        dual = []
        for i in range(b - 1):
            row = [0] * (2 * b)
            row[i] = n1
            row[i + 1] = n0
            row[b + i] = -m1
            row[b + i + 1] = -m0
            dual.append(row)
        left = [0] * (2 * b)
        left[0] = n0
        left[b] = -m0
        right = [0] * (2 * b)
        right[b - 1] = n1
        right[2 * b - 1] = -m1
        require(all((sum((x * y for x, y in zip(a, z))) % d == 0 for a in shift for z in dual + [left, right])), 'all((sum((x * y for x, y in zip(a, z))) % d == 0 for a in shift for z in dual + [left, right]))')
        Hdual = hnf(dI + dual + [left, right])
        Hwrong = hnf(dI + dual)
        require(abs(int(fmpz_mat(L).det())) == d ** (b + 1), 'abs(int(fmpz_mat(L).det())) == d ** (b + 1)')
        require(abs(int(fmpz_mat(Hdual).det())) == d ** (b - 1), 'abs(int(fmpz_mat(Hdual).det())) == d ** (b - 1)')
        require(abs(int(fmpz_mat(Hwrong).det())) == d ** (b + 1), 'abs(int(fmpz_mat(Hwrong).det())) == d ** (b + 1)')
        prod = fmpz_mat(L) * fmpz_mat(Hdual).transpose()
        require(all((int(x) % d == 0 for row in prod.tolist() for x in row)), 'all((int(x) % d == 0 for row in prod.tolist() for x in row))')
        reduced = fmpz_mat(L).lll()
        B = [[int(x) for x in row] for row in reduced.tolist()]
        det = d ** (b + 1)
        root = nthroot(det, 2 * b)
        R = (3 * (root + 1) + 1) // 2
        count, nodes, best = enumerate_ball(B, R)
        volume_ratio = pi ** b / gamma(b + 1) * 2 ** (2 * b * log2(R) - log2(det))
        rec = {'k': k, 'b': b, 'count_including_zero': count, 'volume_prediction': volume_ratio, 'nodes': nodes, 'min_log_norm': log2(best) / 2 if best else None, 'radius_log': log2(R), 'dual_missing_index_log': 2 * log2(d)}
        norms = [sum((x * x for comp in pair for x in comp)) for pair in dat['minimal_pair']]
        w1, w2 = (norms[1], norms[0])
        dual_reduced = [[int(x) for x in row] for row in fmpz_mat(Hdual).lll().tolist()]
        det_gram = d ** (2 * (b - 1)) * (w1 * w2) ** b
        dual_radius = (3 * (nthroot(det_gram, 4 * b) + 1) + 1) // 2
        dc, dnodes, dbest = enumerate_ball(dual_reduced, dual_radius, [w1] * b + [w2] * b)
        dual_mean_log = log2(det_gram) / (4 * b) - log2(w1) / 2
        dual_min_log = log2(dbest) / 2 - log2(w1) / 2
        rec.update({'weighted_dual_count': dc, 'dual_nodes': dnodes, 'weighted_dual_min_log': dual_min_log, 'weighted_dual_mean_log': dual_mean_log, 'dual_mean_minus_min': dual_mean_log - dual_min_log, 'weighted_dual_min_norm2': str(dbest), 'weighted_dual_radius': str(dual_radius), 'weight_first': str(w1), 'weight_second': str(w2)})
        reports.append(rec)
        print(rec, flush=True)
OUTPUT.joinpath((HERE / 'dual_code.json').name).write_text(json.dumps(reports, indent=2) + '\n')
