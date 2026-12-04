"""Exact nonempty-class test for uniform two-factor Fourier contraction."""

from fractions import Fraction as F

from tools import Checker, evidence_parser


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


def mv(a, x):
    return [sum(t*u for t, u in zip(row, x)) for row in a]


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    r0 = [[1, 0, 0], [0, F(3, 5), F(-4, 5)], [0, F(4, 5), F(3, 5)]]
    r1 = [[F(5, 13), 0, F(12, 13)], [0, 1, 0], [F(-12, 13), 0, F(5, 13)]]
    identity = [[int(i == j) for j in range(3)] for i in range(3)]
    checker.check('exact orthogonal digit maps', all(mm(transpose(r), r) == identity for r in (r0, r1)))
    relative = mm(r0, transpose(r1))
    axis = [F(-3, 2), F(2), F(1)]
    image = mv(transpose(r0), axis)
    cross = [axis[1]*image[2]-axis[2]*image[1], axis[2]*image[0]-axis[0]*image[2], axis[0]*image[1]-axis[1]*image[0]]
    checker.check('relative rotation has the stated axis and nonexceptional angle',
                  mv(relative, axis) == axis and sum(relative[i][i] for i in range(3)) == F(79, 65))
    checker.check('first equality step cannot preserve a relative eigenline',
                  image == [F(-3, 2), F(2), F(-1)] and cross == [-4, -3, 0])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
