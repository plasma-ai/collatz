#!/usr/bin/env python3
"""Exact finite probe of the flat size-relaxed witness.

For each V in the bounded range, use d=floor((V+2)/3)+1 and iterate the
period map for the anchor mantissa shadow and the DIV* gauge with Fraction
arithmetic.  Check the positional pd/Q formulas and identify the first period
after which the entire period has gauge > V.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def one_period_gauge(delta: Fraction, d: int) -> tuple[Fraction, Fraction]:
    """Return next-anchor gauge and minimum gauge during this period."""
    minimum = delta
    for _ in range(d):
        delta = (3 * delta + 1) / 2
        minimum = min(minimum, delta)
    delta /= 2
    minimum = min(minimum, delta)
    return delta, minimum


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--V-max", type=int, required=True)
    parser.add_argument("--periods", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = []
    failures = []
    for v in range(1, args.V_max + 1):
        d = (v + 2) // 3 + 1
        q = 3 * d - 2
        m = Fraction(1)
        delta = Fraction(1)
        first_sustainable_period = None
        mantissas = [m]
        period_minima = []
        scores = []
        for i in range(args.periods):
            r = i * (d + 1)
            scores.append(3 * d - 2 * r)
            m_next = Fraction(3**d * m + 1, 2 ** (d + 1))
            delta, period_min = one_period_gauge(delta, d)
            period_minima.append(period_min)
            if first_sustainable_period is None and period_min > v:
                # Anchor gauges increase thereafter because the period affine
                # slope is >1 and its additive term is positive.
                first_sustainable_period = i
            if m_next < 1 or m_next < m:
                failures.append({"V": v, "period": i, "kind": "mantissa"})
            m = m_next
            mantissas.append(m)
        if not all(scores[i + 1] < scores[i] for i in range(len(scores) - 1)):
            failures.append({"V": v, "kind": "score_descent"})
        if q <= v:
            failures.append({"V": v, "kind": "clearance"})
        if first_sustainable_period is None:
            failures.append({"V": v, "kind": "warmup_not_reached"})
        # Boundary mutation d -> d-1 must destroy the strict Q>V choice for
        # at least the V values at the top of each 3-wide band.
        d_mut = d - 1
        q_mut = 3 * d_mut - 2
        rows.append(
            {
                "V": v,
                "d": d,
                "Q": q,
                "Q_gt_V": q > v,
                "score_drop_per_period": 2 * (d + 1),
                "mantissa_start": "1/1",
                "mantissa_end_num_bits": m.numerator.bit_length(),
                "mantissa_end_den_bits": m.denominator.bit_length(),
                "mantissa_min_ge_1": min(mantissas) >= 1,
                "period_slope_num": 3**d,
                "period_slope_den": 2 ** (d + 1),
                "period_slope_gt_1": 3**d > 2 ** (d + 1),
                "first_period_with_full_gauge_gt_V": first_sustainable_period,
                "final_anchor_gauge_num_bits": delta.numerator.bit_length(),
                "final_anchor_gauge_den_bits": delta.denominator.bit_length(),
                "d_minus_one_mutation": {
                    "d": d_mut,
                    "Q": q_mut,
                    "Q_gt_V": q_mut > v,
                },
            }
        )
    result = {
        "V_range": [1, args.V_max],
        "periods_each": args.periods,
        "rows": rows,
        "failures": failures,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
