"""Exact reconstruction helpers. Outputs are disposable; main.py checks assets."""
import json
import math
import sys
import time
from pathlib import Path
from flint import ctx, fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat
from algebra import coefficient_matrix, homogeneous_evaluate, integer_matrix, phi_table, require, residuals
from polynomial_basis import word, row_reduce
from coefficient_kernel import reduced_kernel
ctx.threads = 1
OUTPUT = Path(__file__).resolve().parents[1] / 'output'
def progress(**kwargs):
    print(json.dumps(kwargs), file=sys.stderr, flush=True)
def determinant(matrix):
    a = [r[:] for r in matrix]
    prev, sign = (fmpz_poly(1), 1)
    for k in range(len(a) - 1):
        if not a[k][k]:
            j = next((j for j in range(k + 1, len(a)) if a[j][k]), None)
            if j is None:
                return fmpz_poly(0)
            a[k], a[j], sign = (a[j], a[k], -sign)
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                q, r = divmod(a[i][j] * a[k][k] - a[i][k] * a[k][j], prev)
                require(not r, 'Exact reconstruction: not r')
                a[i][j] = q
        prev = a[k][k]
    return sign * a[-1][-1]

def val(x, p):
    x, a = (abs(int(x)), 0)
    require(x, 'Exact reconstruction: x')
    while x % p == 0:
        x //= p
        a += 1
    return a

def boundary():
    count = 0
    for n in range(1, 5):
        for bits in itertools.product((0, 1), repeat=3 * n - 1):
            phi = phi_table(list(bits), n)
            b = max((h for h, e in phi.items() if e == 0))
            J = list(range(1 - b, n - b + 1))
            a = fmpz_mat([[int(phi[i - k] == 0) for k in J] for i in range(1, n + 1)])
            require(a.det() == 1, 'Exact reconstruction: a.det() == 1')
            count += 1
    w = [0, 0, 1, 0, 0]
    phi = phi_table(w, 2)
    fixed = [[int(phi[i - k] == 0) for k in (1, 2)] for i in (1, 2)]
    require(fixed == [[1, 1], [1, 1]], 'Exact reconstruction: fixed == [[1, 1], [1, 1]]')
    n = 3
    phi = phi_table([1] * (3 * n - 1), n)
    infinity = []
    for i in range(1, n + 1):
        top = max((phi[i - k] for k in range(2 * n + 1)))
        infinity.append([int(phi[i - k] == top) for k in range(2 * n + 1)])
    require(fmpz_mat(infinity).rank() == 2, 'Exact reconstruction: fmpz_mat(infinity).rank() == 2')
    return dict(unimodular_origin_cases=count, fixed_origin_counterexample=fixed, infinity_counterexample=infinity)

def staircase_degree_floor(n, name):
    """A lower bound for every polynomial basis of the same staircase module.

    Its minor on columns 0..n is triangular. The coordinate gcd of a
    consecutive circuit divides its first and last minors, so pairwise gcds
    already give an exact lower bound for the triangular minor's degree.
    No computation of a rational normal form is needed.
    """
    w = word(name, n)
    phi = phi_table(w, n)
    T = [[fmpz_poly([0] * phi[i - k] + [1]) for k in range(2 * n + 1)] for i in range(1, n + 1)]
    start = time.monotonic()
    ds = []
    for h in range(n + 2):
        p = determinant([[T[i][k] for k in range(h, h + n)] for i in range(n)])
        require(p, 'Exact reconstruction: p')
        ds.append(p)
        progress(stage='consecutive_minor', n=n, name=name, h=h, degree=p.degree(), sec=time.monotonic() - start)
    lower = []
    gcds = []
    for h in range(n + 1):
        g = ds[h].gcd(ds[h + 1])
        gcds.append(g.degree())
        lower.append(ds[h + 1].degree() - g.degree())
    total = sum(lower)
    d_floor = (total + n) // (n + 1)
    E, V = (68 * n * n + 46 * n, 120 * n * n + 75 * n + 7)
    return dict(n=n, name=name, word=w, total_degree_lower=total, max_degree_lower=d_floor, per_coordinate=lower, adjacent_gcd_degrees=gcds, exceeds_coefficient_paid_degree=5 * 9 ** d_floor * 3 ** E >= 2 ** V, exceeds_mahler_paid_degree=5 * 17 ** d_floor * 3 ** E >= 2 ** V, sec=time.monotonic() - start)
