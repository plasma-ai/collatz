"""Six-layer first test on the actual M=8 signed-resonance fixture.

The period mean is an exact integer interval sweep. Nonzero Fourier
coefficients and the truncated weighted sums are floating diagnostics.
No Fourier tail or all-support bound is asserted.
"""
from __future__ import annotations

import cmath
import heapq
import math
from fractions import Fraction

from .checks import need


def run():
    ns = [256, 384, 576, 486, 729]
    depth, cutoff = (6, 31)
    N = 3**depth
    codes = [
        sum((j // 3 ** (depth - 1 - k) % 3 % 2 << k for k in range(depth)))
        for j in range(N)
    ]
    common = math.lcm(*ns)
    period = N * common
    steps = [common // n for n in ns]
    events = [(step, i) for i, step in enumerate(steps)]
    heapq.heapify(events)
    current = [0] * len(ns)
    xor, last, good, good_cells, variation = (0, 0, 0, 0, 0)
    sums = [0j] * (cutoff + 1)
    while events:
        boundary = events[0][0]
        if xor == 0 and boundary > last:
            good += boundary - last
            good_cells += 1
            a = cmath.exp(-2j * math.pi * last / period)
            b = cmath.exp(-2j * math.pi * boundary / period)
            ak, bk = (a, b)
            for k in range(1, cutoff + 1):
                sums[k] += ak - bk
                ak *= a
                bk *= b
        was_good = xor == 0
        while events and events[0][0] == boundary:
            _, i = heapq.heappop(events)
            new = codes[boundary // steps[i] % N]
            xor ^= current[i] ^ new
            current[i] = new
            if boundary < period:
                heapq.heappush(events, (boundary + steps[i], i))
        variation += was_good != (xor == 0)
        last = boundary
    need(last == period, 'spectrum: last == period')
    mean = Fraction(good, period)
    need(mean <= Fraction(239, 729), 'spectrum: mean <= Fraction(239, 729)')
    cs = {k: sums[k] / (2j * math.pi * k) for k in range(1, cutoff + 1)}
    budgets = []
    for H in (1, 27, 729):
        a, b = (H / 256, H / 243)
        subtotal = (
            2
            * sum(
                (
                    abs(v) * min(math.log(b / a), 1 / (math.pi * k * a))
                    for k, v in cs.items()
                )
            )
            / math.log(3)
        )
        bv_tail = variation / (math.pi**2 * a * cutoff * math.log(3))
        budgets.append(
            dict(H=H, truncated_absolute_weight=subtotal, crude_bv_tail_upper=bv_tail)
        )
    out = dict(
        frequencies=ns,
        period_denominator=period,
        good_cells=good_cells,
        exact_period_mean=str(mean),
        exact_period_variation=variation,
        coefficient_at_one=[cs[1].real, cs[1].imag],
        truncated_sector_budgets=budgets,
        coefficients={str(k): [v.real, v.imag] for k, v in cs.items()},
        remaining='All other clock sectors, all characters and the entire Fourier tail.',
    )
    return out
