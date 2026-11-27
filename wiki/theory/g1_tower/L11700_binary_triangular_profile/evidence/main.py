"""Exact finite checks of the binary triangular profile L11700.

Rebuild the full head-zero lattice at r=1,...,8 for three rational unit
sequences, check its HNF diagonal, and compare every weighted diagonal with
max(1,R) by exact rational arithmetic. Also check the inverse-minor formula
on small square systems. These tests do not establish the infinite theorem,
the ternary coset estimate, or any H1 source restriction.

Run from the repository root with uv run --no-sync python <this file>.
Dependencies: standard library, python-flint, tools.Checker. Expected runtime:
about one minute. No downloaded inputs, cached verdicts, or outputs are used.
"""

from fractions import Fraction as F
from functools import reduce
from math import isqrt, lcm

from flint import fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def v2(value):
    value = F(value)
    need(value != 0, 'finite binary valuation')
    num, den = abs(value.numerator), value.denominator
    return (num & -num).bit_length() - (den & -den).bit_length()


def impose(basis, row, bits):
    dimension = basis.nrows()
    values = [
        sum(int(basis[i, j]) * row[j] for j in range(dimension))
        for i in range(dimension)
    ]
    matrix = fmpz_mat([[x] for x in [*values, 2**bits]])
    hnf, transform = matrix.hnf(transform=True)
    need(transform * matrix == hnf, 'integer kernel transformation')
    need(abs(int(transform.det())) == 1, 'unimodular transformation')
    reduced = fmpz_mat(
        [[int(transform[i, j]) for j in range(dimension)]
         for i in range(1, dimension + 1)]
    ) * basis
    need(reduced.rank() == dimension, 'full congruence lattice rank')
    need(all(sum(int(reduced[i, j]) * row[j] for j in range(dimension))
             % 2**bits == 0 for i in range(dimension)), 'whole congruence')
    return reduced.hnf()


def fixture(r, units):
    m, n = 3 * r, 2 * r
    ell = m + n + 1
    precision = m * (m + 1) // 2 + m * n + 18 * ell
    increments = [isqrt(i) for i in range(ell + n + 3)]
    c = [i * (i - 1) // 2 + sum(increments[:i + 1])
         for i in range(len(increments))]
    eta = [F(1, 3**c[i]) if units == 0 else
           F(2 * i + 1, 2 * i + 3) if units == 1 else
           F((-1)**i * (2 * i * i + 5), 6 * i + 1)
           for i in range(len(c))]
    f = [eta[i] * 2**c[i] for i in range(len(c))]
    scales = [F(2**(m * j), 3**(j * (m + n - j)))
              for j in range(n + 1)]
    basis = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    for k in range(m + 1, ell + n):
        coefficients = [scales[j] * f[k - j] for j in range(1, n + 1)]
        valuation = min(v2(x) for x in coefficients)
        bits = precision - 18 * k - valuation
        if bits <= 0:
            continue
        normalized = [x / 2**valuation for x in coefficients]
        denominator = reduce(lcm, (x.denominator for x in normalized), 1)
        need(denominator % 2 == 1, 'only odd denominators cleared')
        basis = impose(basis, [int(x * denominator) for x in normalized], bits)
    beta = []
    costs = []
    z = F(2**18, 3**17)
    for j in range(1, n + 1):
        delta = c[m - j + 1] - c[m - j]
        b = max(0, precision - 18 * (m + n - j + 1) - m * j
                - (n - j) * delta - c[m - j + 1])
        beta.append(b)
        need(int(basis[j - 1, j - 1]) == 2**b, 'exact full HNF diagonal')
        need(b >= (n - j) * (m - delta), 'coordinate integrality is paid')
        costs.append(2**b * scales[j] * z**j)
    need(max(costs) <= max(F(1), costs[-1]), 'exact weighted profile maximum')
    if r <= 3:
        for j in range(1, n):
            t, zeta = n - j, m - j
            matrix = fmpq_mat([
                [str(scales[j + ll] * f[m + ss - j - ll])
                 for ll in range(1, t + 1)]
                for ss in range(1, t + 1)
            ])
            inv = matrix.inv()
            for ll in range(1, t + 1):
                for ss in range(1, t + 1):
                    expected = -m * (j + ll) - c[zeta]
                    if ss <= ll:
                        expected += (ll - ss) * (c[zeta + 1] - c[zeta])
                    else:
                        expected -= (ss - ll) * (c[zeta] - c[zeta - 1])
                    need(v2(F(str(inv[ll - 1, ss - 1]))) == expected,
                         'exact inverse-minor valuation')
    return beta


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for r in range(1, 9):
        for units in range(3):
            try:
                fixture(r, units)
            except Exception as error:
                checker.check(f'r={r}, unit family={units}', False, repr(error))
            else:
                checker.check(f'r={r}, unit family={units}', True)
    checker.check('strict signs used in the proof',
                  3**2 > 2**3 and 3**5 < 2**8 and 3**13 > 2**20)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
