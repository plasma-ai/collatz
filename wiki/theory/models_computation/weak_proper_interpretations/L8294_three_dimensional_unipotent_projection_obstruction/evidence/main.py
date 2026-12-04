"""Exact interfaces for the three-dimensional full Jordan projection case."""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def mv(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def counts(n):
    bits = bin(n)[2:]
    return bits.count('1') - 1, bits.count('0'), len(bits.split('0')[0]) - 1


def difference(values, degree):
    for _ in range(degree):
        values = [b - a for a, b in zip(values, values[1:])]
    return values


def trace_tests(checker):
    exact = True
    for vector, row in (([1, 2, 3], [1, 0, 0]), ([2, -1, 1], [0, 1, 0]),
                        ([1, 0, 2], [1, 2, 1]), ([0, 1, -1], [0, 1, -1])):
        product = sum(a * b for a, b in zip(vector, row))
        ell = [Q(x, product) for x in row]
        a = [[Q(int(i == j)) - vector[i] * ell[j] for j in range(3)] for i in range(3)]
        for t in range(10):
            jt = [[Q(1), Q(t), Q(t * (t - 1), 2)], [Q(0), Q(1), Q(t)], [Q(0), Q(0), Q(1)]]
            trace = sum(a[i][j] * jt[j][i] for i in range(3) for j in range(3))
            exact = exact and trace == 2 + t * (a[1][0] + a[2][1]) + Q(t * (t - 1), 2) * a[2][0]
    checker.check('full Jordan projection trace polynomial', exact)


def numeral_tests(checker):
    first = second = third = True
    for j in range(2, 61):
        m = (4 ** j - 1) // 3
        first = first and counts(m) == (j - 1, j - 1, 0)
        first = first and counts(3 * m + 2) == (1, 2 * j - 1, 0)
        m = (20 * 4 ** j - 5) // 3
        second = second and counts(m) == (j + 1, j + 1, 1)
        second = second and counts(3 * m + 2) == (2 * j + 1, 3, 0)
        m = 4 * (4 ** j - 1) // 3
        third = third and counts(m) == (j - 1, j + 1, 0)
        third = third and counts(3 * m + 2) == (2 * j, 1, 2 * j)
    checker.check('first family keeps the initial one-run fixed at one', first)
    checker.check('second family has bounded initial runs on both sides', second)
    checker.check('zero-drift family creates an arbitrarily long initial run', third)


def state_tests(checker):
    formula = True
    quartic = True
    cubic = True
    quadratic = True
    form = [[Q(3), Q(1), Q(1)], [Q(1), Q(3), Q(-1)], [Q(1), Q(-1), Q(3)]]

    def energy(vector):
        return sum(a * b for a, b in zip(vector, mv(form, vector)))

    for seed, alpha, beta, p, q, c, u, v in (
        ([Q(2), Q(-1), Q(3)], Q(1), Q(2), Q(-2), Q(3), Q(1), Q(-1), Q(2)),
        ([Q(1), Q(3), Q(-2)], Q(-1), Q(1, 2), Q(4), Q(-3), Q(2), Q(1), Q(-2)),
        ([Q(0), Q(-2), Q(1)], Q(2), Q(-1), Q(1), Q(2), Q(-1), Q(3), Q(1)),
    ):
        gamma = c + v
        delta = beta * c + q

        def state(n):
            x, y, z = seed
            for bit in bin(n)[3:]:
                if bit == '1':
                    x, y, z = x + y + u, y + z + v, z
                else:
                    x, y, z = x + alpha * z + p, y + beta * z + q, c
            return [x, y, z]

        def odd_power(point, k):
            x, y, z = point
            g = z + v
            return [x + k * (y + u) + Q(k * (k - 1), 2) * g, y + k * g, z]

        for n in range(1, 257):
            before, after = state(n), state(3 * n + 2)
            ones, zeros, initial = counts(n)
            if zeros:
                expected = seed[1] + beta * (seed[2] - c) + gamma * ones + delta * zeros + (seed[2] - c) * initial
                formula = formula and before[1] == expected and before[2] == c
            values = [energy(odd_power(after, k - 1)) - energy(odd_power(before, k)) for k in range(1, 7)]
            leading4 = Q(form[0][0], 4) * ((after[2] + v) ** 2 - (before[2] + v) ** 2)
            quartic = quartic and all(d == 24 * leading4 for d in difference(values, 4))
            if zeros:
                leading3 = gamma * form[0][0] * (after[1] - before[1] - gamma)
                cubic = cubic and all(d == 6 * leading3 for d in difference(values, 3))
                if gamma == 0:
                    leading2 = form[0][0] * ((after[1] + u) ** 2 - (before[1] + u) ** 2)
                    quadratic = quadratic and all(d == 2 * leading2 for d in difference(values, 2))
    checker.check('postzero coordinate formula includes the actual initial run', formula)
    checker.check('global quartic tail coefficient includes the odd translation', quartic)
    checker.check('postzero cubic tail coefficient has the required sign', cubic)
    checker.check('zero quadratic drift leaves the scalar squared comparison', quadratic)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    trace_tests(checker)
    numeral_tests(checker)
    state_tests(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
