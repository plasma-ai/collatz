# 3.14
"""The ANCHOR FREE ZONE and its executable subsumption test.

Two rows already on this tree, both tier 0 `proved`, pin every anchor of every
positive T-orbit into a half-plane of the (O, d) diagram:

  (F1) L308 (TL3) elapsed-clock integer form (a):
          (x_k + 1) * 2^(2k - O_k)  <=  (x_0 + 1) * 3^k
       whose odd-clock corollary (proved here in three lines, and checked) is
          2^{O_k} * (x_k + 1)  <=  3^{O_k} * (M + 1).
  (F2) L521's LOCK primitive (cited at L578(a)):  2^{d_r} | x_r + 1, so
          2^{d_r} <= x_r + 1.

  (F3) FREE ZONE.  Combining,  2^{d_r + O_r} <= 3^{O_r} (M + 1),  i.e.
          d_r <= (log2 3 - 1) O_r + log2(M + 1)          (odd clock)
          d_r <= O_r - (2 - log2 3) r + log2(M + 1)      (elapsed clock).
       Every (O, d) above that line is UNREACHABLE on a realized orbit.

Any candidate exclusion whose demand region lies in the free zone is empty at
late times for free: it excludes nothing that the two rows above had not already
excluded, with no exception clause.  This module makes that a decision
procedure -- give it a region, it returns the exact O-window inside which the
region can live at all, or 0 if the region is empty outright.  The window
scan's finite inventory is an explicit cap held by a hard assertion (red exit
when the region still fires at the cap), never a silent artifact.

All arithmetic is exact integer arithmetic; no floating point in any decision.

Every displayed result family is asserted against the exact vector EXPECTED
below, so the run exits 1 on any mismatch, and a printed status other than
PASS can never exit 0.  Named firing controls, one per family; each must make
the run exit 1:

  c_rows_count_plus_one        adds one to the computed regression counter
  c_anchor_all_odd             reclassifies every odd point as an anchor, so
                               the anchor count must reject 149941
  c_ladder_window_plus_one     adds one to a computed ladder window entry
  c_bracket_endpoint_plus_one  adds one to a reported rational bracket endpoint
  c_floor_hits_plus_one        adds one to the late conductor-floor count
  c_census_all_odd             runs the filed censuses with every odd point
                               counted as an anchor
  c_window_cap_3000            computes the d >= O demand window at
                               M = 2^2000 - 1 (true window 4818) under a 3000
                               cap; the hard cap assertion must fire
  c_status_fail                forces the closing status to FAIL

Usage:  python3 main.py [OUTPUT_DIR] [--control NAME]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from collections.abc import Callable
from fractions import Fraction
from pathlib import Path
from typing import Any

CONTROLS = (
    'none',
    'c_rows_count_plus_one',
    'c_anchor_all_odd',
    'c_ladder_window_plus_one',
    'c_bracket_endpoint_plus_one',
    'c_floor_hits_plus_one',
    'c_census_all_odd',
    'c_window_cap_3000',
    'c_status_fail',
)
CONTROL = 'none'


def T(x: int) -> int:
    """Return one shortcut Collatz step T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v2(n: int) -> int:
    """Return the 2-adic valuation of positive integer n."""
    if n <= 0:
        raise AssertionError(f'v2 requires positive integer, got {n}')
    return (n & -n).bit_length() - 1


# --------------------------------------------------------------- the two rows


def ceiling_holds(M: int, x: int, odd: int) -> bool:
    """(F1) odd-clock form:  2^O (x+1) <= 3^O (M+1)."""
    return (1 << odd) * (x + 1) <= 3**odd * (M + 1)


def elapsed_ceiling_holds(M: int, x: int, time: int, odd: int) -> bool:
    """(F1) L308 TL3(a) as written:  (x+1) 2^(2k-O) <= (M+1) 3^k."""
    e = 2 * time - odd
    lhs = (x + 1) * (1 << e) if e >= 0 else Fraction(x + 1, 1 << -e)
    return lhs <= (M + 1) * 3**time


