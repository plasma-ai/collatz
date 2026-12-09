#!/usr/bin/env python3
"""Exact integer/rational checks for L13586 (arbitrary fixed-width band residence).

Checks:

1. Exact m = ceil(log_(3/2) W) for ten widths W in [2, 100] and exact match
   with L13569 at W = 8 (m = 6, 5(m + 1) = 35, 5m - 6 = 24).
2. Exact stretch-level boundaries: m = 1 (W = 1 + 10^-9, 3/2), N = 0, N = 1, 9 -> 7.
3. Forward-horizon G cross-check, Lemma 1 (T/O), Lemma 2(i)-(iii), and exact
   rational clause (a) across 14,430 tight-X stretches (reduced under --quick).

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13586_arbitrary_width_band_residence/evidence/main.py
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction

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


def g_forward(x: int) -> int:
    """Compute G(x) = max_{j >= 0} (3 d(T^j(x)) - 2j) via the exact horizon."""
    bound = (x + 1) ** 3
    p32 = 1
    p27 = 1
    j = 0
    cur = x
    best = 3 * v2(cur + 1)
    while p32 <= p27 * bound:
        j += 1
        p32 *= 32
        p27 *= 27
        cur = (3 * cur + 1) // 2 if (cur & 1) else (cur >> 1)
        score = 3 * v2(cur + 1) - 2 * j
        if score > best:
            best = score
    return best


def clause_a_exact_ok(
    zs: list[int],
    ds: list[int],
    pds: list[bool],
    w: Fraction,
    bands: list[tuple[Fraction, Fraction]],
    x_cap: Fraction,
) -> bool:
    """Check both inequalities of clause (a) in exact rational arithmetic."""
    m = compute_m(w.numerator, w.denominator)
    n_len = len(zs)
    in_u = [any(lo <= z < hi for lo, hi in bands) for z in zs]
    if not any(in_u):
        d_in, d_out = 0, n_len
    else:
        first = in_u.index(True)
        last = n_len - 1 - in_u[::-1].index(True)
        d_out = first + (n_len - 1 - last)
        d_in = sum(1 for k in range(first + 1, last) if not in_u[k])
    d_0 = d_in + d_out
    k_m = sum(1 for i in range(n_len) if pds[i] and ds[i] <= m)
    a1 = 2 * n_len - 5 * (m + 1) * d_in - 2 * d_out - 5 * k_m - 5 * m + 6
    ineq1_ok = a1 <= 0 or Fraction(1 << a1, 1) < (x_cap + 1) ** 3
    ineq2_ok = 5 * (m + 1) * d_in + 2 * d_out <= 5 * (m + 1) * d_0
    return ineq1_ok and ineq2_ok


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

    # Exact stretch-level boundary cases: m = 1 (W -> 1+, 3/2), N = 0, N = 1, 9 -> 7
    w_near_one = Fraction(10**9 + 1, 10**9)
    w_half = Fraction(3, 2)
    boundary_ok = (
        compute_m(w_near_one.numerator, w_near_one.denominator) == 1
        and compute_m(3, 2) == 1
    )
    for w_b in (w_near_one, w_half):
        one = Fraction(1, 1)
        boundary_ok &= clause_a_exact_ok([], [], [], w_b, [(one, w_b)], w_b)
        boundary_ok &= clause_a_exact_ok([3], [2], [True], w_b, [(one, w_b)], w_b)
        boundary_ok &= clause_a_exact_ok([1], [1], [True], w_b, [(one, w_b)], w_b)
    x_97 = Fraction(9, 1) + Fraction(1, 10**6)
    l_97 = x_97 / w_half
    boundary_ok &= clause_a_exact_ok(
        [9, 7],
        [v2(10), v2(8)],
        [g_forward(9) == 3 * v2(10), g_forward(7) == 3 * v2(8)],
        w_half,
        [(l_97, x_97)],
        x_97,
    )
    checker.check(
        'exact boundary stretches (m = 1, N = 0, N = 1, tight 9 -> 7) hold',
        boundary_ok,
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

        # Cross-check backward gs against unconditional forward horizon G(x)
        for probe in {0, n_t // 2, n_t - 1}:
            if gs[probe] != g_forward(xs[probe]):
                lemmas_ok = False

        # Verify Lemma 2(i) at every step (including terminal x = 1)
        for i in range(n_t):
            if not (0 <= 3 * ds[i] <= gs[i]) or (1 << gs[i]) > (xs[i] + 1) ** 3:
                lemmas_ok = False

        # Verify Lemma 1 (T and O forms) and Lemma 2(ii)-(iii) along every step
        for i in range(n_t - 1):
            if (xs[i] & 1) == 0:
                if ds[i] != 0:
                    lemmas_ok = False
            else:
                if ds[i + 1] != ds[i] - 1:
                    lemmas_ok = False
                e_z = v2(3 * xs[i] + 1)
                if (e_z == 1) != (ds[i] >= 2):
                    lemmas_ok = False
                if e_z == 1 and 2 * xs[i + 1] <= 3 * xs[i]:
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
            fw = Fraction(w, 1)
            hi_num = max(20, min(500, (10 * max_val) // w))
            for _ in range(3):
                l1 = Fraction(rng.randint(10, hi_num), 10)
                bands: list[tuple[Fraction, Fraction]] = []
                lv = l1
                while lv <= max_val:
                    bands.append((lv, fw * lv))
                    lv = lv * 2 * fw * Fraction(rng.randint(10, 15), 10)
                x_cap = bands[-1][1]
                a = rng.randrange(0, len(odd_vals) - 2)
                b = rng.randrange(a + 2, len(odd_vals) + 1)
                if not clause_a_exact_ok(
                    odd_vals[a:b], odd_d[a:b], odd_pd[a:b], fw, bands, x_cap
                ):
                    ineq_ok = False
                checks += 1

    checker.check(
        'Lemmas 1-2 (T/O, forward-horizon G, Lemma 2(i)-(iii)) hold on all orbits',
        lemmas_ok,
    )
    checker.check(
        f'clause (a) holds exactly on all {checks} tight-X stretches across 10 widths',
        ineq_ok and checks > 0,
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
