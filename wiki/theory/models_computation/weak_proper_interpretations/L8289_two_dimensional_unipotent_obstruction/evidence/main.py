"""Exact finite interfaces for the two-dimensional unipotent obstruction."""

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def mv(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def trace(a):
    return a[0][0] + a[1][1]


def word(bits, a):
    j = [[Q(1), Q(1)], [Q(0), Q(1)]]
    out = [[Q(1), Q(0)], [Q(0), Q(1)]]
    for bit in bits:
        out = mm(j if bit == "1" else a, out)
    return out


def zero_count(n):
    return n.bit_length() - n.bit_count()


def matrix_checks(checker):
    formula_ok = True
    for entries in product((-2, -1, 1, 2), repeat=4):
        a = [[Q(entries[0]), Q(entries[1])], [Q(entries[2]), Q(entries[3])]]
        tau, delta, lower = trace(a), det(a), a[1][0]
        for r in (2, 4, 6):
            left = word("1" * r + "0", a)
            right = word("1" * (r - 1) + "00", a)
            formula_ok = formula_ok and (
                trace(left) == tau + r * lower and det(left) == delta
                and trace(right) == tau * tau - 2 * delta + (r - 1) * tau * lower
                and det(right) == delta * delta
            )
    checker.check("exact long-block trace and determinant formulas", formula_ok)
    f = [[Q(0), Q(1, 2)], [Q(-2), Q(1)]]
    left, right = word("00101", f), word("01111", f)
    checker.check("exceptional five-bit products",
                  trace(left) == 2 and trace(right) == -7 and det(left) == det(right) == 1)
    checker.check("exceptional multiplication-three transition", 3 * 5 % 31 == 15)

    conjugacy_ok = True
    for diagonal in (Q(-7, 3), Q(0), Q(1, 2), Q(5)):
        a = [[diagonal, (1 - diagonal + diagonal * diagonal) / 2],
             [Q(-2), 1 - diagonal]]
        shear = [[Q(1), diagonal / 2], [Q(0), Q(1)]]
        inverse = [[Q(1), -diagonal / 2], [Q(0), Q(1)]]
        conjugacy_ok = conjugacy_ok and mm(mm(shear, a), inverse) == f
    checker.check("all tested exceptional representatives conjugate by a shear", conjugacy_ok)


def digit_checks(checker):
    count_ok = [(h.bit_count(), (3 * h).bit_count()) for h in (5, 23, 11)] == [(2, 4), (4, 3), (3, 2)]
    checker.check("three scalar coefficient count pairs", count_ok)
    separated_ok = monotone_ok = True
    for t in range(2, 81):
        low = (1 << t) - 1
        monotone_ok = monotone_ok and low.bit_count() == (3 * low).bit_count() == t
        h = (23 << (t + 10)) + (23 << (t + 3)) + low
        separated_ok = separated_ok and h.bit_count() == t + 8 and (3 * h).bit_count() == t + 6
    checker.check("monotone square-drift count family", monotone_ok)
    checker.check("opposing separated count family through t=80", separated_ok)
    zero_ok = True
    for h in range(1, 256):
        for extra in (3, 5, 8):
            n = (3 * h + 1).bit_length() + extra
            m = (1 << n) - (h + 1)
            zero_ok = zero_ok and (
                zero_count(m) == h.bit_count()
                and zero_count(3 * m + 2) == 1 + (3 * h).bit_count()
            )
    checker.check("actual initial-zero count in the linear-odd family", zero_ok)
    checker.check("triangular scalar contradiction at m=1 and m=4",
                  (zero_count(5) - zero_count(1), (5).bit_count() - (1).bit_count()) == (1, 1)
                  and (zero_count(14) - zero_count(4), (14).bit_count() - (4).bit_count()) == (-1, 2))


def coordinate_checks(checker):
    form = [[Q(2), Q(1, 3)], [Q(1, 3), Q(3)]]
    maps_ok = readout_ok = positive_ok = completed_ok = True
    for b, u, a, c, p in product((Q(2), Q(-3, 2)), (Q(0), Q(7, 3)),
                                 (Q(-2), Q(3, 2)), (Q(1), Q(-1, 3)), (Q(0), Q(5))):
        alpha = form[0][0] * b * b
        cross = -form[0][1] * b * u
        k = cross * cross / alpha + 1
        matrix = [[alpha, cross], [cross, form[1][1] * b * b + k]]
        linear = [form[0][1] * b * b, -form[1][1] * b * u]
        determinant = det(matrix)
        positive_ok = positive_ok and alpha > 0 and determinant > 0
        inverse = [[matrix[1][1] / determinant, -cross / determinant],
                   [-cross / determinant, alpha / determinant]]
        shift = mv(inverse, linear)
        constant = form[1][1] * u * u - k - sum(x * y for x, y in zip(shift, mv(matrix, shift)))
        for t, epsilon in product((Q(-7, 2), Q(0), Q(5, 3)), (Q(-1), Q(1))):
            x, y = b * t * epsilon, b * epsilon - u
            odd = [x + y + u, y]
            even = [a * x + c * y + p, -y - 2 * u]
            mapped_odd = [odd[0] * epsilon / b, (odd[1] + u) / b]
            mapped_even = [even[0] * (-epsilon) / b, (even[1] + u) / b]
            maps_ok = maps_ok and mapped_odd == [t + 1, epsilon]
            maps_ok = maps_ok and mapped_even == [-a * t - c - (p - c * u) * epsilon / b, -epsilon]
            old = form[0][0] * x * x + 2 * form[0][1] * x * y + form[1][1] * y * y
            new = (alpha * t * t + 2 * form[0][1] * b * b * t + 2 * cross * t * epsilon
                   + form[1][1] * b * b * epsilon * epsilon - 2 * form[1][1] * b * u * epsilon
                   + form[1][1] * u * u)
            readout_ok = readout_ok and old == new
            shifted = [t + shift[0], epsilon + shift[1]]
            completed_ok = completed_ok and old == sum(v * w for v, w in zip(shifted, mv(matrix, shifted))) + constant
    checker.check("two-cycle state change on both phases", maps_ok)
    checker.check("quadratic readout preserved on reached phases", readout_ok)
    checker.check("added phase square makes the form positive definite", positive_ok)
    checker.check("completed-square readout differs only by a constant", completed_ok)


def controls(checker):
    def step(n, multiplier, sign):
        return n // 2 if n % 2 == 0 else (multiplier * n + sign) // 2
    good = True
    for multiplier, sign, cycle in ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])):
        good = good and [step(n, multiplier, sign) for n in cycle] == cycle[1:] + cycle[:1]
    checker.check("bounded controls still admit constant weak values", good)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    checker = Checker(quiet=True)
    try:
        matrix_checks(checker)
        digit_checks(checker)
        coordinate_checks(checker)
        controls(checker)
    except (ArithmeticError, ValueError, TypeError, IndexError) as err:
        checker.check("execution", False, str(err))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
