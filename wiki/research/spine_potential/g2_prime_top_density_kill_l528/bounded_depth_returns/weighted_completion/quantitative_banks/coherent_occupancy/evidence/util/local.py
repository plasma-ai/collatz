"""Independent integral checks and the coherent variance first test.

All finite results are exact. The variance criterion is sufficient only;
failure of that criterion is never called failure of the local bound.
"""
from __future__ import annotations

import math
import sys
from bisect import bisect_right
from fractions import Fraction as F

from .checks import need

sys.dont_write_bytecode = True
from .intervals import runs, sector_frequencies, sliding


def independent_maximum(good, period, width):
    """Evaluate cumulative integrals at both sets of moving endpoints.

    This does not update derivatives or values recursively. Each candidate
    is evaluated independently using the original intervals and prefix sums.
    """
    scale = width.denominator // math.gcd(period, width.denominator)
    Z = period * scale
    D = width.numerator * (Z // width.denominator)
    intervals = [(a * scale, b * scale) for a, b in good]
    starts = [a for a, b in intervals]
    prefix = [0]
    for a, b in intervals:
        prefix.append(prefix[-1] + b - a)

    def integral(t):
        periods, x = divmod(t, Z)
        j = bisect_right(starts, x) - 1
        extra = (
            0 if j < 0 else prefix[j] + min(x - starts[j], intervals[j][1] - starts[j])
        )
        return periods * prefix[-1] + extra

    candidates = {0}
    for a, b in intervals:
        for t in (a, b):
            candidates.add(t % Z)
            candidates.add((t - D) % Z)
    maximum = max((integral(t + D) - integral(t) for t in candidates))
    minimum = min((integral(t + D) - integral(t) for t in candidates))
    return (F(maximum, D), F(minimum, D), len(candidates))


def variance_suffices(stats, beta):
    mu = F(stats['period_mean'])
    variance = F(stats['exact_variance'])
    width = F(stats['width'])
    return mu < beta and variance <= 2 * width * (beta - mu) ** 3 / 3


def run():
    retained = []
    for a, b, ns in sector_frequencies(8, [0, 1, 2, 7, 8]):
        good, L = runs(ns, depth=3)
        stats = []
        for U in (1, 2, 4, 8):
            z = sliding(good, L, F(U, 256))
            hi, lo, count = independent_maximum(good, L, F(U, 256))
            need(
                hi == F(z['maximum_window_mean']),
                "local: hi == F(z['maximum_window_mean'])",
            )
            need(
                lo == F(z['minimum_window_mean']),
                "local: lo == F(z['minimum_window_mean'])",
            )
            z['independent_candidates_checked'] = count
            z['variance_certifies_one_third'] = variance_suffices(z, F(1, 3))
            stats.append(z)
        row = dict(sector=[str(a), str(b)], frequencies=ns, stats=stats)
        retained.append(row)
    beta = max((F(row['stats'][1]['maximum_window_mean']) for row in retained))
    need(beta == F(3491, 13122), 'local: beta == F(3491, 13122)')
    phase_bound = beta + F(10, 81)
    need(
        phase_bound == F(5111, 13122) < F(2, 5),
        'local: phase_bound == F(5111, 13122) < F(2, 5)',
    )
    positions = [0, 3, 4, 6, 7, 12]
    a, b, ns = sector_frequencies(12, positions)[0]
    signs = [1, -1, 1, -1, -1, 1]
    need(
        sum((c * n for c, n in zip(signs, ns))) == 1,
        'local: sum((c * n for c, n in zip(signs, ns))) == 1',
    )
    good, L = runs(ns, depth=3)
    resonance_stats = []
    for U in (1, 2, 4, 8, 16, 32):
        z = sliding(good, L, F(U, 4096))
        hi, lo, count = independent_maximum(good, L, F(U, 4096))
        need(
            hi == F(z['maximum_window_mean']),
            "local: hi == F(z['maximum_window_mean'])",
        )
        need(
            lo == F(z['minimum_window_mean']),
            "local: lo == F(z['minimum_window_mean'])",
        )
        z['independent_candidates_checked'] = count
        z['variance_certifies_one_third'] = variance_suffices(z, F(1, 3))
        resonance_stats.append(z)
    out = dict(
        three_layer_five_row=retained,
        beta_two_unit=str(beta),
        H_lower_bound=81,
        all_phase_bound=str(phase_bound),
        below_two_fifths=phase_bound < F(2, 5),
        M12_first_sector=dict(
            positions=positions,
            frequencies=ns,
            sector=[str(a), str(b)],
            stats=resonance_stats,
        ),
        all_numbers_exact=True,
        no_general_support_theorem=True,
    )
    return out
