"""Exact even moments of the coherent moving average, with peak tests."""
from __future__ import annotations

import math
import sys
from bisect import bisect_right
from fractions import Fraction as F

from .checks import need

sys.dont_write_bytecode = True
from .intervals import runs, sector_frequencies, sliding


def moments(good, period, width, powers):
    scale = width.denominator // math.gcd(period, width.denominator)
    Z = period * scale
    D = width.numerator * (Z // width.denominator)
    intervals = [(a * scale, b * scale) for a, b in good]
    total = sum((b - a for a, b in intervals))
    value = sum((max(0, min(b, D) - a) for a, b in intervals if a < D))
    initial = value
    starts = [a for a, b in intervals]

    def at(x):
        x %= Z
        j = bisect_right(starts, x) - 1
        return int(j >= 0 and x < intervals[j][1])

    jumps = {}
    for a, b in intervals:
        jumps[a % Z] = jumps.get(a % Z, 0) + 1
        jumps[b % Z] = jumps.get(b % Z, 0) - 1
    events = {}
    for x, jump in jumps.items():
        events[x] = events.get(x, 0) - jump
        t = (x - D) % Z
        events[t] = events.get(t, 0) + jump
    numerators = {p: 0 for p in powers}
    slope = at(D) - at(0)
    last = 0
    for t in sorted({Z} | {x for x in events if x}):
        length = t - last
        W = Z * value - D * total
        end = W + Z * slope * length
        need(slope in (-1, 0, 1), 'moments: slope in (-1, 0, 1)')
        for p in powers:
            need(p >= 2 and p % 2 == 0, 'moments: p >= 2 and p % 2 == 0')
            if slope:
                numerators[p] += slope * (end ** (p + 1) - W ** (p + 1))
            else:
                numerators[p] += (p + 1) * Z * length * W**p
        value += slope * length
        if t < Z:
            slope += events[t]
        last = t
    need(value == initial, 'moments: value == initial')
    return (
        F(total, Z),
        {p: F(num, (p + 1) * D**p * Z ** (p + 2)) for p, num in numerators.items()},
    )


def run():
    mu, check = moments([(0, 1)], 2, F(1, 2), (2, 4, 8, 16, 32))
    need(mu == F(1, 2), 'moments: mu == F(1, 2)')
    for p, moment in check.items():
        need(
            moment == F(1, (p + 1) * 2**p), 'moments: moment == F(1, (p + 1) * 2 ** p)'
        )
    positions = [0, 3, 4, 6, 7, 12]
    a, b, ns = sector_frequencies(12, positions)[0]
    good, period = runs(ns, 3)
    rows = []
    for U in (1, 8):
        width = F(U, 4096)
        mu, mm = moments(good, period, width, (2, 4, 8, 16, 32))
        direct = sliding(good, period, width)
        need(
            mm[2] == F(direct['exact_variance']),
            "moments: mm[2] == F(direct['exact_variance'])",
        )
        beta = F(1, 3)
        tests = [
            {
                'power': p,
                'exact_centered_moment': str(value),
                'certifies_maximum_below_one_third': value
                < 2 * width * (beta - mu) ** (p + 1) / (p + 1),
                'moment_root_float_diagnostic': float(value) ** (1 / p),
            }
            for p, value in mm.items()
        ]
        row = dict(
            U=U,
            mean=str(mu),
            direct_maximum=direct['maximum_window_mean'],
            moment_tests=tests,
        )
        rows.append(row)
    fixture_data = [
        (8, [0, 1, 2, 7, 8], [1, 1, 1, -1, -1]),
        (12, [0, 3, 4, 6, 7, 12], [1, -1, 1, -1, -1, 1]),
        (16, [0, 1, 2, 6, 9, 10, 14, 15, 16], [1, -1, -1, -1, -1, 1, -1, 1, 1]),
    ]
    sparse = []
    Delta = F(1, 72900)
    for M, positions, signs in fixture_data:
        _, _, nn = sector_frequencies(M, positions)[0]
        need(
            sum((c * n for c, n in zip(signs, nn))) == 1,
            'moments: sum((c * n for c, n in zip(signs, nn))) == 1',
        )
        gap = min(
            (
                F(abs(n - 2 * m), 2**M)
                for i, n in enumerate(nn)
                for j, m in enumerate(nn)
                if i != j
            )
        )
        need(gap > 2 * Delta, 'moments: gap > 2 * Delta')
        sparse.append(
            dict(
                M=M,
                positions=positions,
                frequencies=nn,
                signed_sum=1,
                minimum_double_gap=str(gap),
                Delta=str(Delta),
                necessary_q_lower_bound=str((1 - Delta) * 2**M),
            )
        )
    need(F(5, 4) ** 7 > 4, 'moments: F(5, 4) ** 7 > 4')
    need((16 * F(665, 729)) ** 6 > 2916, 'moments: (16 * F(665, 729)) ** 6 > 2916')
    beta_six = F(64, 729) + F(5, 32)
    need(
        beta_six == F(5693, 23328) < F(1, 4),
        'moments: beta_six == F(5693, 23328) < F(1, 4)',
    )
    need(beta_six + F(1, 10) < F(2, 5), 'moments: beta_six + F(1, 10) < F(2, 5)')
    out = dict(
        M12_three_layer_first_sector=rows,
        sparse_obstruction=sparse,
        conditional_six_layer_beta=str(beta_six),
        no_uniform_moment_estimate_proved=True,
    )
    return out