def verify_rows(seed_hi: int, steps: int) -> dict[str, int]:
    """Regression: both ceiling forms and the LOCK on real orbits.

    The LOCK is checked at every odd point; anchors -- maximal-odd-run
    starts, the subset of odd points whose predecessor is even (or the
    orbit start) -- are counted beside the odd points, and both counts
    are asserted in EXPECTED.
    """
    checks = 0
    lock_checks = 0
    anchors = 0
    for M in range(1, seed_hi + 1):
        x, odd, prev_odd = M, 0, False
        for k in range(steps):
            if not ceiling_holds(M, x, odd):
                raise AssertionError(f'ceiling_holds failed at {(M, k)}')
            if not elapsed_ceiling_holds(M, x, k, odd):
                raise AssertionError(f'elapsed_ceiling_holds failed at {(M, k)}')
            checks += 2
            if x % 2:
                d = v2(x + 1)
                if (1 << d) > x + 1:
                    raise AssertionError(f'LOCK inequality failed at {(M, k, x, d)}')
                lock_checks += 1
                if CONTROL == 'c_anchor_all_odd' or not prev_odd:
                    anchors += 1
                odd += 1
                prev_odd = True
            else:
                prev_odd = False
            x = T(x)
    if CONTROL == 'c_rows_count_plus_one':
        checks += 1
    return {
        'ceiling_checks': checks,
        'lock_checks_odd_points': lock_checks,
        'anchors': anchors,
    }


# ------------------------------------------------------- the decision routine


def d_max_under_ceiling(M: int, odd_cnt: int) -> int:
    """Return the largest depth d with 2^{d + odd_cnt} <= 3^{odd_cnt} (M + 1)."""
    cap = 3**odd_cnt * (M + 1)
    return max(0, cap.bit_length() - 1 - odd_cnt)


def free_zone_window(
    region: Callable[[int, int], bool], M: int, o_cap: int = 3000
) -> int:
    """Return largest O < o_cap for which region can hold at an anchor of seed M.

    ``region(O, d) -> bool`` is an upward-closed exact predicate in d, so only
    ``d = d_max(O)`` needs testing. If the region still fires at ``O = o_cap``,
    raises AssertionError instead of returning the cap as the window.
    """
    best = 0
    for odd_cnt in range(1, o_cap + 1):
        d = d_max_under_ceiling(M, odd_cnt)
        if d >= 1 and region(odd_cnt, d):
            best = odd_cnt
    if best >= o_cap:
        raise AssertionError(
            f'window cap artifact: region still fires at the O = {o_cap} cap'
        )
    return best


# ------------------------------------------------- the ladder's three regions


def region_near_critical(odd_cnt: int, d: int) -> bool:
    """Return whether 3^{41 O} < 2^{55 d} (the 14/41 strip)."""
    return 3 ** (41 * odd_cnt) < 1 << (55 * d)


def region_conductor_floor(odd_cnt: int, d: int) -> bool:
    """Return whether 2^d > 3^O (conductor-floor firing region)."""
    return (1 << d) > 3**odd_cnt


def region_l328_face(eps: Fraction) -> Callable[[int, int], bool]:
    """Return exact integer predicate for d/O > log2(3) - eps."""
    num, den = eps.numerator, eps.denominator

    def region(odd_cnt: int, d: int) -> bool:
        # d/O > log2 3 - eps  <=>  2^{den*d + num*O} > 3^{den*O}
        return (1 << (den * d + num * odd_cnt)) > 3 ** (den * odd_cnt)

    return region


def region_depth_demand(odd_cnt: int, d: int) -> bool:
    """Return whether d >= O (upward-closed depth-demand family)."""
    return d >= odd_cnt


def ladder_table(seeds: list[int]) -> dict[str, Any]:
    """Compute free-zone windows across the ladder regions for each seed."""
    rows: list[dict[str, int]] = []
    for M in seeds:
        rows.append(
            {
                'M': M,
                'log2_M_plus_1_floor': (M + 1).bit_length() - 1,
                'window_14_41_strip': free_zone_window(region_near_critical, M),
                'window_conductor_floor': free_zone_window(region_conductor_floor, M),
                'window_l328_face_eps_1_over_10': free_zone_window(
                    region_l328_face(Fraction(1, 10)), M
                ),
                'window_l328_face_eps_1_over_2': free_zone_window(
                    region_l328_face(Fraction(1, 2)), M
                ),
                'window_l328_face_eps_9_over_10': free_zone_window(
                    region_l328_face(Fraction(9, 10)), M
                ),
            }
        )
    if CONTROL == 'c_ladder_window_plus_one':
        rows[0]['window_14_41_strip'] += 1
    return {'rows': rows}


