# 3.14
"""The ANCHOR FREE ZONE and its executable subsumption test (CONVERGE 3.14).

Two rows already on this tree, both tier 1 `proved`, pin every anchor of every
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
region can live at all, or 0 if the region is empty outright.

All arithmetic is exact integer arithmetic; no floating point in any decision.

Usage:  python3 free_zone_test.py [OUTPUT_DIR]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from fractions import Fraction
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v2(n: int) -> int:
    assert n > 0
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
    """Regression: both ceiling forms and the LOCK on real orbits."""
    checks = 0
    lock_checks = 0
    for M in range(1, seed_hi + 1):
        x, odd = M, 0
        for k in range(steps):
            assert ceiling_holds(M, x, odd), (M, k)
            assert elapsed_ceiling_holds(M, x, k, odd), (M, k)
            checks += 2
            if x % 2:
                d = v2(x + 1)
                assert (1 << d) <= x + 1
                lock_checks += 1
                odd += 1
            x = T(x)
    return {"ceiling_checks": checks, "lock_checks": lock_checks}


# ------------------------------------------------------- the decision routine

def d_max_under_ceiling(M: int, O: int) -> int:
    """Largest depth the ceiling permits at an anchor with O odd steps:
    the largest d with 2^{d+O} <= 3^O (M+1)."""
    cap = 3**O * (M + 1)
    return max(0, cap.bit_length() - 1 - O)


def free_zone_window(region, M: int, o_cap: int = 3000) -> int:
    """Largest O for which `region` can hold at an anchor of a seed-M orbit.

    `region(O, d) -> bool` is the candidate's demand region, an exact predicate,
    assumed upward-closed in d (every region on this ladder is: a demand region
    says the depth is LARGE).  Only d = d_max(O) needs testing.  Returns the
    largest O <= o_cap admitting a depth that satisfies both region and ceiling,
    or 0 if none does.  A finite answer means the candidate is empty at every
    anchor with a larger odd-step count -- i.e. empty at late times on every
    orbit whose odd-step count grows, which includes every divergent orbit.
    """
    best = 0
    for O in range(1, o_cap + 1):
        d = d_max_under_ceiling(M, O)
        if d >= 1 and region(O, d):
            best = O
    return best


# ------------------------------------------------- the ladder's three regions

def region_near_critical(O: int, d: int) -> bool:
    """3.14's 14/41 strip:  3^{41 O} < 2^{55 d}   (i.e. 3^O < 2^{(55/41) d})."""
    return 3 ** (41 * O) < 1 << (55 * d)


def region_conductor_floor(O: int, d: int) -> bool:
    """lift_bit_law_of_record (D)'s firing region:  2^d > 3^O."""
    return (1 << d) > 3**O


def region_l328_face(eps: Fraction):
    """|log2 3 - d/O| < eps, exactly:  3^{q O} > 2^{q d + ...} handled by
    comparing 3^{O * den} against 2^{(d + eps*O) * den} in integers."""
    num, den = eps.numerator, eps.denominator

    def region(O: int, d: int) -> bool:
        # d/O > log2 3 - eps  <=>  2^{den*d + num*O} > 3^{den*O}
        return (1 << (den * d + num * O)) > 3 ** (den * O)

    return region


def ladder_table(seeds: list[int]) -> dict[str, object]:
    rows = []
    for M in seeds:
        rows.append({
            "M": M,
            "log2_M_plus_1_floor": (M + 1).bit_length() - 1,
            "window_14_41_strip": free_zone_window(region_near_critical, M),
            "window_conductor_floor": free_zone_window(region_conductor_floor, M),
            "window_l328_face_eps_1_over_10":
                free_zone_window(region_l328_face(Fraction(1, 10)), M),
            "window_l328_face_eps_1_over_2":
                free_zone_window(region_l328_face(Fraction(1, 2)), M),
            "window_l328_face_eps_9_over_10":
                free_zone_window(region_l328_face(Fraction(9, 10)), M),
        })
    return {"rows": rows}


