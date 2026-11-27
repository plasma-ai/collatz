"""Check L5317's rational model, finite steps and exact spectral failure.

Arithmetic is Fraction and Q(sqrt(30403)); no floating-point solver is used.
The complete deterministic run takes a few seconds and checks the model only,
not the universal spectral-limit theorem L5316. Run from the repository root.
"""

import json
from fractions import Fraction as Q
from functools import cache
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
RADICAND = 30403


def matvec(a, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in a)


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def positive(a):
    return a[0][1] == a[1][0] and a[0][0] > 0 and a[0][0] * a[1][1] > a[0][1] ** 2


def subtract_identity(a, scalar):
    return tuple(
        tuple(a[i][j] - (scalar if i == j else 0) for j in range(2)) for i in range(2)
    )


def qadd(x, y):
    return x[0] + y[0], x[1] + y[1]


def qmul(x, y):
    return x[0] * y[0] + RADICAND * x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def qscale(a, x):
    return a * x[0], a * x[1]


def qsign(x):
    a, b = x
    if not a:
        return (b > 0) - (b < 0)
    if not b:
        return (a > 0) - (a < 0)
    if (a > 0) == (b > 0):
        return 1 if a > 0 else -1
    difference = a * a - RADICAND * b * b
    return ((a > 0) - (a < 0)) * ((difference > 0) - (difference < 0))


def shortcut(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def run(checker):
    data = json.loads((HERE / 'assets' / 'model.json').read_text())
    matrices = []
    for name in ('F', 'T', 'H'):
        raw = data[name]
        if len(raw) != 2 or any(len(row) != 2 for row in raw):
            raise ValueError(f'{name} is not two by two')
        matrices.append(tuple(tuple(Q(x) for x in row) for row in raw))
    f, t, h = matrices
    initial = tuple(Q(x) for x in data['initial'])
    checker.check('stated initial vector', initial == (1, 0))
    for name, a in (('F', f), ('T', t)):
        gram = matmul(tuple(zip(*a, strict=True)), a)
        checker.check(
            f'{name} Gram minus five quarters identity',
            positive(subtract_identity(gram, Q(5, 4))),
        )
    checker.check(
        'H minus one tenth identity', positive(subtract_identity(h, Q(1, 10)))
    )

    @cache
    def state(n):
        if n == 1:
            return initial
        return matvec(f if n % 2 == 0 else t, state(n // 2))

    def value(n):
        z = state(n)
        return sum(a * b for a, b in zip(z, matvec(h, z), strict=True))

    checker.check(
        'literal sources two through eighteen',
        all(value(n) >= value(shortcut(n)) for n in range(2, 19)),
    )
    checker.check('first failure is nineteen to twenty-nine', value(19) < value(29))
    checker.check(
        'long endpoint twenty-seven to four-forty-five fails', value(27) < value(445)
    )
    checker.check(
        'long endpoint forty-one to one-sixty-seven fails', value(41) < value(167)
    )
    checker.check(
        'pure prefix first hundred finite tests',
        all(value(2 ** (k + 1) - 1) >= value(3 * 2**k - 1) for k in range(1, 101)),
    )

    mu = (Q(1, 50), Q(1, 100))
    other = (Q(1, 50), Q(-1, 100))
    ell = ((Q(-98), Q(0)), (Q(-87), Q(1)))
    checker.check('mu positive', qsign(mu) > 0)
    checker.check(
        'strictly dominant modulus',
        qsign(qadd(qmul(mu, mu), qscale(-1, qmul(other, other)))) > 0,
    )
    trace = t[0][0] + t[1][1]
    determinant = t[0][0] * t[1][1] - t[0][1] * t[1][0]
    checker.check(
        'both characteristic roots',
        all(
            qadd(qadd(qmul(r, r), qscale(-trace, r)), (determinant, Q(0))) == (0, 0)
            for r in (mu, other)
        ),
    )
    checker.check(
        'left eigenvector identity',
        all(
            qadd(qscale(t[0][j], ell[0]), qscale(t[1][j], ell[1])) == qmul(mu, ell[j])
            for j in range(2)
        ),
    )

    def projection(n):
        z = state(n)
        return qadd(qscale(z[0], ell[0]), qscale(z[1], ell[1]))

    def spectral_gap(m):
        left, right = projection(m), projection(3 * m + 2)
        return qadd(
            qmul(qmul(mu, mu), qmul(left, left)), qscale(-1, qmul(right, right))
        )

    expected = (Q(1367743837271137, 62500000000), Q(-3139352390147, 25000000000))
    gap = spectral_gap(2)
    checker.check('stated quadratic-field expression', gap == expected)
    checker.check('exact spectral failure at prefix two', qsign(gap) < 0)
    checker.check(
        'prefix one does not fail this leading test', qsign(spectral_gap(1)) >= 0
    )
    checker.check(
        'tail family no failure before k112',
        all(
            value(3 * 2**k - 1) >= value(shortcut(3 * 2**k - 1)) for k in range(1, 112)
        ),
    )
    n = 3 * 2**112 - 1
    checker.check('tail family failure at k112', value(n) < value(shortcut(n)))
    print(f'Exact finite failing pair at k=112: {n} -> {shortcut(n)}')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        run(checker)
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as error:
        checker.check('well-formed exact witness and computations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
