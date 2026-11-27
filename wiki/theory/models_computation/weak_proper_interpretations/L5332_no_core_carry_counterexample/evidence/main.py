"""Reconstruct the exact singular tensor counterexample from its factors.

The check establishes the displayed equalities, ranks and failed boundary.
The all-readout obstruction is proved on the claim page.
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
    q = s.Rational
    u, x = s.Matrix([q(3, 4), q(5, 4)]), s.Matrix([q(5, 4), q(3, 4)])
    v = s.Matrix([[q(1, 2), q(1, 2)]])
    fr, tr, br = 2 * u * v, 2 * x * v, [u * v, s.eye(2), x * v]
    fa = s.Matrix([[q(3, 2), q(1, 2)], [q(1, 2), q(3, 2)]])
    ta = s.Matrix([[q(13, 8), q(5, 8)], [q(3, 8), q(11, 8)]])
    ba = [
        s.Matrix([[2, 1], [1, 2]]),
        s.Matrix([[q(17, 8), q(9, 8)], [q(7, 8), q(15, 8)]]),
        s.Matrix([[q(9, 4), q(5, 4)], [q(3, 4), q(7, 4)]]),
    ]
    checker.check(
        'reset factor exact carries', all(z == s.zeros(2) for z in slacks(fr, tr, br))
    )
    checker.check(
        'affine factor exact carries', all(z == s.zeros(2) for z in slacks(fa, ta, ba))
    )
    checker.check(
        'positive affine noncommutation',
        fa * ta != ta * fa and all(z > 0 for m in [fa, ta] + ba for z in m),
    )
    checker.check(
        'affine factor fails terminal for every positive column',
        all(z > 0 for z in ba[2] - ta),
    )
    f, t = s.kronecker_product(fr, fa), s.kronecker_product(tr, ta)
    b = [s.kronecker_product(br[c], ba[c]) for c in range(3)]
    checker.check('tensor exact carries', all(z == s.zeros(4) for z in slacks(f, t, b)))
    checker.check(
        'strictly positive digit entries', all(z > 0 for m in (f, t) for z in m)
    )
    checker.check('digit ranks two and two', f.rank() == t.rank() == 2)
    checker.check('carry ranks two four two', [m.rank() for m in b] == [2, 4, 2])
    checker.check(
        'digit images have zero intersection',
        f.row_join(t).rank() == f.rank() + t.rank() == 4,
    )
    checker.check(
        'minimum digit row sum',
        min(sum(m.row(i)) for m in (f, t) for i in range(4)) == q(21, 8),
    )
    checker.check('terminal comparison holds entrywise', all(z >= 0 for z in t - b[2]))
    initial, left = s.Matrix([[1, 0, 0, 0]]), s.ones(1, 4)
    checker.check(
        'initial B1 comparison fails for e1',
        any(z < 0 for z in initial * b[1] - initial * f * f),
    )
    checker.check(
        'common positive left eigenvector of eigenvalue four',
        left * f == 4 * left and left * t == 4 * left,
    )
    families = True
    for k in range(2, 21):
        value = 2**k - 1
        for j in range(k):
            families &= value % 2 == 1 and value == 3**j * 2 ** (k - j) - 1
            value = (3 * value + 1) // 2
        families &= value == 3**k - 1
    checker.check('nineteen exact finite odd-prefix families', families)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        run(checker)
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as error:
        checker.check('well-formed rational counterexample', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
