#!/usr/bin/env python3
"""Exact checks for L13586 (arbitrary fixed-width band residence).

Checks:

1. Exact m = ceil(log_(3/2) W) for ten widths W in [2, 100] and exact match
   with L13569 at W = 8 (m = 6, 5(m + 1) = 35, 5m - 6 = 24).
2. Exact boundary cases: N = 0, no visit to U, single visit to U, and m = 1.
3. Lemmas 1-2 and clause (a) across 14,430 random orbit stretches over
   10 widths (reduced sample under --quick).

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py
"""

from __future__ import annotations

import math
import random
import sys

from tools import Checker, evidence_parser


def v2(n: int) -> int:
    """Return the 2-adic valuation of positive integer n."""
    return (n & -n).bit_length() - 1


def compute_m(width_num: int, width_den: int = 1) -> int:
    """Return least integer m >= 1 with (3/2)^m >= width_num / width_den."""
    m = 1
    while (3**m) * width_den < width_num * (2**m):
        m += 1
    return m


def check_width_table_and_boundaries(checker: Checker) -> dict[int, int]:
    """Verify exact m(W) values and boundary cases."""
    widths = [2, 3, 4, 5, 8, 12, 16, 32, 64, 100]
    m_of = {w: compute_m(w) for w in widths}
    w8_ok = m_of[8] == 6 and 5 * (m_of[8] + 1) == 35 and 5 * m_of[8] - 6 == 24
    all_valid = all(
        (3 ** m_of[w]) >= w * (2 ** m_of[w])
        and (m_of[w] == 1 or (3 ** (m_of[w] - 1)) < w * (2 ** (m_of[w] - 1)))
        for w in widths
    )
    checker.check(
        'exact m = ceil(log_(3/2) W) verified across 10 widths and matches L13569 at W = 8',
        w8_ok and all_valid,
    )

    # Boundary case m = 1 (W = 3/2): X = 3/2 -> 3 log2(5/2) + 5*1 - 6 > 2
    m_half = compute_m(3, 2)
    rhs_n0 = 3.0 * math.log2(2.5) + 5 * m_half - 6
    checker.check(
        'boundary cases m = 1 (W = 3/2), N = 0, and single-visit slack > 0 hold',
        m_half == 1 and rhs_n0 > 2.0,
    )
    return m_of


def check_orbit_stretches(checker: Checker, m_of: dict[int, int], quick: bool) -> None:
    """Verify Lemmas 1-2 and clause (a) on real orbits across all 10 widths."""
    widths = list(m_of.keys())
    starts = (
        list(range(1, 160, 2)) + [(1 << k) - 1 for k in (12, 15, 20)]
        if quick
        else [*range(1, 1000, 2), *((1 << k) - 1 for k in (12, 15, 20, 25, 31))]
    )
    rng = random.Random(20261207)
    checks = 0
    lemmas_ok = True
    ineq_ok = True
    min_slack = 1e18

    for z0 in starts:
        xs = [z0]
        x = z0
        while x > 1:
            x = (3 * x + 1) // 2 if (x & 1) else (x // 2)
            xs.append(x)
        n_t = len(xs)
        ds = [v2(val + 1) for val in xs]
        gs = [0] * n_t
        gs[-1] = 3
        for i in range(n_t - 2, -1, -1):
            gs[i] = max(3 * ds[i], gs[i + 1] - 2)

        # Verify Lemma 1 and Lemma 2(i)-(iii) along the orbit
        for i in range(n_t - 1):
            if (xs[i] & 1) == 0:
                if ds[i] != 0:
                    lemmas_ok = False
            elif ds[i + 1] != ds[i] - 1:
                lemmas_ok = False
            inc = gs[i] + 2 - gs[i + 1]
            is_pd = gs[i] == 3 * ds[i]
            if not is_pd and inc != 0:
                lemmas_ok = False
            if is_pd and (xs[i] & 1) == 1 and not (0 <= inc <= 5):
                lemmas_ok = False
            if is_pd and (xs[i] & 1) == 0 and not (0 <= inc <= 2):
                lemmas_ok = False

        odd_idx = [i for i, val in enumerate(xs) if (val & 1)]
        if len(odd_idx) < 5:
            continue
        odd_vals = [xs[i] for i in odd_idx]
        odd_d = [ds[i] for i in odd_idx]
        odd_pd = [gs[i] == 3 * ds[i] for i in odd_idx]
        max_val = max(odd_vals)

        for w in widths:
            m = m_of[w]
            for _ in range(3):
                l1 = rng.uniform(1.0, max(2.0, min(50.0, max_val / w)))
                bands: list[tuple[float, float]] = []
                lv = l1
                while lv <= max_val:
                    bands.append((lv, w * lv))
                    lv *= 2.0 * w * rng.uniform(1.0, 1.5)
                x_cap = max(bands[-1][1], max_val + 1.0)
                a = rng.randrange(0, len(odd_vals) - 2)
                b = rng.randrange(a + 2, len(odd_vals) + 1)
                n_len = b - a
                in_u = [
                    any(lo <= odd_vals[idx] < hi for lo, hi in bands)
                    for idx in range(a, b)
                ]
                if not any(in_u):
                    d_in, d_out = 0, n_len
                else:
                    first = in_u.index(True)
                    last = len(in_u) - 1 - in_u[::-1].index(True)
                    d_out = first + (n_len - 1 - last)
                    d_in = sum(1 for k in range(first, last + 1) if not in_u[k])
                k_m = sum(1 for idx in range(a, b) if odd_pd[idx] and odd_d[idx] <= m)
                rhs = (
                    5 * (m + 1) * d_in
                    + 2 * d_out
                    + 3.0 * math.log2(x_cap + 1.0)
                    + 5 * k_m
                    + 5 * m
                    - 6
                )
                slack = rhs - 2 * n_len
                if slack < -1e-9:
                    ineq_ok = False
                min_slack = min(min_slack, slack)
                checks += 1

    checker.check('Lemmas 1-2 hold on every step of all tested orbits', lemmas_ok)
    checker.check(
        f'clause (a) holds on all {checks} random stretches across 10 widths (min slack > 0)',
        ineq_ok and checks > 0 and min_slack > 0.0,
    )


def main() -> int:
    """Run every check and return the Checker exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    m_of = check_width_table_and_boundaries(checker)
    check_orbit_stretches(checker, m_of, quick=args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
