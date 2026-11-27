"""Finite first tests of the periodic cofactor, residual, and rank formulas."""

from functools import cache
from math import gcd, isqrt, prod

from flint import fmpq, fmpq_mat, fmpz_poly, nmod_mat


def check_periodic(checker, quick=False):
    def check(label, condition):
        if not checker.check(label, bool(condition)):
            raise ArithmeticError(label)

    def factor(j):
        return 3 ** (8 * j) - 2 ** (8 * j)

    def vandermonde(n):
        return prod(factor(j) ** (n - 2 * j) for j in range(1, (n - 1) // 2 + 1))

    @cache
    def residual(parity, n):
        if n < 2:
            return 1
        c = 3 if parity == 0 else 5
        a = c if n % 2 == 0 else 8 - c
        numerator = (
            2 ** ((n - 1) * a) * residual(parity, n - 1) ** 2
            - 3 ** ((n - 1) * c) * residual(1 - parity, n - 1) ** 2
        )
        eta = factor((n - 1) // 2) if n % 2 else 1
        denominator = eta * residual(parity, n - 2)
        check('numeric residual exact division', numerator % denominator == 0)
        return numerator // denominator

    for n in range(2, 9 if quick else 65):
        j = gcd(residual(0, n), residual(1, n))
        check('finite residual gcd equals one', j == 1)
        left = prod(factor(t) for t in range(1, (n - 1) // 2 + 1)) * abs(
            residual(0, n) * residual(1, n)
        )
        right = prod(factor(t) for t in range(1, (n - 2) // 2 + 1)) * abs(
            residual(0, n - 1) * residual(1, n - 1)
        )
        base = prod(factor(t) for t in range(1, (n - 2) // 2 + 1))
        previous = gcd(residual(0, n - 1), residual(1, n - 1))
        check('residual cross bound', (base * previous**4) % gcd(left, right) == 0)
        check('finite cross gcd equals product', gcd(left, right) == base)
    print(f'periodic integer residuals: J_n=1 for 2<=n<={8 if quick else 64}')

    def unit(value):
        value = abs(int(value.p))
        check('nonzero cofactor', value != 0)
        for p in (2, 3):
            while value % p == 0:
                value //= p
        return value

    for n in (2, 3, 4) if quick else (2, 3, 4, 5, 6, 7, 8, 10, 12, 16):
        for parity in (0, 1):
            cumulative = 0
            cs = []
            for j in range(2 * n + 1):
                if j:
                    cumulative += (parity + j) % 2
                cs.append(
                    fmpq(
                        2 ** (2 * j * j + 8 * j + cumulative),
                        3 ** (2 * j * j + 7 * j + cumulative),
                    )
                )
            matrix = fmpq_mat([[cs[i + j] for j in range(n)] for i in range(n)])
            determinant = matrix.det()
            solution = matrix.solve(fmpq_mat([[-cs[i + n]] for i in range(n)]))
            cofactors = [unit(determinant * solution[j, 0]) for j in range(n)] + [
                unit(determinant)
            ]
            check(
                'direct determinant normalization',
                unit(determinant) == abs(vandermonde(n) * residual(parity, n)),
            )
            check(
                'all cofactor columns have Vandermonde divisor',
                all(value % vandermonde(n) == 0 for value in cofactors),
            )

    x, one = fmpz_poly([0, 1]), fmpz_poly([1])

    @cache
    def polynomial_d(parity, n):
        if n < 2:
            return one
        c = 3 if parity == 0 else 5
        a = c if n % 2 == 0 else 8 - c
        numerator = (
            x ** ((n - 1) * a) * polynomial_d(parity, n - 1) ** 2
            - polynomial_d(1 - parity, n - 1) ** 2
        )
        quotient, remainder = divmod(numerator, polynomial_d(parity, n - 2))
        check('polynomial determinant exact division', not remainder)
        return quotient

    @cache
    def polynomial_r(parity, n):
        v = one
        for j in range(1, (n - 1) // 2 + 1):
            v *= (one - x ** (8 * j)) ** (n - 2 * j)
        quotient, remainder = divmod(polynomial_d(parity, n), v)
        check('polynomial Vandermonde divisor', not remainder)
        return quotient

    for n in range(2, 5 if quick else 17):
        a, b = polynomial_r(0, n), polynomial_r(1, n)
        common = a.gcd(b)
        check('finite polynomial residual gcd', common == (x - one) ** (n // 2))
        result = abs(int((a // common).resultant(b // common)))
        check(
            'finite reduced resultant is a power of two',
            result > 0 and result & (result - 1) == 0,
        )
        av, bv = a(fmpq(2, 3)) * 3 ** a.degree(), b(fmpq(2, 3)) * 3 ** b.degree()
        check(
            'homogenized residual values',
            av.q == bv.q == 1 and av.p == residual(0, n) and bv.p == residual(1, n),
        )
        check('coprime integer residual values', gcd(int(av.p), int(bv.p)) == 1)
        print(
            f'periodic polynomial n={n}: gcd=(x-1)^{n // 2}, resultant_v2={result.bit_length() - 1}'
        )

    for p in range(5, 20 if quick else 72):
        if any(p % divisor == 0 for divisor in range(2, isqrt(p) + 1)):
            continue
        h = 2 * pow(3, -1, p) % p
        d = next(k for k in range(1, p) if pow(h, 8 * k, p) == 1)
        cs = [pow(h, 2 * j * j + 7 * j + (j + 1) // 2, p) for j in range(4 * d + 5)]
        matrix = nmod_mat([[cs[i + j] for j in range(2 * d)] for i in range(2 * d)], p)
        check('periodic rank at 2d', int(matrix.det()) % p != 0)
        for n in range(1, 2 * d + 3):
            both = all(
                int(
                    nmod_mat(
                        [[cs[s + i + j] for j in range(n)] for i in range(n)], p
                    ).det()
                )
                % p
                == 0
                for s in (0, 1)
            )
            check('first common zero exactly at 2d+1', both == (n > 2 * d))
        print(f'periodic prime={p}: order(h^8)={d}, rank={2 * d}')
