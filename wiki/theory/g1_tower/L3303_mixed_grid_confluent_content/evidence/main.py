"""Exact finite full-coefficient tests of the confluent cyclotomic divisor.

Uses python-flint polynomial arithmetic and n+1 evaluations in the bank
variable. The proof, not this finite parameter set, supplies all orders.
"""

from flint import fmpz_poly

from tools import Checker, evidence_parser


def require(checker, label, condition):
    if not checker.check(label, bool(condition)):
        raise ArithmeticError(label)


def exponent(n, h, m):
    return sum(max(0, n-m*(2*k-k//(h+1))) for k in range(1, n+1))


def determinant(checker, matrix):
    matrix = [row[:] for row in matrix]
    previous = fmpz_poly(1)
    sign = 1
    for k in range(len(matrix)-1):
        if not matrix[k][k]:
            row = next((i for i in range(k+1, len(matrix)) if matrix[i][k]), None)
            if row is None:
                return fmpz_poly(0)
            matrix[k], matrix[row] = matrix[row], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k+1, len(matrix)):
            for j in range(k+1, len(matrix)):
                numerator = matrix[i][j]*pivot-matrix[i][k]*matrix[k][j]
                matrix[i][j], remainder = divmod(numerator, previous)
                require(checker, 'exact polynomial Bareiss division', not remainder)
            matrix[i][k] = fmpz_poly(0)
        previous = pivot
    return sign*matrix[-1][-1]


def check_case(checker, h, n, d, a, eta):
    q = fmpz_poly([0, 1])
    size = a+(h+1)*(n-1)+1
    aa, bb = [fmpz_poly(1)], [fmpz_poly(-eta)]
    for j in range(1, size):
        factor = q**(d+(j+h-1)//h)
        aa.append(factor*aa[-1])
        bb.append(factor*bb[-1]-eta*2**j)
    content = None
    for x in range(n+1):
        values = [left*x+right for left, right in zip(aa, bb)]
        value = determinant(checker, [[values[a+i+h*j] for j in range(n)]
                                      for i in range(n)])
        if value:
            content = value if content is None else content.gcd(value)
    require(checker, 'nonzero full generic coefficient gcd', content is not None)
    q_order = next(i for i, c in enumerate(content) if c)
    residual = content//q**q_order
    cyclotomics = {}
    multiplicities = {}
    for m in range(1, n+1):
        cm = q**m-1
        for divisor, factor in cyclotomics.items():
            if m % divisor == 0:
                cm, remainder = divmod(cm, factor)
                require(checker, 'exact cyclotomic construction', not remainder)
        cyclotomics[m] = cm
        actual = 0
        while True:
            quotient, remainder = divmod(residual, cm)
            if remainder:
                break
            residual = quotient
            actual += 1
        require(checker, 'confluent full-coefficient multiplicity lower bound',
                actual >= exponent(n, h, m))
        if actual:
            multiplicities[m] = actual
    if (h, n, d, a, eta) == (4, 12, 1, 0, 1):
        require(checker, 'complete h4 n12 generic gcd',
                q_order == 305 and residual.degree() == 0
                and multiplicities == {1: 35, 2: 12, 3: 6, 4: 4, 5: 2})
    print(f'h={h} n={n} d={d} a={a} eta={eta}: '
          f'q-order {q_order}, cyclotomic multiplicities {multiplicities}', flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    cases = [(1, 5, 1, 0, 1), (2, 6, 1, 0, 1), (3, 6, 1, 0, 1),
             (4, 8, 1, 0, 1), (5, 10, 1, 0, 1), (4, 12, 1, 0, 1),
             (2, 5, 2, 1, -1), (4, 6, 2, 2, -1)]
    if args.quick:
        cases = [cases[0], cases[3], cases[-1]]
        print('QUICK: three smaller symbolic cases')
    for case in cases:
        check_case(checker, *case)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
