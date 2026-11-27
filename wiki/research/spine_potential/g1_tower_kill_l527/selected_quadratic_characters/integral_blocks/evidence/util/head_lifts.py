"""Exact affine heads, actual counterexamples, and retained update witnesses.

No optimization claim is inferred from a displayed lift or LLL vector.
"""
from .common import need, ASSETS, OUTPUT
from itertools import combinations
import json
import math
from pathlib import Path
import random
from flint import fmpz_mat
from .lattice import Source, I_value, RHO, Q, combo, integer_source, lg, normal_basis, v2, wnorm

def affine_check(A, src, m):
    """A has order m+1. Verify its full old-cap affine lift B."""
    u, v = (A[1][0], A[2][0])
    c0 = src.c[0]
    need(A[0][0] == -c0 * u - c0 * c0 * v, 'A[0][0] == -c0 * u - c0 * c0 * v')
    B = [p[1:] for p in A]
    N = 2 * m - 2
    residual = src.series(B, N + 1)
    need(all((residual[k] == -u * src.c[k + 1] - v * src.s[k + 1] for k in range(N + 1))), 'all((residual[k] == -u * src.c[k + 1] - v * src.s[k + 1] for k in range(N + 1)))')
    tau = abs(c0 * u + c0 * c0 * v) + abs(u) + abs(v)
    need(wnorm(A) == tau + RHO * wnorm(B), 'wnorm(A) == tau + RHO * wnorm(B)')
    if src.C is not None:
        C = src.C
        need(I_value(A, C, m + 1) == 3 ** m * (C + c0) * (-u + (C - c0) * v) + 2 * I_value(B, C, m), 'I_value(A, C, m + 1) == 3 ** m * (C + c0) * (-u + (C - c0) * v) + 2 * I_value(B, C, m)')
    return B

def check_head_basis(src, m):
    Bs = normal_basis(src, m + 1)
    heads = fmpz_mat([[a[1][0], a[2][0]] for a in Bs])
    H, U = heads.hnf(transform=True)
    need(U * heads == H and abs(int(U.det())) == 1, 'U * heads == H and abs(int(U.det())) == 1')
    transformed = [combo(Bs, [int(U[i, j]) for j in range(len(Bs))]) for i in range(len(Bs))]
    lifts, kernels = ([], [])
    for A in transformed:
        B = affine_check(A, src, m)
        if A[1][0] or A[2][0]:
            lifts.append(A)
        else:
            need(not any(src.series(B, 2 * m - 1)), 'not any(src.series(B, 2 * m - 1))')
            kernels.append(B)
    if src.C is not None:
        C = src.C
        g_next = math.gcd(*(I_value(A, C, m + 1) for A in Bs))
        g_plus = math.gcd(*(I_value(B, C, m) for B in kernels))
        need(g_next == math.gcd(2 * g_plus, *(I_value(A, C, m + 1) for A in lifts)), 'g_next == math.gcd(2 * g_plus, *(I_value(A, C, m + 1) for A in lifts))')
    return [[A[1][0], A[2][0]] for A in lifts]

def saturation_tests():
    rng = random.Random(809)
    for r in range(2, 9):
        for _ in range(30):
            d = [rng.randrange(-12, 13) for _ in range(r)]
            if not any(d):
                continue
            p = next((i for i, x in enumerate(d) if x))
            rows = []
            for i in range(r):
                if i != p:
                    row = [0] * r
                    row[i], row[p] = (d[p], -d[i])
                    rows.append(row)
            minors = [abs(int(fmpz_mat([[row[j] for j in cols] for row in rows]).det())) for cols in combinations(range(r), r - 1)]
            need(math.gcd(*minors) == math.gcd(*d) * abs(d[p]) ** (r - 2), 'math.gcd(*minors) == math.gcd(*d) * abs(d[p]) ** (r - 2)')
    print('raw pivot index: 210 exact random cases passed')

def main():
    saturation_tests()
    for x in [1, 2, 7, 27, 62, 837799]:
        c, C, _ = integer_source(x, 35)
        src = Source(c, C)
        for m in range(2, 15):
            check_head_basis(src, m)
    hc = Source([1, 0, 6, 8] + [0] * 12, None)
    need(check_head_basis(hc, 2) == [[1, 1], [0, 3]], 'check_head_basis(hc, 2) == [[1, 1], [0, 3]]')
    print('full head lift: 78 actual cases and index-three control passed')
    for m in [7, 20, 40]:
        r = 2 * m + 2
        c, C, _ = integer_source(2 ** r - 1, 2 * m + 3)
        src = Source(c, C)
        vals = []
        for k in [m, m + 1]:
            bs = normal_basis(src, k)
            g = math.gcd(*(I_value(A, C, k) for A in bs))
            need(g == 3 * 2 ** r and len(bs) == 2 * k - 2, 'g == 3 * 2 ** r and len(bs) == 2 * k - 2')
            vals.append(dict(m=k, g=g, e=v2(g) - (2 * k - 2), rank=len(bs)))
        print('late-order plateau control', json.dumps(vals))
    data = json.loads((ASSETS / 'update_controls.json').read_text())
    rec = next((r for r in data if r['source'] == 'x27' and r['m'] == 56))
    c, C, _ = integer_source(27, 118)
    src = Source(c, C)
    rows = rec['cheap_input']
    Is = []
    jets = []
    for row in rows:
        A = row['form']
        need(not any(src.series(A, 110)), 'not any(src.series(A, 110))')
        need(wnorm(A) == __import__('fractions').Fraction(row['norm']), "wnorm(A) == __import__('fractions').Fraction(row['norm'])")
        Is.append(I_value(A, C, 56))
        jets.append(src.series(A, 111)[110])
    need(Is == [0, 0, 2 ** 141], 'Is == [0, 0, 2 ** 141]')
    need(jets == [0, 0, 2936208112357289343837953975123968], 'jets == [0, 0, 2936208112357289343837953975123968]')
    repair = rec['full_kernel_escape']['form']
    need(not any(src.series(repair, 111)), 'not any(src.series(repair, 111))')
    need(I_value(repair, C, 56) == -2 ** 142, 'I_value(repair, C, 56) == -2 ** 142')
    need(wnorm(repair) == __import__('fractions').Fraction(rec['full_kernel_escape']['norm']), "wnorm(repair) == __import__('fractions').Fraction(rec['full_kernel_escape']['norm'])")
    for row in rec['head_lifts']:
        A = row['form']
        need(not any(src.series(A, 112)), 'not any(src.series(A, 112))')
        affine_check(A, src, 56)
    print('C28,m56: captured input plane, full escaping repair and both entire head lifts passed')
    g = math.gcd(*(I_value(A, C, 56) for A in normal_basis(src, 56)))
    gp = math.gcd(*(I_value(A, C, 56) for A in normal_basis(src, 56, 1)))
    need(g == 2 ** 141 and gp == 2 ** 142, 'g == 2 ** 141 and gp == 2 ** 142')
    lower = Q(g, 3 ** 55 * C * C)
    lower_plus = Q(gp, 3 ** 55 * C * C)
    upper = wnorm(rows[2]['form'])
    upper_plus = wnorm(repair)
    need((lower_plus/upper)**100>2**53,'exact outward lower acquisition bracket')
    need((upper_plus/lower)**20<2**29,'exact outward upper acquisition bracket')
    print('C28,m56 rigorous acquisition interval:', max(0, lg(lower_plus / upper)), lg(upper_plus / lower))
    print('ratio of constructed upper prices, not a bound on acquisition:', lg(upper_plus / upper))
if __name__ == '__main__':
    main()
