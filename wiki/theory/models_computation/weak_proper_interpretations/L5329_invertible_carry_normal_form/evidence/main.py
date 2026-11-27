"""Check carry algebra, polynomial normal form and a nontrivial finite phase.

All calculations use exact symbolic or rational arithmetic. These are finite
algebra checks, not a replacement for the universal normal-form proof.
"""

import sympy as s

from tools import Checker, evidence_parser


def slacks(f, t, b):
    a, c, e = b
    return [
        f * a - a * f,
        f * c - a * t,
        f * e - c * f,
        t * a - c * t,
        t * c - e * f,
        t * e - e * t,
    ]


def run(checker):
    f = s.Matrix(2, 2, s.symbols('f:4'))
    t = s.Matrix(2, 2, s.symbols('t:4'))
    b = [s.Matrix(2, 2, s.symbols(f'b{k}_0:4')) for k in range(3)]
    total = sum(slacks(f, t, b), s.zeros(2))
    bs = sum(b, s.zeros(2))
    checker.check(
        'symbolic sum of six carry slacks',
        s.simplify(total - (f + t) * bs + bs * (f + t)) == s.zeros(2),
    )

    a, d, x, y, p, q = s.symbols('a d x y p q', nonzero=True)
    k = (p - q) / (a - d)
    left = k * (a * x - (a - d) * y) / d
    right = k * (a * y - (a - d) * x) / d
    checker.check(
        'two-state diagonal ratio relation',
        s.factor(left - right - k * (2 * a - d) * (x - y) / d) == 0,
    )
    residual = (a * k * (x + y) / 2 + x * q - p * y - d * x * k).subs(d, 2 * a)
    checker.check(
        'two-state carry ratio relation',
        s.factor(residual - (3 * p - q) * (x - y) / 2) == 0,
    )

    f = s.diag(1, 2, 4)
    t = s.Matrix([[1, 1, 1], [0, 2, 4], [0, 0, 4]])
    b = [s.Matrix([[1, c, c * c], [0, 3, 6 * c], [0, 0, 9]]) for c in range(3)]
    u = f.inv() * t
    checker.check(
        'polynomial representation exact carries',
        all(z == s.zeros(3) for z in slacks(f, t, b)),
    )
    checker.check('binary conjugacy', f.inv() * u * f == u**2)
    checker.check('ternary conjugacy', b[0].inv() * u * b[0] == u**3)
    words_match = True
    for n in range(1, 257):
        product = s.eye(3)
        bits = bin(n)[3:]
        for bit in bits:
            product *= f if bit == '0' else t
        words_match &= product == f ** len(bits) * u ** (n - 2 ** len(bits))
    checker.check('256 exact canonical products', words_match)

    def permutation(multiplier, shift=0):
        result = s.zeros(5)
        for j in range(5):
            result[(multiplier * j + shift) % 5, j] = 1
        return result

    u = permutation(1, 1)
    f = 2 * permutation(3)
    t = f * u
    b = [permutation(2) * u**c for c in range(3)]
    checker.check(
        'fifth-root representation exact carries',
        all(z == s.zeros(5) for z in slacks(f, t, b)),
    )
    checker.check('nontrivial fifth-root phase', u**5 == s.eye(5) and u != s.eye(5))
    checker.check(
        'phase binary and ternary conjugacies',
        f.inv() * u * f == u**2 and b[0].inv() * u * b[0] == u**3,
    )
    prefixes_match = True
    for length in range(1, 9):
        for residue in range(5):
            multiplier = ((residue + 1) * pow(2**length, -1, 5)) % 5 + 5
            start = 2**length * multiplier - 1
            value = start
            for _ in range(length):
                prefixes_match &= value % 2 == 1
                value = (3 * value + 1) // 2
            expected = (
                pow(3, length, 5) * pow(pow(2, length, 5), -1, 5) * (residue + 1) - 1
            ) % 5
            prefixes_match &= (
                start % 5 == residue
                and value == 3**length * multiplier - 1
                and value % 5 == expected
            )
    checker.check('forty independent residue and odd-prefix cases', prefixes_match)
    m, n = s.diag(2, 1), s.Matrix([[0, 1], [0, 0]])
    checker.check('reducible strict nonnegative commutator', m * n - n * m == n)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        run(checker)
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as error:
        checker.check('well-formed exact algebra', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
