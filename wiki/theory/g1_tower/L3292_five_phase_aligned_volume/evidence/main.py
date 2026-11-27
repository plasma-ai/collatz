"""Check content divisors and finite same-bank aligned lattices.

The all-order volume estimate is proved in prose. These checks rebuild
the exact polynomials, certify LLL membership, and test the failed cheap
derivative-closure repair without inferring shortestness.
"""

import importlib.util
from fractions import Fraction
from math import lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser


SOURCE = (Path(__file__).resolve().parents[2]
          / 'L3291_mixed_grid_taylor_smith/evidence/main.py')
SPEC = importlib.util.spec_from_file_location('mixed_grid_checks', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(SOURCE)
C = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(C)


def content_divisor(h, n, a, d=1):
    levels = [min(j//h, (a+n-1+(h-1)*j+h*d)//(h*(h+1))) for j in range(n)]
    order = max(0, sum(level*(a+n-1+(h-1)*j+h*d)
                       -h*(h+1)*level*level//2
                       for j, level in enumerate(levels))
                -n*h*d*(d+1)//2)
    cyclotomic, divisor = {1: 1}, 3**order
    for m in range(2, (n-1)//2+1):
        value = 3**m-2**m
        for k in range(1, m):
            if m % k == 0:
                value //= cyclotomic[k]
        cyclotomic[m] = value
        divisor *= value**(n-2*m)
    return divisor


def reduced_basis(checker, rows, orders, v, rho, modulus):
    basis = fmpz_mat([[c << (v-order) for c in cs]
                     for cs, order in zip(rows, orders)])
    reduced, transform = basis.lll(transform=True)
    C.require(checker, 'exact LLL membership and unimodularity',
              reduced == transform*basis and abs(int(transform.det())) == 1)
    output = [[int(c) for c in row] for row in reduced.tolist()]
    output.sort(key=lambda cs: sum(map(abs, cs)))
    values = [C.evaluate(cs, rho, modulus) for cs in output]
    C.require(checker, 'all returned rows retain nonzero values at the one bank',
              all(value and C.vp(value) >= v for value in values))
    polynomials = [fmpz_poly(cs) for cs in output[:2]]
    C.require(checker, 'two smallest returned rows have constant gcd',
              polynomials[0].gcd(polynomials[1]).degree() == 0)
    height = max(sum(map(abs, cs)).bit_length() for cs in output)
    C.require(checker, 'finite full-basis margin is positive', height < v)
    return height, basis


def check_lattice(checker, h, n):
    rows, contents, _ = C.primitive_rows(checker, h, n)
    for a, content in enumerate(contents):
        C.require(checker, 'combined q and cyclotomic content divisor',
                  content % content_divisor(h, n, a) == 0)
    lower = [C.clearing(n, a, h)+C.lower(n, a, h) for a in range(n+1)]
    v = lower[-1]
    precision, modulus = 2*v+128, 1 << (2*v+128)
    rho = C.residue(3, 1, 1, h, precision)
    values = [C.evaluate(cs, rho, modulus) for cs in rows]
    C.require(checker, 'all primitive values are resolved and nonzero', all(values))
    exact = [C.vp(value) for value in values]
    C.require(checker, 'certified lower alignment',
              all(actual >= bound for actual, bound in zip(exact, lower))
              and max(exact) == v)
    lower_height, _ = reduced_basis(checker, rows, lower, v, rho, modulus)
    exact_height, basis = reduced_basis(checker, rows, exact, v, rho, modulus)
    print(f'h={h} n={n} V={v}: exact Hmax={exact_height}, '
          f'lower-aligned Hmax={lower_height}, '
          f'excess={[actual-bound for actual, bound in zip(exact, lower)]}', flush=True)
    if h == 5:
        rational = fmpq_mat(basis)
        derivatives = fmpq_mat([[j*int(basis[i, j]) for j in range(1, n+1)]+[0]
                               for i in range(n+1)])
        operator = derivatives*rational.inv()
        denominator = lcm(*(int(x.denominator) for row in operator.tolist() for x in row))
        closure = C.vp(denominator)
        evaluated = [C.evaluate([j*int(basis[i, j]) for j in range(1, n+1)],
                                rho, modulus) for i in range(n+1)]
        C.require(checker, 'all derivative valuations resolved', all(evaluated))
        loss = v-min(C.vp(value) for value in evaluated)
        expected = {10: (673, 732, 10472), 15: (1450, 2085, 51222),
                    20: (2521, 4660, 159013)}[n]
        actual = loss, closure, (denominator >> closure).bit_length()
        C.require(checker, 'exact derivative-closure counterexample',
                  actual == expected and closure > loss)
        print(f'  pointwise loss, closure exponent, odd denominator bits: {actual}',
              flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    C.require(checker, 'exact positive delta comparison',
              Fraction(167, 120)-Fraction(1283, 1440)*Fraction(8, 5)
              +Fraction(3, 80) == Fraction(13, 3600))
    cases = [(3, 6), (4, 8), (5, 10), (5, 15), (5, 20), (6, 12)]
    if args.quick:
        cases = [(3, 6), (5, 10)]
        print('QUICK: two actual lattices, including the derivative-closure witness')
    for case in cases:
        check_lattice(checker, *case)
    # Vary depth and sign in the content tests without a costly basis census.
    for h, n, d, eta in ((1, 4, 2, -1), (2, 6, 1, 1), (5, 10, 2, -1)):
        _, contents, _ = C.primitive_rows(checker, h, n, d, eta)
        for a, content in enumerate(contents):
            C.require(checker, 'off-diagonal parameter content divisor',
                      content % content_divisor(h, n, a, d) == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
