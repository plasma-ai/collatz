"""Reconstruct L5318's degree-46 finite interpolant and check its failure.

Uses only integer and Fraction arithmetic and the repository Checker. A full
run takes a few seconds; no numerical fit or cached output is consumed. The
infinite properness statement is proved on the claim page, not by this sample.
"""

from fractions import Fraction as Q
from functools import cache

from tools import Checker, evidence_parser


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def mul_linear(coefficients, a, b):
    out = [Q(0)] * (len(coefficients) + 1)
    for i, c in enumerate(coefficients):
        out[i] += c * a
        out[i + 1] += c * b
    return out


@cache
def state(n):
    if n == 1:
        return 1, 1
    x, y = state(n // 2)
    return (2 * x, 2 * (x + y)) if n % 2 == 0 else (2 * (x + y), 2 * y)


def shortcut(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def run(checker):
    pairs = [(n, shortcut(n)) for n in range(2, 18)] + [(27, 445), (41, 167)]
    nodes = sorted({1} | {n for pair in pairs for n in pair})
    expected = list(range(1, 18)) + [20, 23, 26, 27, 41, 167, 445]
    checker.check('exact stated finite set', nodes == expected)
    vectors = [state(n) for n in nodes]
    distinct = all(det(u, v) != 0 for i, u in enumerate(vectors) for v in vectors[:i])
    checker.check('pairwise distinct projective directions', distinct)
    if not distinct:
        return
    degree = len(nodes) - 1
    checker.check('readout degree forty-six', 2 * degree == 46)
    polynomials = []
    for i, u in enumerate(vectors):
        coefficients = [Q(1)]
        denominator = 1
        for j, v in enumerate(vectors):
            if i != j:
                coefficients = mul_linear(coefficients, -v[1], v[0])
                denominator *= det(v, u)
        polynomials.append([c / denominator for c in coefficients])
    for coordinate, position in ((0, 0), (1, degree)):
        coefficients = [
            sum(
                vectors[i][coordinate] ** degree * polynomials[i][j]
                for i in range(len(nodes))
            )
            for j in range(len(nodes))
        ]
        checker.check(
            f'coordinate {coordinate} interpolation identity',
            coefficients == [Q(int(j == position)) for j in range(len(nodes))],
        )

    @cache
    def value(n):
        z = state(n)
        result = Q(0)
        for i, u in enumerate(vectors):
            term = Q(1)
            for j, v in enumerate(vectors):
                if i != j:
                    term *= Q(det(v, z), det(v, u))
            result += term * term
        return result

    checker.check(
        'all twenty-four node values equal one', all(value(n) == 1 for n in nodes)
    )
    checker.check(
        'all selected weak comparisons', all(value(n) >= value(m) for n, m in pairs)
    )
    checker.check(
        'strict literal failure thirty-one to forty-seven',
        shortcut(31) == 47 and value(31) < value(47),
    )
    checker.check(
        'first pure-tail failure is k4',
        all(value(2 ** (k + 1) - 1) >= value(3 * 2**k - 1) for k in range(1, 4)),
    )
    # Independently expand both displayed Gram matrices, retaining rational signs.
    for name, a in (('F', ((2, 0), (2, 2))), ('T', ((2, 2), (0, 2)))):
        gram = [
            [
                sum(a[k][i] * a[k][j] for k in range(2)) - (Q(3, 2) if i == j else 0)
                for j in range(2)
            ]
            for i in range(2)
        ]
        checker.check(
            f'{name} Gram lower bound',
            gram[0][0] > 0 and gram[0][0] * gram[1][1] - gram[0][1] ** 2 == Q(1, 4),
        )


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        run(checker)
    except (ValueError, TypeError, ArithmeticError) as error:
        checker.check('exact cardinal construction', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