def demand_window() -> dict[str, object]:
    """Compute the d >= O window at M = 2^2000 - 1 under the configured cap."""
    o_cap = 3000 if CONTROL == 'c_window_cap_3000' else 6000
    window = free_zone_window(region_depth_demand, 2**2000 - 1, o_cap=o_cap)
    return {'region': 'd >= O', 'M': '2^2000 - 1', 'window': window}


def closed_form_checks() -> dict[str, object]:
    """Verify the closed-form windows as exact integer certificates."""
    out: dict[str, object] = {}
    # Strip window:  NC + ceiling  =>  2^{55 O} < 3^{14 O} (M+1)^{55}.
    # Largest O for M = 2^b - 1 (so log2(M+1) = b), for a few b.
    strip_windows = {}
    for b in (10, 20, 40, 80):
        M = (1 << b) - 1
        odd_cnt = 1
        while (1 << (55 * odd_cnt)) < 3 ** (14 * odd_cnt) * (M + 1) ** 55:
            odd_cnt += 1
        strip_windows[f'log2(M+1)={b}'] = odd_cnt - 1
    out['strip_window_closed_form'] = strip_windows
    # slope certificate: 55 - 14 log2 3 > 0 and 55/(55 - 14 log2 3) < 1.6764
    if not (2**55 > 3**14):  # 55 > 14 log2 3
        raise AssertionError('55 > 14 log2 3 certificate failed')
    if 3**14 != 4782969 or 2**55 != 36028797018963968:
        raise AssertionError('exact power constants failed')
    # 1.6763 < 55/(55 - 14 log2 3) < 1.6764  via rational bounds on log2 3
    lo, hi = Fraction(15849, 10000), Fraction(158497, 100000)  # bracket log2 3
    if not (2**15849 < 3**10000 and 2**158497 > 3**100000):
        raise AssertionError('rational log2(3) bracket failed')
    # larger log2 3 bound -> smaller denominator -> larger quotient
    w_lo = Fraction(55) / (55 - 14 * lo)
    w_hi = Fraction(55) / (55 - 14 * hi)
    if CONTROL == 'c_bracket_endpoint_plus_one':
        w_lo += 1
    out['strip_window_slope_bracket'] = [str(w_lo), str(w_hi)]
    if not (Fraction(16762, 10000) < w_lo < w_hi < Fraction(16763, 10000)):
        raise AssertionError(f'strip slope bracket failed: {(str(w_lo), str(w_hi))}')
    # Conductor floor window: 2^d > 3^O with the ceiling forces 2^O < M+1.
    out['conductor_floor_window_rule'] = 'O < log2(M+1)'
    # Clearance cap (L578(a) Q<=5d at a pd anchor, then the ceiling):
    out['clearance_cap'] = 'Q_r <= 5 d_r <= 5(log2 3 - 1) O_r + 5 log2(M+1)'
    return out


def attainability(seed_hi: int, steps: int) -> dict[str, object]:
    """Measure how close real orbits come to the free-zone boundary."""
    best = None  # max over anchors of (2^{d+O}) / (3^O (M+1)) as a Fraction
    best_at: tuple[int, int, int, int] | None = None
    strip_hits = 0
    floor_hits = 0
    for M in range(1, seed_hi + 1):
        x, odd, prior = M, 0, 0
        for k in range(steps):
            d = v2(x + 1) if x % 2 else 0
            if d and (k == 0 or prior == 0):
                ratio = Fraction(1 << (d + odd), 3**odd * (M + 1))
                if best is None or ratio > best:
                    best, best_at = ratio, (M, k, odd, d)
                if k >= M.bit_length():
                    strip_hits += region_near_critical(odd, d) if odd else 0
                    floor_hits += region_conductor_floor(odd, d) if odd else 0
            prior = d
            if x % 2:
                odd += 1
            x = T(x)
    if CONTROL == 'c_floor_hits_plus_one':
        floor_hits += 1
    if best_at is None:
        raise AssertionError('no anchor recorded in attainability scan')
    return {
        'max_2^(d+O)_over_3^O(M+1)': str(best),
        'attained_at_(M,time,O,d)': list(best_at),
        'late_strip_hits': strip_hits,
        'late_conductor_floor_hits': floor_hits,
    }


