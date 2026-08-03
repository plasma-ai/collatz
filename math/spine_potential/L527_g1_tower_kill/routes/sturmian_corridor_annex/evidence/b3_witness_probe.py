#!/usr/bin/env python3
"""P-STU exact corridor and critical-drift probe.

Bounds fixed before execution: 401 corridor blocks (claims checked only
through block 350) and 8192 critical placements.  All floors and every
log2(3) decision are exact integer computations.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

BLOCKS_BUILT = 401
BLOCKS_CHECKED = 350
CRITICAL_N = 8192


def floor_i_lambda(i: int) -> int:
    """floor(i log2(3)), exact because 3^i is not a power of two for i>0."""
    return (3**i).bit_length() - 1


def floor_alpha(kind: str, i: int) -> int:
    if kind == "lambda":
        return floor_i_lambda(i)
    if kind == "sqrt3":
        return isqrt(3 * i * i)
    if kind.startswith("rat:"):
        n, d = map(int, kind[4:].split("/"))
        return n * i // d
    raise ValueError(kind)


def alpha_bounds(kind: str) -> tuple[Fraction, Fraction]:
    """Strict rational lower/upper bounds sufficient for proof checks."""
    if kind == "lambda":
        # 3^12 > 2^19 and 3^41 < 2^65.
        assert 3**12 > 2**19 and 3**41 < 2**65
        return Fraction(19, 12), Fraction(65, 41)
    if kind == "sqrt3":
        # 19/11 < sqrt(3) < 26/15.
        assert 19**2 < 3 * 11**2 and 26**2 > 3 * 15**2
        return Fraction(19, 11), Fraction(26, 15)
    if kind.startswith("rat:"):
        x = Fraction(*map(int, kind[4:].split("/")))
        return x, x
    raise ValueError(kind)


def lambda_bounds() -> tuple[Fraction, Fraction]:
    assert 3**12 > 2**19 and 3**41 < 2**65
    return Fraction(19, 12), Fraction(65, 41)


CELLS = [
    # name, alpha kind, c, b, e, expected DIV under corrected constraint
    ("c0_critical", "lambda", 0, 3, 1, True),
    ("sqrt3_c1", "sqrt3", 1, 3, 1, True),
    ("two_c1", "rat:2/1", 1, 3, 1, True),
    ("seven_halves_c2", "rat:7/2", 2, 3, 1, True),
    ("scope_control_three_halves_c1", "rat:3/2", 1, 3, 1, False),
]


def div_certified(kind: str, c: int) -> bool:
    """Certify (log2(3)-1)*alpha > c using rational lower bounds."""
    if c == 0:
        return True
    lam_lo, _ = lambda_bounds()
    a_lo, _ = alpha_bounds(kind)
    return (lam_lo - 1) * a_lo > c


def div_refuted(kind: str, c: int) -> bool:
    """Certify (log2(3)-1)*alpha < c using rational upper bounds."""
    lam_lo, lam_hi = lambda_bounds()
    _, a_hi = alpha_bounds(kind)
    return (lam_hi - 1) * a_hi < c


def corridor_cell(name: str, kind: str, c: int, b: int, e: int,
                  expect_div: bool) -> dict:
    ds = [floor_alpha(kind, i) + b for i in range(1, BLOCKS_BUILT + 2)]
    gs = [c * i + e for i in range(1, BLOCKS_BUILT + 1)]
    word: list[int] = []
    starts = []
    for i in range(BLOCKS_BUILT):
        starts.append(len(word))
        word.extend([1] * ds[i])
        word.extend([0] * gs[i])

    depth = [0] * len(word)
    run = 0
    for k in range(len(word) - 1, -1, -1):
        run = run + 1 if word[k] else 0
        depth[k] = run
    score = [3 * depth[k] - 2 * k for k in range(len(word))]
    suffix = [-10**100] * (len(word) + 1)
    for k in range(len(word) - 1, -1, -1):
        suffix[k] = max(score[k], suffix[k + 1])
    pd = [score[k] >= suffix[k + 1] for k in range(len(word))]

    rows = []
    exact_inventory = True
    monotone_starts = True
    lower_bound_holds = True
    zero_pd = []
    mins = []
    for idx in range(20, BLOCKS_CHECKED):
        s = starts[idx]
        snext = starts[idx + 1]
        B = 3 * ds[idx] - 2 * s
        Bnext = 3 * ds[idx + 1] - 2 * snext
        Delta = 5 * ds[idx] + 2 * gs[idx] - 3 * ds[idx + 1]
        monotone_starts &= B > Bnext and Delta == B - Bnext
        expected = {s + ell for ell in range(ds[idx]) if 5 * ell <= Delta}
        got = {k for k in range(s, snext) if pd[k]}
        exact_inventory &= got == expected
        zero_pd.extend(k for k in got if word[k] == 0)
        if got:
            mind = min(depth[k] for k in got)
            # Since mind is integral, 5*mind >= 3*d_(i+1)-2*g_i.
            lower_bound_holds &= 5 * mind >= 3 * ds[idx + 1] - 2 * gs[idx]
            mins.append((idx + 1, mind))
        if idx in (20, 50, 100, 200, 349):
            rows.append({"block": idx + 1, "d_i": ds[idx], "g_i": gs[idx],
                         "B_i_minus_B_next": Delta,
                         "pd_count": len(got),
                         "min_pd_depth": min((depth[k] for k in got), default=None),
                         "lower_numerator": 3 * ds[idx + 1] - 2 * gs[idx]})

    tail_growth = mins[-1][1] > mins[len(mins)//2][1] > mins[0][1]
    div_ok = div_certified(kind, c)
    div_no = div_refuted(kind, c)
    scope_ok = div_ok if expect_div else div_no
    return {
        "name": name, "alpha": kind, "c": c, "b": b, "e": e,
        "expected_DIV": expect_div,
        "DIV_certified_by_rational_power_bounds": div_ok,
        "outside_DIV_certified_by_rational_power_bounds": div_no,
        "scope_expectation_met": scope_ok,
        "start_scores_strictly_decrease_blocks_21_to_350": monotone_starts,
        "pd_inventory_matches_formula_blocks_21_to_350": exact_inventory,
        "no_zero_position_pd": not zero_pd,
        "pd_depth_lower_bound_holds": lower_bound_holds,
        "sampled_min_pd_depth_grows": tail_growth,
        "sample_rows": rows,
    }


def exact_interval(num: int, den: int, scale: int = 10**12) -> dict:
    q, rem = divmod(num * scale, den)
    return {"lower": f"{q}/{scale}", "upper": f"{q + (1 if rem else 0)}/{scale}"}


def critical_separation() -> dict:
    floors = [floor_i_lambda(i) for i in range(CRITICAL_N)]
    gaps = [floors[i + 1] - floors[i] for i in range(CRITICAL_N - 1)]
    assert set(gaps) <= {1, 2}
    target = [2 * (i + 1).bit_length() - 2 for i in range(CRITICAL_N)]
    # target_i = 2 floor(log2(i+1)); bit_length-1 is exact.
    target = [2 * ((i + 1).bit_length() - 1) for i in range(CRITICAL_N)]
    delta = [0]
    for i, b_i in enumerate(gaps):
        delta.append(min(target[i + 1], delta[-1] + b_i - 1))
    pure = floors
    drift = [floors[i] - delta[i] for i in range(CRITICAL_N)]

    strict = all(drift[i] < drift[i + 1] for i in range(CRITICAL_N - 1))
    ascent = all(delta[i + 1] <= delta[i] + gaps[i] - 1
                 for i in range(CRITICAL_N - 1))
    only_long = all(delta[i + 1] == delta[i] or gaps[i] == 2
                    for i in range(CRITICAL_N - 1))
    no_two_short = all(not (gaps[i] == gaps[i + 1] == 1)
                       for i in range(len(gaps) - 1))
    lag = [target[i] - delta[i] for i in range(CRITICAL_N)]
    # The sole lag 3 occurs at i=3; thereafter the no-two-short property
    # catches every size-2 target jump within two long letters.
    lag_bound = max(lag) <= 3 and max(lag[4:]) <= 2
    drift_sublinear_bound = delta[-1] * 1000 < CRITICAL_N * 10

    checkpoints = {64, 256, 1024, 4096, CRITICAL_N}
    pp = pd = 0
    den = 1
    sums = []
    for i in range(CRITICAL_N):
        if i:
            pp *= 3
            pd *= 3
            den *= 3
        pp += 1 << pure[i]
        pd += 1 << drift[i]
        N = i + 1
        if N in checkpoints:
            sums.append({
                "N": N,
                "pure_interval": exact_interval(pp, den),
                "drift_interval": exact_interval(pd, den),
                "pure_fraction_sha256": hashlib.sha256(f"{pp}/{den}".encode()).hexdigest(),
                "drift_fraction_sha256": hashlib.sha256(f"{pd}/{den}".encode()).hexdigest(),
                "denominator_bits": den.bit_length(),
            })

    pure_term_bounds = all((1 << pure[i]) <= 3**i < (1 << (pure[i] + 1))
                           for i in range(CRITICAL_N))
    # delta >= target-3 (and >=target-2 from i=4) gives a summable majorant;
    # proved from no-two-short in PROOF_NOTE.md.
    summable_majorant = all(delta[i] >= target[i] - 3 for i in range(CRITICAL_N))
    return {
        "placements": CRITICAL_N,
        "pure_theta_in_unit_interval_exact": pure_term_bounds,
        "pure_deficit_sum_at_least_N_over_2": 2 * pp >= CRITICAL_N * den,
        "drift_placements_strictly_increasing": strict,
        "ascent_law": ascent,
        "drift_increases_only_on_long_letters": only_long,
        "no_two_consecutive_short_letters": no_two_short,
        "target_minus_drift_max": max(lag),
        "delta_at_final_index": delta[-1],
        "target_at_final_index": target[-1],
        "summable_majorant_delta_ge_target_minus_3": summable_majorant and lag_bound,
        "finite_sublinear_sanity": drift_sublinear_bound,
        "partial_sums_exact_intervals": sums,
    }


def main() -> None:
    cells = [corridor_cell(*cell) for cell in CELLS]
    crit = critical_separation()
    checks = {
        "all_cell_scope_controls": all(c["scope_expectation_met"] for c in cells),
        "all_live_cells_exact_pd_formula": all(
            c["pd_inventory_matches_formula_blocks_21_to_350"]
            and c["start_scores_strictly_decrease_blocks_21_to_350"]
            and c["no_zero_position_pd"]
            and c["pd_depth_lower_bound_holds"]
            and c["sampled_min_pd_depth_grows"]
            for c in cells if c["expected_DIV"]),
        "critical_drift_construction": all([
            crit["drift_placements_strictly_increasing"], crit["ascent_law"],
            crit["drift_increases_only_on_long_letters"],
            crit["summable_majorant_delta_ge_target_minus_3"],
            crit["finite_sublinear_sanity"],
        ]),
        "pure_control_is_dichotomy_dead": (
            crit["pure_theta_in_unit_interval_exact"] and
            crit["pure_deficit_sum_at_least_N_over_2"]),
    }
    report = {"bounds": {"blocks_built": BLOCKS_BUILT,
                         "blocks_checked_through": BLOCKS_CHECKED,
                         "critical_placements": CRITICAL_N},
              "corridor_cells": cells, "critical_separation": crit,
              "checks": checks,
              "verdict": "CORRECTED_LIVE_CELLS_AND_DRIFT_SEPARATION_SURVIVE"
                         if all(checks.values()) else "FALSIFIER_FIRES"}
    out = Path(__file__).with_name("output.json")
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    print(f"WROTE {out}")
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
