"""Check a valid halving certificate and reject an invalid Collatz lift.

The induction proving the general sufficient criterion is on the claim page.
"""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def product(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def leq(a, b):
    return all(
        x <= y for r, s in zip(a, b, strict=True) for x, y in zip(r, s, strict=True)
    )


def valid(matrices, carries, alpha, beta, multiplier, offset, growth):
    d = len(matrices[0])
    identity = [[Q(i == j) for j in range(d)] for i in range(d)]
    f, t = matrices
    if any(
        x < 0 for matrix in matrices + carries + [alpha] for row in matrix for x in row
    ):
        return False
    if not sum(alpha[0]):
        return False
    if growth <= 1 or any(v[0] <= 0 for v in beta):
        return False
    if any(sum(row) < growth for matrix in matrices for row in matrix):
        return False
    if not leq(beta, product(f, beta)) or not leq(
        product(carries[offset], beta), product(t, beta)
    ):
        return False
    for c in range(multiplier):
        word = identity
        for bit in bin(multiplier + c)[3:]:
            word = product(word, matrices[int(bit)])
        if not leq(product(alpha, word), product(alpha, carries[c])):
            return False
        for bit in (0, 1):
            carry, out = divmod(multiplier * bit + c, 2)
            if not leq(
                product(carries[carry], matrices[out]),
                product(matrices[bit], carries[c]),
            ):
                return False
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        identity = [[Q(1), Q(0)], [Q(0), Q(1)]]
        matrices = [[[2 * x for x in row] for row in identity] for _ in range(2)]
        alpha, beta = [[Q(1), Q(0)]], [[Q(1)], [Q(8)]]
        checker.check(
            'bounded halving certificate accepted',
            valid(matrices, [identity], alpha, beta, 1, 0, Q(2)),
        )
        checker.check(
            'same data rejected as Collatz certificate',
            not valid(matrices, [identity] * 3, alpha, beta, 3, 2, Q(2)),
        )
        for multiplier in (1, 3, 5, 7, 9):
            labels = [
                divmod(multiplier * x + c, 2) for x in (0, 1) for c in range(multiplier)
            ]
            checker.check(
                f'carry permutation a={multiplier}',
                sorted(labels) == [(c, x) for c in range(multiplier) for x in (0, 1)],
            )
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as error:
        checker.check('well-formed exact criterion data', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
