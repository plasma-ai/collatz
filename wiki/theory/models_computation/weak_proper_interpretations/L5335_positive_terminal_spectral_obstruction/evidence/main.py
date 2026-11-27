"""Exact finite identities and negative controls; no asymptotic proof audit."""

from __future__ import annotations

from fractions import Fraction as Q

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def ap_checks():
    rows = []
    for n in (8, 12, 16):
        weights = [n + 2 * x.bit_count() for x in range(2**n)]
        require(sum(weights) == 2 * n * 2**n, 'sum(weights) == 2 * n * 2 ** n')
        for q in (3, 9, 27):
            for lo, hi in ((Q(0), Q(1)), (Q(1, 3), Q(2, 3)), (Q(1, 4), Q(7, 8))):
                left = (lo.numerator * 2**n + lo.denominator - 1) // lo.denominator
                right = (hi.numerator * 2**n + hi.denominator - 1) // hi.denominator
                total = sum(weights[left:right])
                picked = sum(
                    weights[x] for x in range(left, right) if (2**n + x + 1) % q == 0
                )
                err = abs(Q(picked, 2 * 2**n * n) - Q(total, 2 * 2**n * n * q))
                rows.append(
                    {
                        'N': n,
                        'Q': q,
                        'I': [str(lo), str(hi)],
                        'relative_error': str(err),
                    }
                )
        require(
            Q(3 * 2**n, n * 2**n) == Q(3, n), 'Q(3 * 2 ** n, n * 2 ** n) == Q(3, n)'
        )
        peak = max(Q(row['relative_error']) * 2**n for row in rows if row['N'] == n)
        require(
            peak == {8: Q(3, 4), 12: Q(13, 18), 16: Q(17, 24)}[n],
            'exact AP discrepancy on the declared finite grid',
        )
    return rows


def boundary_checks():
    import sympy as s

    def carry(f, t, b):
        b0, b1, b2 = b
        return (
            b0 * f - f * b0,
            b0 * t - f * b1,
            b1 * f - f * b2,
            b1 * t - t * b0,
            b2 * f - t * b1,
            b2 * t - t * b2,
        )

    nil = s.Matrix([[0, 1], [0, 0]])
    require(
        nil != s.zeros(2) and nil * nil == s.zeros(2),
        'nonzero nilpotent carry sum boundary',
    )
    require(
        all(x == s.zeros(2) for x in carry(2 * s.eye(2), 2 * s.eye(2), (nil,) * 3)),
        'nilpotent exact carries',
    )
    f = s.diag(2, 2)
    t = s.diag(3, 2)
    b = s.diag(0, 1)
    v = s.Matrix([1, 0])
    require(
        all(x == s.zeros(2) for x in carry(f, t, (b,) * 3)),
        'unobserved carries commute exactly',
    )
    require(
        (f + t) * v == 5 * v and b * v == s.zeros(2, 1),
        'nonzero carry vanishes on Perron mode',
    )
    m = s.Matrix([[8, 1, 0], [0, 1, 4], [0, 0, 4]])
    u = s.Matrix([[1, s.Rational(1, 7), s.Rational(1, 7)]])
    require(u * m == 8 * u, 'full-order coordinate can have subcritical local radius')

    def value(n):
        return 1 + (n if n % 3 == 0 else 0)

    require(
        all(
            value(n) >= value(n // 2 if n % 2 == 0 else (3 * n + 1) // 2)
            for n in range(2, 10000)
        ),
        'zero-terminal weak series finite check',
    )

    def phase(n):
        return int(n % 3 == pow(2, n.bit_length() - 1, 3))

    require(
        all(phase(2 * n) == phase(n) for n in range(1, 1000)),
        'even weakness retains length-residue phase',
    )
    require(
        (5 * 7 + 1) // 2 == 18 and 18 // 2 == 9,
        'five multiplier finite-prefix negative control',
    )


def run():
    ap_checks()
    boundary_checks()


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
