"""Check exact local Smith orders and the matched integer-center model.

Reconstructs integer coefficient matrices; uses neither saved polynomials
nor the Taylor translation when computing the local Smith form.
"""

import importlib.util
from pathlib import Path

from flint import fmpz_poly

from tools import Checker, evidence_parser


SOURCE = (Path(__file__).resolve().parents[2]
          / 'L3291_mixed_grid_taylor_smith/evidence/main.py')
SPEC = importlib.util.spec_from_file_location('mixed_grid_checks', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(SOURCE)
C = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(C)


def local_smith(checker, matrix, precision):
    modulus = 1 << precision
    a = [[int(c) % modulus for c in row] for row in matrix]
    dim, orders = len(a), []
    for k in range(dim):
        order, i, j = min((C.vp(a[i][j]) if a[i][j] else precision, i, j)
                          for i in range(k, dim) for j in range(k, dim))
        C.require(checker, 'resolved nonzero Smith pivot', order < precision)
        a[k], a[i] = a[i], a[k]
        for row in a:
            row[k], row[j] = row[j], row[k]
        inverse = pow(a[k][k] >> order, -1, 1 << (precision-order))
        for i in range(k+1, dim):
            C.require(checker, 'pivot divides elimination numerator',
                      a[i][k] % (1 << order) == 0)
            multiple = ((a[i][k] >> order)*inverse) % (1 << (precision-order))
            for j in range(k+1, dim):
                a[i][j] = (a[i][j]-multiple*a[k][j]) % modulus
            a[i][k] = 0
        orders.append(order)
    C.require(checker, 'ordered Smith exponents', orders == sorted(orders))
    return orders


def check_smith(checker, h, n, d=1, eta=1, c=3):
    rows, _, _ = C.primitive_rows(checker, h, n, d, eta, c)
    lower = [C.clearing(n, a, h, d)+C.lower(n, a, h, d) for a in range(n+1)]
    v = lower[-1]
    matrix = [[z << (v-order) for z in row] for row, order in zip(rows, lower)]
    actual = local_smith(checker, matrix, v+1)
    expected = [v-C.lower(n, k, h, d)+C.jet(n, k, k, h, d)
                for k in reversed(range(n+1))]
    C.require(checker, 'all exact local Smith exponents', actual == expected)
    C.require(checker, 'largest local exponent equals padding',
              actual[0] == 0 and actual[-1] == v)
    print(f'h={h} n={n} d={d} eta={eta} c={c}: '
          f'V={v}, index order={sum(actual)}, orders={actual}', flush=True)


def check_model(checker):
    n, h, center = 10, 5, 1
    v = C.clearing(n, n, h)+C.lower(n, n, h)
    orders = [v-C.lower(n, k, h)+C.jet(n, k, k, h) for k in range(n+1)]
    C.require(checker, 'strict model invariant orders',
              orders[-1] == 0 and orders[0] == v
              and all(orders[k] > orders[k+1] for k in range(n)))
    for k in range(1, n+1):
        polynomial = 2**v+2**orders[k]*fmpz_poly([-center, 1])**k
        C.require(checker, 'each nonconstant model basis polynomial is squarefree',
                  polynomial.gcd(polynomial.derivative()).degree() == 0)
        uniform = max(0, v-C.lower(n, n, h)+C.jet(n, n, k, h))
        C.require(checker, 'model satisfies the actual uniform jet bound',
                  orders[k] >= uniform)
    pair = [fmpz_poly([-center, 1])**n,
            2**orders[n-1]*fmpz_poly([-center, 1])**(n-1)]
    loss = C.lower(n, n, h)-C.jet(n, n, 1, h)
    C.require(checker, 'independent model polynomials lie below the forcing height',
              max(sum(abs(int(c)) for c in q) for q in pair)*n < 2**(v-loss)
              and pair[0].degree() != pair[1].degree())
    C.require(checker, 'short model pair has a common repeated factor',
              pair[0].gcd(pair[1]).degree() == n-1)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    cases = [(3, 6, 1, 1, 3), (4, 8, 1, 1, 3), (5, 10, 1, 1, 3),
             (5, 15, 1, 1, 3), (5, 20, 1, 1, 3), (6, 12, 1, 1, 3),
             (3, 6, 2, -1, 5)]
    if args.quick:
        cases = [cases[i] for i in (0, 2, 6)]
        print('QUICK: three local Smith computations and the full countermodel')
    for case in cases:
        check_smith(checker, *case)
    check_model(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
