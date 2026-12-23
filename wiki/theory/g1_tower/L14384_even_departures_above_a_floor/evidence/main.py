"""Check the mantissa return census at floor 2^71 in L14384.

Run from the repository root with
uv run --no-sync python wiki/theory/g1_tower/L14384_even_departures_above_a_floor/evidence/main.py

Both modes cover odd counts from 1 through 10^12 in about a second by
lattice enumeration with rational log intervals. They check both sides
of the quadratic cutoff. The program uses the standard library and the
repository checker. It does not test orbit realizability or the proof
of the rotation estimate.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import ceil, floor, gcd

from tools import Checker, evidence_parser

X = 2**71
LIMIT = 10**12
Q = 79335
W = F(1, 10**7)
B = F(26, 100) * (Q + 1) + 1


def log_bounds(x: int) -> tuple[F, F]:
    """Use the first 80 terms of the odd power series for ln(x)."""
    z = F(x - 1, x + 1)
    low = 2 * sum(z**i / i for i in range(1, 160, 2))
    return low, low + 2 * z**161 / (161 * (1 - z**2))


def below(left: tuple[F, F], right: tuple[F, F]) -> bool:
    """Require a strict separation in whichever direction holds."""
    if left[1] < right[0]:
        return True
    if right[1] < left[0]:
        return False
    raise ArithmeticError('Overlapping intervals in a census comparison')


def main() -> int:
    """Classify all possible ceiling pairs without scanning 10^12 counts."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    theta_lo, theta_hi = c / b, d / a

    # Check the grid condition directly for log2(3/2).
    p = 46408
    chk.check('Reduced rotation fraction', gcd(p, Q) == 1)
    chk.check(
        'Grid error below one cell in Q steps',
        -1 < Q * (Q * (theta_lo - 1) - p)
        and Q * (Q * (theta_hi - 1) - p) < 1,
    )

    # Bound the right side of the rotation test after division by X.
    def rotation(k: int) -> tuple[F, F]:
        """Bound the two log terms and the smoothing factor separately."""
        low = (1 / (6 * b) + F(1, Q) + B / (3 * W * X * b)) * k + B
        high = (1 / (6 * a) + F(1, Q) + B / (3 * W * X * a)) * k + B
        return low / (X * (1 - W * a / 2)), high / (X * (1 - W * b / 2))

    cutoff = 10_927_363_979
    chk.check('Quadratic test at cutoff', 57 * cutoff * rotation(cutoff)[1] < a)
    k = cutoff + 1
    chk.check('Next count fails quadratic test', 57 * k * rotation(k)[0] > b)

    # Each ceiling pair is u times the first column plus v times the second.
    p1, q1 = 217976794617, 137528045312
    p2, q2 = 1193652440098, 753110839881
    chk.check('Unimodular basis', abs(p1 * q2 - p2 * q1) == 1)
    step = F(1, X + 1)
    step_lo = step - step**2 / 2
    chk.check('Zero slack throughout', (LIMIT * theta_hi + 1) * step < a)
    chk.check('Ceiling gap bound', theta_hi < 3 * a)
    err = max(abs(p1 - q1 * theta_lo), abs(p1 - q1 * theta_hi))
    v_max = floor(q1 * F(3 * LIMIT, X) + LIMIT * err)
    chk.check('Range of the second coefficient', v_max <= 177 < p1)

    initial = set()
    free = set()
    retained = set()
    for v in range(-v_max, v_max + 1):
        u_min = ceil(F(1 - v * q2, q1))
        u_max = floor(F(LIMIT - v * q2, q1))
        for u in range(u_min, u_max + 1):
            k = u * q1 + v * q2
            h = u * p1 + v * p2
            drift = (h * a - k * d, h * b - k * c)
            if below(drift, (F(0), F(0))) or below((a, b), drift):
                continue
            if not below(drift, ((h - 1) * step_lo, (h - 1) * step)):
                continue
            initial.add(k)
            if below(drift, ((h - k) * step_lo, (h - k) * step)):
                free.add(k)
            if below(drift, rotation(k)):
                retained.add(k)

    chk.check('Initial census', len(initial) == 485)
    chk.check('Rows without a forced depth drop', len(free) == 178)
    chk.check('Remaining rows', len(retained) == 73 and retained <= free)
    chk.check('Least remaining count', min(retained, default=0) == 72_057_431_991)
    chk.check('Depth drop example', 85_231_069_331 in initial - free)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
