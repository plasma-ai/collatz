"""Exact interfaces for the cyclic-odd/idempotent obstruction."""

from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def identity(d):
    return [[Q(int(i == j)) for j in range(d)] for i in range(d)]


def jordan(d):
    out = identity(d)
    for i in range(d - 1):
        out[i][i + 1] = Q(1)
    return out


def mv(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def plus(x, y):
    return [a + b for a, b in zip(x, y)]


def rank(rows):
    rows = [list(row) for row in rows]
    pivot = 0
    for column in range(len(rows[0])):
        selected = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if selected is None:
            continue
        rows[pivot], rows[selected] = rows[selected], rows[pivot]
        scale = rows[pivot][column]
        rows[pivot] = [x / scale for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot:
                factor = rows[i][column]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def differences(values, order):
    for _ in range(order):
        values = [[b - a for a, b in zip(x, y)] for x, y in zip(values, values[1:])]
    return values


def state(n, a, j, theta):
    d = len(a)
    out = theta[:d]
    for bit in bin(n)[3:]:
        b = int(bit)
        out = plus(mv(j if b else a, out), theta[d + d * b:2 * d + d * b])
    return out


def orbit_checks(checker):
    formula_ok = degree_ok = spans_ok = residues_ok = True
    for d in range(1, 6):
        j = jordan(d)
        s = [Q(i - 2, 3) for i in range(d)]
        c1 = [Q(int(i == d - 1)) for i in range(d)]
        values = [s]
        for _ in range(2 * d + 6):
            values.append(plus(mv(j, values[-1]), c1))
        for k, value in enumerate(values):
            expected = []
            for row in range(d):
                initial = sum(Q(comb(k, i)) * s[row + i] for i in range(min(k, d - row - 1) + 1))
                forcing = Q(comb(k, d - row)) if d - row <= k else Q(0)
                expected.append(initial + forcing)
            formula_ok = formula_ok and value == expected
        expected = [Q(1)] + [Q(0)] * (d - 1)
        degree_ok = degree_ok and all(x == expected for x in differences(values, d))
        for parity in (0, 1):
            selected = values[parity:parity + 2 * d + 1:2]
            directions = [[b - a for a, b in zip(selected[0], value)] for value in selected[1:]]
            spans_ok = spans_ok and rank(directions) == d
        for k in range(3, 15, 2):
            q = 2 * ((1 << k) - 1)
            for h in range(6):
                prefix = ((q + 1) << h) - 1
                residues_ok = residues_ok and prefix % 3 == 2
    checker.check("odd binomial polynomial formula in dimensions one through five", formula_ok)
    checker.check("maximal-degree leading vector independent of seed", degree_ok)
    checker.check("both parity-restricted actual prefix families have full affine span", spans_ok)
    checker.check("zero-then-ones prefixes stay in residue two", residues_ok)


def degree_checks(checker):
    source_ok = target_ok = native_ok = True
    for d in range(2, 6):
        j = jordan(d)
        a = identity(d)
        a[-1][-1] = Q(0)
        for parameter in range(3 * d):
            theta = [Q(int(i == parameter)) for i in range(3 * d)]
            source, target = [], []
            for k in range(2, 2 * d + 7):
                n, out = (20 * 4 ** k - 5) // 3, 10 * 4 ** k - 2
                native_ok = native_ok and (3 * n + 1) // 2 == out
                source.append(state(n, a, j, theta))
                target.append(state(out, a, j, theta))
            source_ok = source_ok and all(x == [Q(0)] * d for x in differences(source, d))
            expected = [Q(2 ** d) * theta[-1]] + [Q(0)] * (d - 1)
            target_ok = target_ok and all(x == expected for x in differences(target, d))
    checker.check("native short-run/long-run arithmetic", native_ok)
    checker.check("source degree below dimension on every affine parameter direction", source_ok)
    checker.check("target maximal-degree coefficient on every affine parameter direction", target_ok)


def scalar_checks(checker):
    scalar_ok = True
    for d in range(1, 6):
        j, a = jordan(d), identity(d)
        theta = [Q(i - 3, 5) for i in range(2 * d)] + [Q(0)] * (d - 1) + [Q(1)]
        delta = theta[2 * d - 1]
        u = {n: state(n, a, j, theta)[-1] for n in (1, 4, 5, 14)}
        scalar_ok = scalar_ok and u[5] - u[1] == 1 + delta and u[14] - u[4] == 2 - delta
    checker.check("full-rank scalar comparisons at m=1 and m=4", scalar_ok)


def visibility_control(checker):
    # Dropping cyclicity can leave an ambient expanding block unvisited.
    j = [[Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(1)], [Q(0), Q(0), Q(1)]]
    a = [[Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(0)], [Q(0), Q(1), Q(0)]]
    theta = [Q(0)] * 6 + [Q(1), Q(0), Q(0)]
    unseen = all(state(n, a, j, theta)[1:] == [0, 0] for n in range(1, 257))
    vector = [Q(0), Q(1), Q(1)]
    image = mv(a, mv(j, mv(j, vector)))
    checker.check("a noncyclic actual orbit can miss an ambient expanding mode",
                  unseen and image == [Q(0), Q(3), Q(3)])
    checker.check("the noncyclic control zero matrix is idempotent",
                  all(mv(a, row) == list(row) for row in zip(*a)))


def controls(checker):
    good = True
    for multiplier, sign, cycle in ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])):
        values = [n // 2 if n % 2 == 0 else (multiplier * n + sign) // 2 for n in cycle]
        good = good and values == cycle[1:] + cycle[:1]
    checker.check("bounded control cycles admit constant weak values", good)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    checker = Checker(quiet=True)
    try:
        orbit_checks(checker)
        degree_checks(checker)
        scalar_checks(checker)
        visibility_control(checker)
        controls(checker)
    except (ArithmeticError, ValueError, TypeError, IndexError) as err:
        checker.check("execution", False, str(err))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
