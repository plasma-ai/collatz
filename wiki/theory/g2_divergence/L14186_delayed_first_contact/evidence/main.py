"""Check the scalar estimates for delayed first contact.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14186_delayed_first_contact/evidence/main.py
Allow a few seconds. Both modes check the eight interpolation intervals
and both deadline comparisons with rational enclosures. Full mode also
tests zero insertion at starts below 1024 through 18 shortcut steps.
Use --quick to skip the insertions. No input files are required. These
checks do not test the asymptotic estimates.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise
from math import factorial

from tools import Checker, class_word, evidence_parser, t_step


def log_bounds(x: F) -> tuple[F, F]:
    """Enclose ln(x) by the positive series in (x - 1)/(x + 1)."""
    if not 1 <= x <= 3:
        raise ValueError('Logarithm outside the certified range')
    t = (x - 1) / (x + 1)
    lower = sum((2 * t**j / j for j in range(1, 61, 2)), F(0))
    upper = lower + 2 * t**61 / (61 * (1 - t * t))
    unit = F(1, 10**16)
    return (lower // unit) * unit, (upper // unit + 1) * unit


def exp_upper(x: F) -> F:
    """Round up after bounding the tail by twice the first omitted term."""
    if not 0 <= x <= F(1, 2):
        raise ValueError('Exponential outside the certified range')
    upper = sum(x**j / factorial(j) for j in range(20)) + 2 * x**20 / factorial(20)
    unit = F(1, 10**16)
    return (upper // unit + 1) * unit


def check_constants(checker: Checker) -> None:
    """Check both scalar bounds and the strict inequalities at both deadlines."""
    l2, u2 = log_bounds(F(2))
    l3, u3 = log_bounds(F(3))
    theta_lo, theta_hi = l3 / u2, u3 / l2
    # The odds p/(1-p) equal ln(2)/ln(3/2).
    odds_lo, odds_hi = l2 / (u3 - l2), u2 / (l3 - u2)
    chi_lo = log_bounds(odds_lo)[0] / u3
    chi_hi = log_bounds(odds_hi)[1] / l3
    loss_lo = 1 + chi_lo - log_bounds(1 + odds_hi)[1] / l2
    loss_hi = 1 + chi_hi - log_bounds(1 + odds_lo)[0] / u2
    a_lo = odds_hi / (1 + odds_hi**2)
    a_hi = odds_lo / (1 + odds_lo**2)
    h, b, c = F(28, 87), F('.384'), F('.0491')
    checker.check(
        'Order of the scalar constants',
        1 < odds_lo < odds_hi
        and F('.45') < chi_lo < chi_hi
        and c < loss_lo < loss_hi
        and b < a_lo < a_hi
        and a_lo - h > F('.10'),
    )

    # Both tests on the first row reduce to affine comparisons.
    for u in (F(-1), F(-1, 2)):
        save = log_bounds(F(5, 4))[0] / u2
        save -= (1 + u) * log_bounds(F(5, 3))[1] / (theta_lo * l2)
        width = F(15, 17) * (1 + u)
        checker.check(
            f'Both bounds at slope {u}',
            save + min(0, width - b) >= c + F('.28') * u
            and save - loss_hi - chi_lo * u >= max(0, h + F('.10') - width),
        )

    # At the largest argument the logistic derivative is smallest.
    t = exp_upper(F('.45') * u3)
    checker.check(
        'Curvature bound for the binary row',
        theta_lo * l3 * t / (1 + t) ** 2 > F('.40')
        and u3**2 < F('1.207')
        and 2 * (F('.45') * u3) ** 2 < 1,
    )
    grid = (
        (0, 4500),
        (10, 4140),
        (20, 3864),
        (25, 3753),
        (30, 3655),
        (40, 3487),
        (60, 3220),
        (100, 2800),
        (1000, 2800),
    )
    points = [(F(z, 1000), F(v, 10000)) for z, v in grid]
    endpoint = []
    for z, v in points:
        t = exp_upper(v * u3)
        # Both terms involving t decrease for t >= 1.
        endpoint.append(
            1 - log_bounds(1 + t)[1] / l2 + v + z * (t / (1 + t * t) - b) - c
        )

    binary = []
    crossing = []
    for i, ((x, v), (y, w)) in enumerate(pairwise(points)):
        slope = (v - w) / (y - x)
        curvature = max(F(0), -F('.40') * slope**2 + F('1.207') * slope * v)
        bound = min(endpoint[i : i + 2]) - curvature * (y - x) ** 2 / 8
        binary.append((10**6 * bound) // 1)
        # At fixed z the crossing test is affine in A and increasing in I, chi.
        minima = []
        for a in (a_lo, a_hi):
            leading = (a - h) * (b + slope)
            linear = a * (h - b) + (a - h) * (chi_lo - v - slope * x - loss_lo + c)
            vertex = min(y, max(x, -linear / (2 * leading)))
            minima.append(a * (loss_lo - c) + vertex * (linear + leading * vertex))
        crossing.append((10**6 * min(minima)) // 1)

    for label, bounds, floors in (
        ('Binary row', binary, [500, 300, 240, 200, 200, 200, 430, 1300]),
        ('Crossing', crossing, [220, 110, 75, 50, 25, 20, 70, 490]),
    ):
        checker.check(
            f'{label} on all eight intervals, in millionths {bounds}',
            len(bounds) == len(floors)
            and all(r >= s for r, s in zip(bounds, floors, strict=True)),
        )

    limit = F(87, 59)
    checker.check(
        'Strict margins throughout the count range',
        1 - 1 / limit == h
        and chi_lo - loss_hi > F('.43')
        and 16 * (1 - theta_hi / 2) > 1 + theta_hi
        and 2 * (1 - limit * loss_hi) > 1 + loss_hi,
    )

    q, n, r = F('.013'), F('1.607'), F('.16')
    free = n - theta_hi * q
    delta = (theta_lo - 1) * q
    checker.check(
        'Longer deadline, both matches and the drop',
        a_lo * (n - q) - (n - 1) > F('.007')
        and a_lo * (n - q) + r / 2 - (n + r - 1) > F('.007')
        and 1 + (theta_hi - 1) * q - (1 - theta_hi / 2) * r < F('.974402'),
    )
    checker.check(
        'Cell width and both clocks',
        (n - 1) / free < F('.383') < b
        and free > F('1.58639548')
        and (n - q) / theta_hi > F('1.00570202')
        and F('.977') * limit < F('1.586'),
    )
    supply = 1 - q - loss_hi * (n - q)
    translated = 1 - q - c * free - F('.28') * delta
    resets = F('.977') * (1 - limit * loss_lo)
    checker.check(
        'Supply exceeds both subtractions',
        supply > F('.90722911')
        and translated < F('.90697872')
        and resets < F('.90490288')
        and supply - translated > F('.00025039'),
    )


def check_insertions(checker: Checker) -> None:
    """Check positive insertions from every smaller visitor in the finite range."""
    incoming: dict[int, list[tuple[int, int, tuple[int, ...], int]]] = defaultdict(list)
    count = 0
    witness = None
    for x in range(1, 1024):
        states = [x]
        for _ in range(18):
            states.append(t_step(states[-1]))
        word = tuple(z % 2 for z in states)
        for n in range(1, 19):
            endpoint = states[n]
            if endpoint <= x:
                break
            # A visitor from w has all its later sites at least x, so the
            # prefix from w is already stored when we reach x.
            if n >= x.bit_length():
                for w, t, other, low in incoming[endpoint]:
                    if w >= x or low < x:
                        continue
                    b = sum(word[:n]) - sum(other)
                    if b <= 0:
                        continue
                    i = next(j for j in range(1, n + 1) if sum(word[:j]) == b)
                    delta = n - t - i
                    if delta <= 0:
                        continue
                    shift = states[i] - 2**delta * w
                    residue = (x - 2**i * pow(3**b, -1, 2**n) * shift) % 2**n
                    actual = class_word(residue, n)
                    expected = word[:i] + (0,) * delta + other
                    if actual != expected or sum(actual) != sum(word[:n]):
                        checker.check(f'Insertion at {(x, n, w, t)}', False)
                        return
                    count += 1
                    if (x, n, w, t) == (511, 17, 461, 1):
                        witness = endpoint, b, i, delta, shift, residue, actual
            incoming[endpoint].append((x, n, word[:n], min(states[1 : n + 1])))

    checker.check('Positive insertions below 1024 through 18 steps', count == 178)
    checker.check(
        'Five inserted zeros for the two visits to 692',
        witness == (692, 10, 11, 5, 10, 12799, tuple(map(int, '11111111101000001'))),
    )


def main() -> int:
    """Run the scalar checks and, in full mode, the insertion examples."""
    args = evidence_parser('Check delayed first contact.').parse_args()
    checker = Checker()
    check_constants(checker)
    if not args.quick:
        check_insertions(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
