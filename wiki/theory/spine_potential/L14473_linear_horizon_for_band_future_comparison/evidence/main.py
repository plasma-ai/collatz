"""Certify the finite entropy bounds for L14473 with rational arithmetic.

Run from the repository root with the repository Python environment.
Both modes check all inequalities using only the standard library and tools.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser


def log_bounds(x: F) -> tuple[F, F]:
    """Bound ln x for x >= 1 by a positive series and a geometric tail."""
    y = (x - 1) / (x + 1)
    partial = 2 * sum((y**k / k for k in range(1, 121, 2)), F(0))
    return partial, partial + 2 * y**121 / (121 * (1 - y * y))


L2, U2 = log_bounds(F(2))


def upper(x: F) -> F:
    """Bound log2 x from above for x >= 1."""
    return log_bounds(x)[1] / L2


def main() -> int:
    """Verify the constants and the common explicit onset."""
    evidence_parser('Check the band comparison constants.').parse_args()
    checker = Checker()
    a, b = F('1.5849625007'), F('1.5849625008')
    checker.check('log2 3', a < log_bounds(F(3))[0] / U2 and upper(F(3)) < b)
    lo, hi = F('.21168135'), F('.21168136')
    z = F('1.31607401295')
    w = z + F(1, 10**11)
    checker.check('fourth root', z**4 < 3 < w**4)
    checker.check('D lower', lo < log_bounds((1 + z) / 2)[0] / U2)
    checker.check('D upper', upper((1 + w) / 2) < hi)
    h = F('.571625')
    loss = F('.00003382')
    checker.check('tail cutoff', a * h > F('.906') and h + F(1, 2**32) < F('.572'))
    checker.check('KL increasing', h / (1 - h) > w)
    checker.check('KL slope', F('.572') / F('.428') < 2 * z)
    entropy = (h * log_bounds(1 / h)[0] + (1 - h) * log_bounds(1 / (1 - h))[0]) / U2
    checker.check('KL loss', 1 + hi - h * a / 4 - entropy < loss)

    # Each row bounds G(alpha*c, weight) by the larger endpoint
    # of a tangent at p, using the upper enclosure for alpha.
    rows = (
        ('.25', '.43', '.65446588', '.22924'),
        ('.083', '.57', '.53990460', '.074'),
        ('.513', '.57', '.72883825', '.504'),
        ('.25', '.5', '.63397460', '.225'),
        ('.23721', '.7307', '.58822848', '.20674202'),
        ('.50651', '.7307', '.68168824', '.47604202'),
        ('.3577', '.8923', '.60835559', '.31444202'),
        ('.25', '.2693', '.73494878', '.24658642'),
    )
    for row in rows:
        c, weight, p, bound = map(F, row)
        left = weight * (upper(1 / (1 - p)) - 1)
        right = b * c + weight * (upper(1 / p) - 1)
        checker.check(f'tangent at {p}', max(left, right) < bound)

    checker.check('short suffix', a / 4 - F('.22924') > F('.167'))
    for first, last in (
        ('.074', '.39625'),
        ('.225', '.225'),
        ('.20674202', '.25937642'),
    ):
        rate = F(first) - F(1, 4) + F('.906') * (F(last) - lo) + loss
        checker.check(
            f'rate with first term {first}', F(last) > hi and rate < -F('.0000124')
        )
    checker.check('absorb polynomial', F('.0000004') * 2**32 > 20 * 33)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
