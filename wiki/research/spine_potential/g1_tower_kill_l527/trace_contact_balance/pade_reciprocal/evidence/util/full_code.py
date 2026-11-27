"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
import sys, json
from math import gcd, log2
from pencil import coords, polypair, hnf, M, kernel_basis, pair_rows
from flint import fmpz_mat, fmpz_poly
HERE = ASSETS
for k in (3, 4, 5):
    T = 4 ** k - 1
    c = (T - 1) // 2
    b = 2 * k + 21
    h = c + b
    dat = json.loads((HERE / f'pencil_{k}.json').read_text())
    d = int(dat['d'])
    m0, m1, n0, n1 = map(int, dat['pencil'])
    U1, U2 = [tuple((fmpz_poly(comp) for comp in pair)) for pair in dat['minimal_pair']]
    fresh = pair_rows(kernel_basis(M.signs(2 * k, True), T, h), M.signs(2 * k, True), T, h)
    rows = [coords(polypair(p, h), U1, U2, T, b) for p in fresh]
    require(all((x % 2 == 0 for row in rows for x in row)), 'all((x % 2 == 0 for row in rows for x in row))')
    L = hnf([[x // 2 for x in row] for row in rows])
    gens = [[d * int(i == j) for j in range(2 * b)] for i in range(2 * b)]
    for j in range(b - 1):
        z = [0] * (2 * b)
        z[j] = m0
        z[j + 1] = m1
        z[b + j] = n0
        z[b + j + 1] = n1
        gens.append(z)
    expected = hnf(gens)
    require(expected == L, 'expected == L')
    print('full code equality', {'k': k, 'T': T, 'b': b, 'rank': 2 * b, 'determinant_formula': abs(int(fmpz_mat(L).det())) == d ** (b + 1)}, flush=True)