# ----------------------------------------------------------- the filed census


def strip_window_bound(M: int) -> int:
    """Return largest O allowed by 2^{55 O} < 3^{14 O} (M + 1)^{55}."""
    rhs = (M + 1) ** 55
    odd_cnt = 1
    while (1 << (55 * odd_cnt)) < 3 ** (14 * odd_cnt) * rhs:
        odd_cnt += 1
    return odd_cnt - 1


def census(lo: int, hi: int) -> dict[str, int]:
    """Run one filed finite-seed census of late depth-strip and floor anchors.

    Anchors are maximal-odd-run starts; ``c_census_all_odd`` deliberately
    reclassifies every odd point as an anchor and must exit 1. Each orbit is
    scanned until the exact combined strip window excludes every later hit.
    """
    strip_hits = []
    floor_hits = 0
    per_seed: dict[int, int] = {}
    for M in range(lo, hi + 1):
        bound = strip_window_bound(M)
        x, odd, prev_odd, k = M, 0, False, 0
        while odd <= bound:
            if x % 2:
                d = v2(x + 1)
                anchor = CONTROL == 'c_census_all_odd' or not prev_odd
                if anchor and odd and k >= M.bit_length():
                    if region_near_critical(odd, d):
                        strip_hits.append((M, k, odd, d))
                        per_seed[M] = per_seed.get(M, 0) + 1
                    if region_conductor_floor(odd, d):
                        floor_hits += 1
                prev_odd = True
                odd += 1
            else:
                prev_odd = False
            x = T(x)
            k += 1
    return {
        'strip_hits': len(strip_hits),
        'seeds_hit': len(per_seed),
        'max_O': max((h[2] for h in strip_hits), default=0),
        'max_time': max((h[1] for h in strip_hits), default=0),
        'max_hits_per_seed': max(per_seed.values(), default=0),
        'conductor_floor_hits': floor_hits,
    }


def census_checks() -> tuple[dict[str, int], dict[str, int]]:
    """Verify both filed census clauses with explicit AssertionError checks."""
    small = census(1, 6000)
    # filed clause 1: every late depth-strip anchor over seeds 1..6000 has
    # O_r <= 8 and time r <= 14.
    if not (small['max_O'] <= 8 and small['max_time'] <= 14):
        raise AssertionError(f'small census clause failed: {small}')
    large = census(200001, 240000)
    # filed clause 2: seeds 200001..240000 carry exactly 123 late strip
    # anchors, all with O_r <= 11, and no seed carries two.
    if large['strip_hits'] != 123:
        raise AssertionError(f'large census strip_hits mismatch: {large}')
    if not (large['max_O'] <= 11 and large['max_hits_per_seed'] <= 1):
        raise AssertionError(f'large census max_O/per_seed failed: {large}')
    # filed conductor census: zero hits in both ranges.
    if small['conductor_floor_hits'] != 0:
        raise AssertionError(f'small census conductor hits nonzero: {small}')
    if large['conductor_floor_hits'] != 0:
        raise AssertionError(f'large census conductor hits nonzero: {large}')
    return small, large


# --------------------------------------------------- the exact result vector

