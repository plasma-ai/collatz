"""Finite exact controls for the reduced-model and paid-multiplier split.

Run from the repository root with uv run --no-sync python <this path>.
Default and --quick are identical and take a few seconds. One python-flint
thread, exact rational arithmetic, no private or other evidence imports.
These checks do not supply a cofinal family or a universal exclusion.
"""

from __future__ import annotations

from math import gcd, lcm

from flint import ctx, fmpq, fmpq_poly

from tools import Checker, evidence_parser

ctx.threads = 1
Z = fmpq_poly([0, 1])
ONE = fmpq_poly([1])


def expand(num: fmpq_poly, den: fmpq_poly, length: int) -> list:
    """Compute the formal Taylor coefficients from the exact recurrence."""
    result = []
    for j in range(length):
        result.append(
            (
                num[j]
                - sum(
                    den[i] * result[j - i] for i in range(1, min(j, den.degree()) + 1)
                )
            )
            / den[0]
        )
    return result


def least_clear(polys: list[fmpq_poly]) -> int:
    """Compute the least positive coefficient-clearing integer."""
    return lcm(*(int(c.denominator) for poly in polys for c in poly))


def norm(polys: list[fmpq_poly]) -> fmpq:
    """Sum absolute values of all matrix-entry coefficients."""
    return sum((abs(c) for poly in polys for c in poly), fmpq(0))


def screen(num: fmpq_poly, den: fmpq_poly, d: int, x: int, factor: int) -> bool:
    """Test both divisibility conditions on primitive evaluated integers."""
    bound = max(num.degree(), den.degree())
    q = fmpq(x, d)
    ah, bh = d**bound * num(q), d**bound * den(q)
    if ah.denominator != 1 or bh.denominator != 1 or not bh:
        raise ValueError('integral homogeneous pair required')
    common = gcd(abs(int(ah)), abs(int(bh)))
    alpha, beta = int(ah) // common, int(bh) // common
    return alpha % d == 0 and factor % abs(beta) == 0


def main() -> int:
    """Run the repaired-coefficient, clearing and literal-value controls."""
    evidence_parser(__doc__).parse_args()
    checks = Checker(quiet=True)
    p = fmpq_poly([1, fmpq(1, 2), fmpq(-1, 2), fmpq(-1, 2), 1, 0, 1, -2, 10])
    q = fmpq_poly([1, fmpq(-1, 2), -1, -1, 2, 0, 0, -8, 8])
    x, d, factor, half = 128, 729, 665, 19
    point, root = fmpq(x, d), d * Z - x
    f = 1 + Z * root
    uncorrected = expand(p, q, 21)
    checks.check(
        'twenty binary coefficients and next failure',
        all(
            uncorrected[j] in (uncorrected[j - 1], 2 * uncorrected[j - 1])
            for j in range(1, 20)
        )
        and uncorrected[20] == 640,
    )
    target = fmpq(-56792224815464622671094425, 51045756465846374736159321)
    for slope, after, clearing in (
        (fmpq(0), (985, fmpq(2521, 2)), 2),
        (fmpq(39, 128), (1024, 1046), 256),
        (fmpq(-473, 128), (512, 1970), 256),
    ):
        t = 1 + slope * Z
        pp, qq = t * p, t * q
        values = expand(pp + Z ** (half + 1) * root, qq, 2 * half)
        common = least_clear([ONE, pp - f, qq])
        m = least_clear([t])
        jpoly = m * t
        a, b = 2 * p, 2 * q
        direct = [common * ONE, common * (pp - f), common * qq]
        split = [m * 2 * ONE, jpoly * a - m * 2 * f, jpoly * b]
        checks.check(
            f'primitive split and paid norm {slope}',
            common == clearing == 2 * m
            and direct == split
            and norm(direct) == norm(split)
            and gcd(*(abs(int(c)) for c in jpoly)) == 1,
        )
        checks.check(
            f'full linear correction {slope}',
            values[19:23] == [256, 512, *after]
            and all(
                (qq * fmpq_poly(values) - pp - Z ** (half + 1) * root)[i] == 0
                for i in range(2 * half)
            ),
        )
        checks.check(
            f'next coefficient still fails {slope}',
            values[22] not in (values[21], 2 * values[21]),
        )
        checks.check(
            f'literal value is invariant and negative {slope}',
            qq(point) != 0
            and -fmpq(factor, d) * pp(point) / qq(point) == target
            and target < 0
            and not screen(a, b, d, x, factor),
        )
    for value in (fmpq(13), fmpq(-13), fmpq(13, 2), fmpq(13, 3)):
        # A linear normalized model with precisely the selected literal value.
        pn = 1 - ((d * value + factor) / (factor * point)) * Z
        qn = ONE
        k = least_clear([pn, qn])
        an, bn = k * pn, k * qn
        checks.check(
            f'integrality screen at {value}',
            -fmpq(factor, d) * pn(point) == value
            and screen(an, bn, d, x, factor) == (value.denominator == 1),
        )
        multiplier = 1 - Z / point
        full_p, full_q = multiplier * pn, multiplier * qn
        checks.check(
            f'zero determinant is not rescued by reduction at {value}',
            full_q(point) == full_p(point) == 0
            and qn(point) != 0
            and least_clear([ONE, full_p - f, full_q]) == x * k,
        )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
