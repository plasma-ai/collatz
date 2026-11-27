"""Exact finite identities and negative controls; no asymptotic proof audit."""

from __future__ import annotations

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def algebraic_clip_checks():

    def add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def neg(x):
        return (-x[0], -x[1])

    def sign(x):
        a, b = x
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if (a > 0) == (b > 0):
            return 1 if a > 0 else -1
        diff = a * a - 2 * b * b
        require(diff != 0, 'diff != 0')
        return ((diff > 0) - (diff < 0)) * (1 if a > 0 else -1)

    def minimum(xs):
        result = xs[0]
        for x in xs[1:]:
            if sign(add(x, neg(result))) < 0:
                result = x
        return result

    def matrix(t):
        return [[(3, 0), (5, 0)], [add((5, 0), t), add((3, 0), t)]]

    mats = [matrix((1, 0)), matrix((0, -1))]
    delta = (0, 0)
    seen = {delta}
    for _ in range(500):
        t = (1, 0) if sign(delta) <= 0 else (0, -1)
        mat = matrix(t)
        first = minimum([mat[0][0], add(delta, mat[1][0])])
        second = minimum([mat[0][1], add(delta, mat[1][1])])
        actual = add(second, neg(first))
        expected = add(delta, t)
        require(actual == expected, 'actual == expected')
        require(
            sign(add(actual, (0, 1))) >= 0 and sign(add((1, 0), neg(actual))) >= 0,
            'sign(add(actual, (0, 1))) >= 0 and sign(add((1, 0), neg(actual))) >= 0',
        )
        require(actual not in seen, 'actual not in seen')
        seen.add(actual)
        delta = actual

    def value(n):
        z = [(0, 0), (0, 0)]
        for digit in bin(n)[3:]:
            mat = mats[int(digit)]
            z = [minimum([add(z[i], mat[i][j]) for i in range(2)]) for j in range(2)]
        return minimum(z)

    require(
        value(3) == (3, -1) and value(5) == (7, -1),
        'value(3) == (3, -1) and value(5) == (7, -1)',
    )
    return {
        'distinct_projective_states_checked': len(seen),
        'properness_per_edge': 'at least 3-sqrt(2)>1',
        'initial_row': '(0,0)',
        'terminal_column': '(0,0)',
        'failure': [3, 5, '3-sqrt(2)', '7-sqrt(2)'],
    }


def run():
    algebraic_clip_checks()


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        run()
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        ArithmeticError,
        OSError,
    ) as error:
        CHECKER.check('well-formed exact inputs', False, str(error))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
