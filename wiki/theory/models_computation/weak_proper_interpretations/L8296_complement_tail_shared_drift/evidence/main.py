"""Exact modulo-five complement-tail counterexample."""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def apply(vector, bit):
    result = [Q(0) for _ in range(5)]
    for r, value in enumerate(vector):
        result[(2*r + 1-bit) % 5] = value
    return result


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    basis = [[Q(int(i == r)) for i in range(5)] for r in range(5)]
    v = basis[0]
    checker.check('both digit maps are permutations',
                  all(sorted((2*r+1-b) % 5 for r in range(5)) == list(range(5)) for b in (0, 1)))
    checker.check('odd fixed drift is not zero-fixed', apply(v, 1) == v and apply(v, 0) != v)
    checker.check('all ten residue induction transitions',
                  all(apply(basis[r], 1-b) == basis[(2*r+b) % 5] for r in range(5) for b in (0, 1)))
    checker.check('multiplication three preserves the zero residue exactly',
                  all(int(r == 0) == int((3*r) % 5 == 0) for r in range(5)))
    centered = [x-Q(1, 5) for x in v]
    checker.check('centered drift is nonzero and remains a counterexample',
                  dot(centered, centered) > 0 and sum(centered) == 0
                  and apply(centered, 1) == centered and apply(centered, 0) != centered)
    direct = scalar = True
    for h in range(2048):
        out, out_centered = v, centered
        for bit in bin(h)[2:]:
            out = apply(out, 1-int(bit))
            out_centered = apply(out_centered, 1-int(bit))
        direct = direct and out == basis[h % 5]
        scalar = scalar and dot(centered, out_centered) == int(h % 5 == 0)-Q(1, 5)
    checker.check('actual finite numeral induction replay', direct)
    checker.check('centered scalar formula', scalar)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