EXPECTED: dict[str, object] = {
    'rows_regression': {
        'ceiling_checks': 600000,
        'lock_checks_odd_points': 149941,
        'anchors': 134021,
    },
    'ladder_windows': {
        'rows': [
            {
                'M': 2**10 - 1,
                'log2_M_plus_1_floor': 10,
                'window_14_41_strip': 16,
                'window_conductor_floor': 9,
                'window_l328_face_eps_1_over_10': 10,
                'window_l328_face_eps_1_over_2': 19,
                'window_l328_face_eps_9_over_10': 96,
            },
            {
                'M': 2**20 - 1,
                'log2_M_plus_1_floor': 20,
                'window_14_41_strip': 33,
                'window_conductor_floor': 19,
                'window_l328_face_eps_1_over_10': 21,
                'window_l328_face_eps_1_over_2': 38,
                'window_l328_face_eps_9_over_10': 197,
            },
            {
                'M': 2**40 - 1,
                'log2_M_plus_1_floor': 40,
                'window_14_41_strip': 66,
                'window_conductor_floor': 39,
                'window_l328_face_eps_1_over_10': 43,
                'window_l328_face_eps_1_over_2': 79,
                'window_l328_face_eps_9_over_10': 397,
            },
            {
                'M': 2**100 - 1,
                'log2_M_plus_1_floor': 100,
                'window_14_41_strip': 166,
                'window_conductor_floor': 99,
                'window_l328_face_eps_1_over_10': 110,
                'window_l328_face_eps_1_over_2': 199,
                'window_l328_face_eps_9_over_10': 997,
            },
        ]
    },
    'closed_form': {
        'strip_window_closed_form': {
            'log2(M+1)=10': 16,
            'log2(M+1)=20': 33,
            'log2(M+1)=40': 67,
            'log2(M+1)=80': 134,
        },
        'strip_window_slope_bracket': ['275000/164057', '2750000/1640521'],
        'conductor_floor_window_rule': 'O < log2(M+1)',
        'clearance_cap': 'Q_r <= 5 d_r <= 5(log2 3 - 1) O_r + 5 log2(M+1)',
    },
    'attainability': {
        'max_2^(d+O)_over_3^O(M+1)': '1',
        'attained_at_(M,time,O,d)': [1, 0, 0, 1],
        'late_strip_hits': 65,
        'late_conductor_floor_hits': 0,
    },
    'census_seeds_1_6000': {
        'strip_hits': 73,
        'seeds_hit': 73,
        'max_O': 8,
        'max_time': 14,
        'max_hits_per_seed': 1,
        'conductor_floor_hits': 0,
    },
    'census_seeds_200001_240000': {
        'strip_hits': 123,
        'seeds_hit': 123,
        'max_O': 10,
        'max_time': 21,
        'max_hits_per_seed': 1,
        'conductor_floor_hits': 0,
    },
    'demand_window': {'region': 'd >= O', 'M': '2^2000 - 1', 'window': 4818},
}


def main() -> int:
    """Run all anchor free-zone subsumption checks and write JSON output."""
    global CONTROL
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'output_dir',
        nargs='?',
        type=Path,
        default=Path(__file__).resolve().parent / 'output',
    )
    parser.add_argument(
        '--control',
        choices=CONTROLS,
        default='none',
        help='named firing control; every choice but "none" must make the run exit 1',
    )
    args = parser.parse_args()
    CONTROL = args.control
    args.output_dir.mkdir(parents=True, exist_ok=True)

    census_small, census_large = census_checks()
    result = {
        'instrument': 'anchor free zone / subsumption test',
        'arithmetic': 'exact integers and Fractions; no floating point',
        'control': CONTROL,
        'python': platform.python_version(),
        'rows_regression': verify_rows(1500, 200),
        'ladder_windows': ladder_table([2**10 - 1, 2**20 - 1, 2**40 - 1, 2**100 - 1]),
        'closed_form': closed_form_checks(),
        'attainability': attainability(4000, 200),
        'census_seeds_1_6000': census_small,
        'census_seeds_200001_240000': census_large,
        'demand_window': demand_window(),
    }
    # the exact-vector gate: every displayed count, window, bracket, census
    # figure, and attainability result is verified, never merely printed.
    for family, expected in EXPECTED.items():
        if result[family] != expected:
            raise AssertionError(f'{family}: expected {expected}, got {result[family]}')
    result['status'] = 'FAIL' if CONTROL == 'c_status_fail' else 'PASS'
    # the closing status is itself gated: a FAIL status can never exit 0.
    if result['status'] != 'PASS':
        raise AssertionError('closing status is not PASS')
    result['source_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    dest = args.output_dir / 'free_zone_test.json'
    dest.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, indent=2, sort_keys=True))
    print(f'WROTE {dest}')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f'FAIL {exc}')
        raise SystemExit(1) from exc
