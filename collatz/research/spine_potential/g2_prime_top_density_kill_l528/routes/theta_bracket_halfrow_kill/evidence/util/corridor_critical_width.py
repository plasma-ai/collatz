#!/usr/bin/env python3
"""Certify finite-L critical widths after the registered mutation miss."""

from fractions import Fraction
import json
from pathlib import Path
import sys

import probe as base


HERE = Path(__file__).resolve().parent


def hard_guard() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("REGISTERED-DOMAIN GUARD: no arguments")


def absolute_iv(iv):
    lo, hi = iv
    if lo >= 0:
        return lo, hi
    if hi <= 0:
        return -hi, -lo
    return Fraction(0), max(-lo, hi)


def unique_path(theta_num, theta_den, j0):
    stats = base.CertStats()
    dp = {0: ""}
    prefixes = []
    for ell in range(1, base.LENGTH + 1):
        ndp = {}
        for a, word in dp.items():
            for da in (0, 1):
                aa = a + da
                decision = base.inside(
                    theta_num,
                    theta_den,
                    j0,
                    ell,
                    aa,
                    width_mu=Fraction(1),
                    width_const=Fraction(-1),
                    stats=stats,
                )
                if decision is None:
                    raise RuntimeError("unresolved lambda comparison")
                if decision:
                    if aa in ndp:
                        raise RuntimeError("multiple lambda paths merge")
                    ndp[aa] = word + str(1 + da)
        if len(ndp) != 1:
            raise RuntimeError(
                f"lambda prefix not unique at ell={ell}: {len(ndp)} states"
            )
        aa = next(iter(ndp))
        prefixes.append((ell, aa))
        dp = ndp
    return next(iter(dp.values())), prefixes


def critical_row(theta_num, theta_den, j0):
    word, prefixes = unique_path(theta_num, theta_den, j0)
    abs_intervals = []
    for ell, a in prefixes:
        A = Fraction(a + ell)
        B = Fraction(a + 2 * ell)
        dev = base.affine_iv(
            A,
            -B,
            Fraction(-1),
            base.ramp_iv(theta_num, theta_den, j0, ell),
        )
        abs_intervals.append((ell, a, *absolute_iv(dev)))
    max_abs_lo = max(row[2] for row in abs_intervals)
    max_abs_hi = max(row[3] for row in abs_intervals)
    critical_candidates = [
        {"ell": ell, "a": a, "abs_lo": str(lo), "abs_hi": str(hi)}
        for ell, a, lo, hi in abs_intervals
        if hi >= max_abs_lo
    ]
    width_min_iv = (2 * max_abs_lo, 2 * max_abs_hi)
    delta_iv = (
        (base.MU_LO - 1) - width_min_iv[1],
        (base.MU_HI - 1) - width_min_iv[0],
    )
    count, stats, _ = base.corridor_count(
        theta_num,
        theta_den,
        j0,
        width_mu=Fraction(1),
        width_const=Fraction(-501, 500),
    )
    return {
        "theta": [theta_num, theta_den],
        "j0": j0,
        "unique_word_sha256": __import__("hashlib").sha256(word.encode()).hexdigest(),
        "critical_prefix_candidates": critical_candidates,
        "W_min_interval": [str(x) for x in width_min_iv],
        "delta_critical_interval": [str(x) for x in delta_iv],
        "delta_critical_float_orientation_only": [float(x) for x in delta_iv],
        "lambda_minus_1_over_1000_above_W_min": Fraction(1, 1000) < delta_iv[0],
        "lambda_minus_1_over_500_below_W_min": Fraction(1, 500) > delta_iv[1],
        "count_at_lambda_minus_1_over_500": str(count),
        "exact_one_at_lambda_minus_1_over_500": count == 1,
        "certification": base.stat_json(stats),
    }


def main():
    hard_guard()
    rows = [
        critical_row(tn, td, j0)
        for tn, td in base.SPECS
        for j0 in base.ANCHORS
    ]
    result = {
        "probe": "P1_critical_width_deepening",
        "digest_note": (
            "unique_word_sha256 is the digest of the computed unique "
            "lambda-corridor word for that row, not of a repository file"
        ),
        "rows": rows,
        "all_1_over_1000_misses_explained": all(
            row["lambda_minus_1_over_1000_above_W_min"] for row in rows
        ),
        "one_over_500_flips_at_least_one": any(
            not row["exact_one_at_lambda_minus_1_over_500"] for row in rows
        ),
    }
    result["deepening_pass"] = (
        result["all_1_over_1000_misses_explained"]
        and result["one_over_500_flips_at_least_one"]
    )
    (HERE / "critical_width.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print("RESULT " + json.dumps(
        {
            "deepening_pass": result["deepening_pass"],
            "counts": [
                row["count_at_lambda_minus_1_over_500"] for row in rows
            ],
            "critical_deltas": [
                row["delta_critical_float_orientation_only"] for row in rows
            ],
        },
        sort_keys=True,
    ))
    raise SystemExit(0 if result["deepening_pass"] else 1)


if __name__ == "__main__":
    main()

