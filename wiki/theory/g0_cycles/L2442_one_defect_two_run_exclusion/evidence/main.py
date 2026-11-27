"""Reconstruct L2442's complete finite reduction using exact arithmetic.

Run from the repository root with uv run --no-sync python -O and this path.
Default and --quick perform the same complete checks in a few seconds.
L2921 is a declared premise, not independently reverified by this checker.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
EXPECTED = (
    (13606, 21565, 3335, 2312, 330239),
    (14271, 22619, 3498, 2425, 466862),
    (14936, 23673, 3661, 2538, 796348),
    (15601, 24727, 3824, 2651, 2706899),
    (29872, 47346, 7322, 5076, 398199),
    (30537, 48400, 7485, 5189, 615342),
    (31202, 49454, 7648, 5302, 1353474),
)


def require(ok: bool, label: str) -> None:
    """Report a mathematical obligation without optimized-away assertions."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def logs(q: int) -> tuple[F, F]:
    """Enclose a logarithm by a positive rational series and its tail."""
    lower = sum((F(2, (2 * j + 1) * q ** (2 * j + 1)) for j in range(120)), F(0))
    upper = lower + F(2 * q * q, 241 * q**241 * (q * q - 1))
    return lower, upper


def cycle_value(word: tuple[int, ...]) -> F:
    """Solve the exact rational fixed point of a positive exponent word."""
    n, a = 0, 0
    for e in word:
        n, a = 3 * n + 2**a, a + e
    return F(n, 2**a - 3 ** len(word))


def minimum_census() -> None:
    """Check strict descent for every odd starting value below the threshold."""
    for start in range(3, 65536, 2):
        x, steps = start, 0
        while x >= start and steps < 100:
            z = 3 * x + 1
            x = z // (z & -z)
            steps += 1
        require(x < start, 'complete ordinary minimum census')


def remainder() -> None:
    """Certify all candidate periods and every residual modulus comparison."""
    l2, u2 = logs(3)
    l3, u3 = logs(2)
    low, high = l3 / u2, u3 / l2
    rows = []
    for k in range(1, 32768):
        p, q = k * low, k * high
        require(
            p.numerator // p.denominator == q.numerator // q.denominator,
            'certified floor',
        )
        a = p.numerator // p.denominator + 1
        lower, upper = a * l2 - k * u3, a * u2 - k * l3
        require(lower > 0, 'positive exact defect interval')
        if lower >= F(1, 6500):
            continue
        require(upper < F(1, 6500), 'threshold decision is resolved')
        r, s = 5 * k - 3 * a, 2 * a - 3 * k
        require(r > 0 and s > 0, 'actual positive return counts')
        bound = 197 * (1 + lower) / (4 * lower)
        require(27**s > bound, 'terminal modulus exceeds source bound')
        rows.append((k, a, r, s, bound.numerator // bound.denominator + 1))
    require(tuple(rows) == EXPECTED, 'complete seven-pair remainder')


def branch_checks() -> None:
    """Check literal boundary formulas, height comparisons and comparison cycles."""
    for r in range(1, 9):
        for s in range(1, 9):
            for i in range(r):
                w = (1, 2) * i + (2, 1) + (1, 2) * (r - i - 1) + (1, 2, 2) * s
                if 2 ** sum(w) < 3 ** len(w):
                    continue
                x = cycle_value(w)
                a, b = F(9, 8), F(27, 32)
                d = 1 - a**r * b**s
                u = (F(1, 4) * a ** (r - i - 1) * b**s + F(48, 5) * (1 - b**s)) / d
                require(x + 5 == u, 'literal closed boundary formula')
                require(x + 5 < F(197, 20) / d, 'uniform boundary estimate')
                y = x
                states = [y]
                for exponent in w:
                    y = (3 * y + 1) / 2**exponent
                    states.append(y)
                require(y == x, 'rational control closure')
                if min(states) > F(23, 5):
                    require(
                        min(states) > 3 * x / 4, 'complete source height comparison'
                    )
    for mul, sign, start, word in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        x = start
        for exponent in word:
            z = mul * x + sign
            require(
                z % 2**exponent == 0 and (z // 2**exponent) % 2, 'control valuation'
            )
            x = z // 2**exponent
        require(x == start, 'comparison cycle remains')


def main() -> int:
    """Run every declared exact check and propagate failure."""
    evidence_parser(__doc__).parse_args()
    require(9**3 * 27**2 > 8**3 * 32**2, 'r less than three halves s')
    require(3**2 > 2**3, 'elementary exponential lower bound')
    require(F(3, 4) * 32768 > 18435 + F(17, 3) * 15, 'infinite-tail base')
    require(197 * 6600 < 20 * 65542, 'small-defect threshold')
    minimum_census()
    remainder()
    branch_checks()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
