"""Exact evidence for the short-W-return frequency bound.

The written proof supplies the infinite argument. The all-cycle minimum
bound and large continued fraction remain explicitly declared premises.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import pairwise

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(condition: bool, name: str) -> None:
    """Record a check and stop immediately if it fails."""
    if not CHECK.check(name, condition):
        raise RuntimeError(name)


def log_bounds(b: int, terms: int = 180) -> tuple[F, F]:
    """Enclose log((b+1)/(b-1)) by its positive atanh series."""
    lower = sum((F(2, (2 * j + 1) * b ** (2 * j + 1)) for j in range(terms)), F(0))
    tail = F(2 * b, (2 * terms + 1) * (b * b - 1) * b ** (2 * terms))
    return lower, lower + tail


def renewals(length: int, cutoff: int, weight: F) -> list[F]:
    """Count sequences of completely visible gaps with both label choices."""
    w = [F(1)]
    for d in range(1, length + 1):
        w.append(
            sum(
                (2 * (weight if s < cutoff else 1) * w[d - s] for s in range(2, d + 1)),
                F(0),
            )
        )
    return w


def binary_words(length: int) -> list[tuple[int, ...]]:
    """Generate every linear binary word without adjacent marks."""
    words: list[tuple[int, ...]] = [()]
    for _ in range(length):
        words = [
            (*w, digit)
            for w in words
            for digit in (0, 1)
            if not (w and w[-1] == digit == 1)
        ]
    return words


def boundary_counts() -> None:
    """Check both boundary strings and cyclic multiplicities directly."""
    # Cutoff four exercises both long and short gaps in a small exhaustive test.
    z, cutoff = F(2, 7), 4
    w = renewals(16, cutoff, z)
    for ell in range(1, 17):
        direct = F(0)
        for word in binary_words(ell):
            marks = [i for i, digit in enumerate(word) if digit]
            if not marks:
                direct += 1
                continue
            short = sum(b - a < cutoff for a, b in pairwise(marks))
            direct += 7 * 2 ** (len(marks) - 1) * z**short
        formula = 1 + 7 * sum(((ell - d) * w[d] for d in range(ell)), F(0))
        require(direct == formula, 'both partial runs and final label are counted')

    total_patterns = 0
    for period in range(2, 13):
        for word in binary_words(period):
            if word[0] and word[-1]:
                continue
            marks = [i for i, digit in enumerate(word) if digit]
            if not marks:
                continue
            total_patterns += 1
            tagged = set()
            for j, mark in enumerate(marks):
                following = marks[(j + 1) % len(marks)]
                gap = (following - mark) % period or period
                if gap < cutoff:
                    tagged.add(mark)
            short_count = len(tagged)
            for ell in range(1, 2 * period + 4):
                starts = [
                    sum((start + t) % period in tagged for t in range(ell))
                    for start in range(period)
                ]
                require(
                    sum(starts) == ell * short_count,
                    'cyclic incidences count with multiplicity',
                )
                require(
                    sum(count == 0 for count in starts) >= period - ell * short_count,
                    'zero-short windows satisfy the union bound',
                )
                good = sum(period * count <= 2 * ell * short_count for count in starts)
                require(2 * good >= period, 'at least half obey twice the mean')
                for start, count in enumerate(starts):
                    visible = [t for t in range(ell) if word[(start + t) % period]]
                    completed = sum(b - a < cutoff for a, b in pairwise(visible))
                    require(
                        completed <= count, 'completed gaps start inside the window'
                    )
    print('full boundary count and cyclic window identities passed', total_patterns)


def weighted_constants() -> None:
    """Check the exact pressure and all period-bin comparisons."""
    rho = F(28, 25)
    long_mass = 2 * rho ** (-26) / (1 - 1 / rho)
    short_mass = sum((2 * rho ** (-s) for s in range(2, 26)), F(0))
    z = (1 - long_mass) / short_mass
    require(
        z == F(838066069311765587267561149014259, 594016615120792794794336248003141875),
        'exact weight',
    )
    require(0 < z < 1, 'positive suppressing weight')
    require(long_mass + z * short_mass == 1, 'complete renewal mass is one')
    w = renewals(100, 26, z)
    require(
        all(value <= rho**d for d, value in enumerate(w)),
        'positive renewal induction first checks',
    )
    require(rho / (rho - 1) ** 2 == F(700, 9), 'exact boundary geometric sum')
    require(F(1, 4) + F(700, 9) < 80, 'boundary factor covers the all-one context')
    power = rho**1024 / z
    require(
        power.numerator**1000 < 3 ** (109 * 1024) * power.denominator**1000,
        'effective growth exponent is less than 109/1000',
    )
    require(power < F(5, 4) ** 1024, 'one-step effective growth is less than 5/4')

    d = 327680
    require(200 * (30000 + 10 * (d + 1)) < 2**30, 'large-tail prefactor bound')
    require(176 * d > 30 * 15000 + 1635 * 29496, 'large-tail base exponent')
    require(
        (30000 + 10 * (d + 2)) ** 15000 < 2**176 * (30000 + 10 * (d + 1)) ** 15000,
        'large-tail bin propagation',
    )
    d = 40
    require(
        (200 * (60 + 4 * (d + 1))) ** 5000 * 2 ** (545 * 54) < 2 ** (3256 * d),
        'weighted CF-range base',
    )
    require(
        (60 + 4 * (d + 2)) ** 5000 < 2**3256 * (60 + 4 * (d + 1)) ** 5000,
        'weighted CF-range propagation',
    )
    require(2**182 < 3**128, 'remaining context length is at most 128')
    require(F(4, 5) < F(15, 16), 'zero-short repetition has positive slack')
    for d, C, a, b in [(24, 54, 60, 4), (15, 11, 16, 4)]:
        require(
            (5 * (a + b * (d + 1))) ** 145 * 2 ** (15 * C) < 2 ** (97 * d),
            'zero-short range base',
        )
        require(
            (a + b * (d + 2)) ** 145 < 2**97 * (a + b * (d + 1)) ** 145,
            'zero-short range propagation',
        )
    print('weighted and zero-short infinite-range comparisons passed')


def cf_certificate(cap: int) -> None:
    """Certify every digit through the first denominator above the cap."""
    lo2, hi2 = log_bounds(3)
    lo3, hi3 = log_bounds(2)
    lower, upper = lo3 / hi2, hi3 / lo2
    p0, p1, q0, q1 = 0, 1, 1, 0
    digits = []
    while True:
        digit = lower.numerator // lower.denominator
        require(digit == upper.numerator // upper.denominator, 'CF digit certified')
        digits.append(digit)
        p, q = digit * p1 + p0, digit * q1 + q0
        if q > cap:
            break
        p0, p1, q0, q1 = p1, p, q1, q
        lower, upper = 1 / (upper - digit), 1 / (lower - digit)
    require(max(digits) == 55, 'complete successor-digit maximum')
    require(q == 53715833, 'first denominator beyond 2^24')
    print('small CF certificate', cap, q, max(digits))


def finite_remainder() -> None:
    """Check every remaining K, bounding all possible exponent totals."""
    lo2, hi2 = log_bounds(3)
    lo3, hi3 = log_bounds(2)
    f = [1]
    for ell in range(1, 151):
        f.append(1 + 2 * ell if ell < 26 else f[-1] + 2 * f[ell - 26])
    worst = F(0)
    worst_row = None
    max_cap = 0
    max_at: list[int] = []
    checked = 0
    for K in range(2048, 2**15):
        lower, upper = K * lo3 / hi2, K * hi3 / lo2
        A = lower.numerator // lower.denominator + 1
        require(
            upper.numerator // upper.denominator + 1 == A,
            'least possible A is certified',
        )
        lam = A * lo2 - K * hi3
        require(lam > 0, 'positive defect lower bound')
        cap = F(K, 3) / lam
        M = cap.numerator // cap.denominator
        ell = 1
        while 64 * 3 ** (5 * ell) < 243 * (M + 1) ** 8:
            ell += 1
        H = (3**ell - 1).bit_length() - 2
        language = F(H + 3, 2) * f[ell]
        good = K - (K // 2048) * ell
        require(language < good, 'complete context count is below selected phases')
        ratio = language / good
        if ratio > worst:
            worst = ratio
            worst_row = (K, A, M, ell, H, language, good)
        if max_cap < M:
            max_cap, max_at = M, [K]
        elif max_cap == M:
            max_at.append(K)
        checked += 1
    require(checked == 30720, 'all 2048 through 32767 periods checked')
    require(worst == F(301, 912), 'worst finite ratio')
    require(
        worst_row == (2301, 3647, 860563, 21, 32, F(1505, 2), 2280),
        'worst finite row agrees with proof',
    )
    require(
        max_cap == 285817586 and max_at == [15601, 31202], 'complete maximum-cap record'
    )
    print('all finite periods excluded; worst ratio and row', worst, worst_row)


def controls() -> None:
    """Reconstruct controls for sign, multiplier, nesting and aliases."""
    for multiplier, shift, start, expected in [
        (3, -1, 5, [5, 7]),
        (3, -1, 17, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, 13, [13, 33, 83]),
        (5, 1, 17, [17, 43, 27]),
    ]:
        x, states = start, []
        while not states or x != start:
            require(x not in states, 'control has no earlier repetition')
            states.append(x)
            y = multiplier * x + shift
            x = y // (y & -y)
        require(states == expected, 'comparison-map cycle retained')
    require((9 * 786403 + 5) // 4 == 1769408, 'first nesting interval endpoint')
    require((9 * 786427 + 5) // 4 == 1769462, 'second nesting interval endpoint')
    require(1769408 < 1769462 < 1769464 < 1769472, 'nested intervals retained')
    for x, y in pairwise([9, 7, 11, 17, 13, 5, 1]):
        z = 3 * x + 1
        require(z // (z & -z) == y, 'alias path is ordinary')
    require(
        3 * (11 + 1) // 2 * 2 == 36 == 3 * (5 + 1) // 2 * 4, 'normalized alias retained'
    )
    print('comparison-map and path controls passed')


def main() -> int:
    """Run the full declared evidence without cached results."""
    evidence_parser(__doc__, quick=False).parse_args()
    boundary_counts()
    weighted_constants()
    cf_certificate(2**24)
    finite_remainder()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
