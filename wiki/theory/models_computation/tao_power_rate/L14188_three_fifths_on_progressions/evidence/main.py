"""Check the finite comparisons in the three-fifths progression count.

From the repository root run
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/evidence/main.py
Allow one minute. Both modes replay the paper's eleven-gap ternary certificate,
check the empty count on 138 through 153 and use exact rational enclosures
for the thirteen intervals and seven matching stages. The only dependencies
are the repository tools, paper/checks/check_rates.py and the standard library.
These checks give neither an asymptotic count nor an effective threshold.
"""

from __future__ import annotations

import subprocess
import sys
from fractions import Fraction as F
from math import ceil, factorial
from pathlib import Path

from tools import Checker, evidence_parser

# Each row gives the next right endpoint, intercept and slope magnitude.
# The first intercept rounds up only for the high-slope test.
ROWS = (
    (22, 369071, 0),
    (30, 369000, 550),
    (60, 402000, 1400),
    (80, 383000, 1100),
    (100, 370000, 920),
    (110, 360000, 817),
    (125, 349000, 717),
    (150, 335000, 600),
    (200, 309000, 430),
    (320, 274000, 270),
    (500, 170000, 0),
    (600, 120000, 0),
    (1000, 100000, 0),
)


def log_bounds(x: F) -> tuple[F, F]:
    """Enclose the natural logarithm by integrating a geometric series."""
    if not 1 <= x <= 3:
        raise ValueError('Logarithm outside [1,3]')
    t = (x - 1) / (x + 1)
    lower = sum(2 * t**j / j for j in range(1, 49, 2))
    return lower, lower + 2 * t**49 / (49 * (1 - t**2))


L2, U2 = log_bounds(F(2))
L3, U3 = log_bounds(F(3))
P, B, H = F(3, 5), F(23, 50), F(9, 28)
THETA = F('1.58496250')
GOAL = F('.029049406')
DELTA = 1 - P * THETA
BASE = F('.05004446') - GOAL
CHI = F('.48807710')
A = F('.43582977')


def rate(q: F) -> tuple[F, F]:
    """Enclose 1 minus binary entropy using two nonnegative logarithms."""
    a, b = log_bounds(2 * q)
    c, d = log_bounds(4 * (1 - q))
    return (
        (q * a + (1 - q) * c) / U2 - (1 - q),
        (q * b + (1 - q) * d) / L2 - (1 - q),
    )


def width(q: F) -> F:
    """Return the binary half exponent."""
    return q * (1 - q) / (q**2 + (1 - q) ** 2)


def middle(z: F, slope: F) -> F:
    """Bound the middle slack from below using an upper bound on 3**slope."""
    x = slope * U3
    if not 0 <= x < F(1, 2):
        raise ValueError('Exponential outside [0,1/2)')
    upper = sum(x**j / factorial(j) for j in range(17)) + F(2, 2**17 * factorial(17))
    v = F(ceil(upper * 10**14), 10**14)
    if not 1 <= v < F(8, 5):
        raise ValueError('Exponential outside the concavity range')
    g = 1 + THETA * P * slope - log_bounds(1 + v)[1] / L2 - GOAL
    return g + z * (v / (1 + v**2) - B)


def high(left: F, right: F, v: F, u: F) -> bool:
    """Check the binary intercept and the two high lines at their crossing."""
    k = 1 - H / A
    a0, a1 = BASE - v * DELTA, u * DELTA + H - B
    intercept = min(a0 + z * (a1 + A - H) for z in (left, right))
    # Multiply the ternary slack at y = k*z/(1-k*z) by 1-k*z.
    linear = a1 + k * (CHI - v - a0)
    quadratic = k * (u + H - a1)
    if quadratic <= 0:
        return False
    z = min(right, max(left, -linear / (2 * quadratic)))
    return intercept > 0 and a0 + z * (linear + quadratic * z) > 0


def main() -> int:
    """Replay the digit input and check the rational inequalities."""
    evidence_parser(__doc__ or 'Check the three-fifths count.').parse_args()
    chk = Checker()
    # Run the paper's assertions in a fresh interpreter even under python -O.
    paper = Path(__file__).resolve().parents[6] / 'paper' / 'checks'
    subprocess.run(  # noqa: S603
        [sys.executable, '-I', '-B', paper / 'check_rates.py'],
        check=True,
    )
    chk.check(
        'ternary exponent', F(174, 143) < F(28, 23) and 2 / F(28, 23) - 1 == 2 * H
    )

    # A finite progression need not have even one passing final count.
    counts = []
    for start in range(138, 154):
        x, count = start, 0
        for _ in range(7):
            count += x % 2
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        counts.append(count)
    chk.check('empty final count at m=4', max(counts) == 4 < 7 * P)

    upper = THETA + F('1e-8')
    chk.check('binary logarithm of three', THETA < L3 / U2 < U3 / L2 < upper)
    chk.check(
        'critical entropy and width',
        rate(1 / upper)[0] > BASE + GOAL and width(1 / THETA) > A > H,
    )
    chk.check(
        'critical slope', log_bounds(1 / (upper - 1))[0] / U3 > CHI > F('.369071')
    )
    lo, hi = log_bounds(F(3, 2))
    initial_lower = lo / U3
    chk.check('initial slope', F('.1') < initial_lower < hi / L3 < F('.369071'))
    chk.check('concavity range', U3 < 2 and F('.369071') * U3 < F(1, 2))
    lo, hi = rate(P)
    chk.check(
        'target and terminal exponent',
        hi < GOAL
        and F('.9462048045') < 1 - hi / (1 - B) < 1 - lo / (1 - B) < F('.9462048046'),
    )
    a = width(P)
    chk.check('initial middle interval', a == F(6, 13) and a - B == F(1, 650))
    margin = F(999, 1000) * a - F(23, 27) * (1 - a) / (1 - a**7)
    chk.check(
        'seven matching stages',
        margin > F('.00033')
        and 2 * THETA * P > 1
        and upper * P < 1
        and 1 - F(50, 27) * DELTA > 0,
    )

    for y in (F(-1), F(-1, 2)):
        low = 2 - upper - (1 + y) / THETA + F(4, 5) * (1 + y) - B
        chk.check(f'low slope at {y}', low > GOAL + (y + DELTA) / 10)
    q = F('.59')
    slope = log_bounds(q / (1 - q))[0] / U3
    chk.check(
        'last high interval',
        width(q) > B
        and slope - F('.4') * width(q) > F('.1')
        and 1 - log_bounds(1 / (1 - q))[1] / L2 + slope > GOAL + DELTA / 10,
    )

    left = F(0)
    for end, intercept, magnitude in ROWS:
        right, v, u = F(end, 1000), F(intercept, 10**6), F(magnitude, 1000)
        chk.check(
            f'interval ending at {right}',
            left < right
            and u >= 0
            and F('.1') <= v - u * right <= v - u * left <= F('.369071'),
        )
        if left:
            step = (right - left) / 32
            grid = (left + j * step for j in range(33))
            lower = min(middle(z, v - u * z) for z in grid) - u * step**2 / 4
            chk.check(
                f'middle through {right}',
                v - u * left <= initial_lower and lower > F('4e-6'),
            )
        else:
            chk.check('rounding on the first interval', v == F('.369071') and u == 0)
        if right <= P:
            chk.check(f'high through {right}', high(left, right, v, u))
        else:
            chk.check('high bias switch', left == P and v == F('.1') and u == 0)
        left = right
    chk.check('full coverage', len(ROWS) == 13 and left == 1)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