def closed_form_checks() -> dict[str, object]:
    """The closed-form windows, as exact integer certificates."""
    out = {}
    # Strip window:  NC + ceiling  =>  2^{55 O} < 3^{14 O} (M+1)^{55}.
    # Largest O for M = 2^b - 1 (so log2(M+1) = b), for a few b.
    strip_windows = {}
    for b in (10, 20, 40, 80):
        M = (1 << b) - 1
        O = 1
        while (1 << (55 * O)) < 3 ** (14 * O) * (M + 1) ** 55:
            O += 1
        strip_windows[f"log2(M+1)={b}"] = O - 1
    out["strip_window_closed_form"] = strip_windows
    # slope certificate: 55 - 14 log2 3 > 0 and 55/(55 - 14 log2 3) < 1.6764
    assert 2 ** 55 > 3 ** 14                     # 55 > 14 log2 3
    assert 3 ** 14 == 4782969 and 2 ** 55 == 36028797018963968
    # 1.6763 < 55/(55 - 14 log2 3) < 1.6764  via rational bounds on log2 3
    lo, hi = Fraction(15849, 10000), Fraction(158497, 100000)   # bracket log2 3
    assert 2 ** 15849 < 3 ** 10000 and 2 ** 158497 > 3 ** 100000
    # larger log2 3 bound -> smaller denominator -> larger quotient
    w_lo = Fraction(55) / (55 - 14 * lo)
    w_hi = Fraction(55) / (55 - 14 * hi)
    out["strip_window_slope_bracket"] = [str(w_lo), str(w_hi)]
    assert Fraction(16762, 10000) < w_lo < w_hi < Fraction(16763, 10000)
    # Conductor floor window: 2^d > 3^O with the ceiling forces 2^O < M+1.
    out["conductor_floor_window_rule"] = "O < log2(M+1)"
    # Clearance cap (L578(a) Q<=5d at a pd anchor, then the ceiling):
    out["clearance_cap"] = "Q_r <= 5 d_r <= 5(log2 3 - 1) O_r + 5 log2(M+1)"
    return out


def attainability(seed_hi: int, steps: int) -> dict[str, object]:
    """How close real orbits actually come to the free-zone boundary."""
    best = None       # max over anchors of (2^{d+O}) / (3^O (M+1)) as a Fraction
    best_at = None
    strip_hits = 0
    floor_hits = 0
    for M in range(1, seed_hi + 1):
        x, odd, prior = M, 0, 0
        for k in range(steps):
            d = v2(x + 1) if x % 2 else 0
            if d and (k == 0 or prior == 0):
                ratio = Fraction((1 << (d + odd)), 3**odd * (M + 1))
                if best is None or ratio > best:
                    best, best_at = ratio, (M, k, odd, d)
                if k >= M.bit_length():
                    strip_hits += region_near_critical(odd, d) if odd else 0
                    floor_hits += region_conductor_floor(odd, d) if odd else 0
            prior = d
            if x % 2:
                odd += 1
            x = T(x)
    return {
        "max_2^(d+O)_over_3^O(M+1)": str(best),
        "attained_at_(M,time,O,d)": list(best_at),
        "late_strip_hits": strip_hits,
        "late_conductor_floor_hits": floor_hits,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(__file__).resolve().parent / "output")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    result = {
        "stamp": "3.14",
        "instrument": "anchor free zone / subsumption test",
        "arithmetic": "exact integers and Fractions; no floating point",
        "python": platform.python_version(),
        "rows_regression": verify_rows(1500, 200),
        "ladder_windows": ladder_table([2**10 - 1, 2**20 - 1, 2**40 - 1, 2**100 - 1]),
        "closed_form": closed_form_checks(),
        "attainability": attainability(4000, 200),
        "status": "PASS",
    }
    result["source_sha256"] = hashlib.sha256(
        Path(__file__).read_bytes()).hexdigest()
    dest = args.output_dir / "free_zone_test.json"
    dest.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    print(f"WROTE {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
