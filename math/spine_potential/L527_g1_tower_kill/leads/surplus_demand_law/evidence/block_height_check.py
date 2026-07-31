#!/usr/bin/env python3
"""Exact finite checks for the block-height criterion.

Usage:
    python block_height_check.py [OUTPUT_JSON]

This checks the general variable-block telescoping identity modulo powers
of two and finite prefixes of the two displayed geometric rays.  It is not
used as proof of an infinite limit.
"""

from __future__ import annotations

import json
import random
import sys
from fractions import Fraction
from pathlib import Path


def word_from_blocks(ds: list[int], gs: list[int], length: int) -> list[int]:
    out: list[int] = []
    for d, g in zip(ds, gs):
        out.extend([1] * d)
        out.extend([0] * g)
        if len(out) >= length:
            break
    if len(out) < length:
        raise ValueError("not enough blocks")
    return out[:length]


def direct_seed_mod(word: list[int], bits: int) -> int:
    modulus = 1 << bits
    ans = 0
    odd_count = 0
    for k, bit in enumerate(word[:bits]):
        if bit:
            odd_count += 1
            ans -= (1 << k) * pow(pow(3, odd_count), -1, modulus)
    return ans % modulus


def block_seed_mod(ds: list[int], gs: list[int], bits: int) -> int:
    """Equation (4), stopping once all later terms vanish mod 2^bits."""
    modulus = 1 << bits
    ans = -1
    a = 0
    r = 0
    for j in range(1, len(ds)):
        # Move from block j-1 to block j.
        e_prev = r + ds[j - 1]
        a += ds[j - 1]
        r = e_prev + gs[j - 1]
        if e_prev >= bits:
            break
        ans -= (
            ((1 << gs[j - 1]) - 1)
            * (1 << e_prev)
            * pow(pow(3, a), -1, modulus)
        )
    return ans % modulus


def make_random_blocks(rng: random.Random, bits: int) -> tuple[list[int], list[int]]:
    ds: list[int] = []
    gs: list[int] = []
    length = 0
    while length < bits + 20:
        d = rng.randint(1, 17)
        g = rng.randint(1, 7)
        ds.append(d)
        gs.append(g)
        length += d + g
    return ds, gs


def ceil_ratio_ray(d0: int, num: int, den: int, count: int) -> list[int]:
    ds = [d0]
    while len(ds) < count:
        ds.append((num * ds[-1] + den - 1) // den)
    return ds


def ray_data(ds: list[int]) -> dict[str, object]:
    a = gsum = r = 0
    score_decrements: list[int] = []
    height_signs: list[bool] = []
    margins: list[int] = []
    for j, d in enumerate(ds):
        e = r + d
        if j:
            # Exact sign of 2^e / 3^A - 1; integers remain modest here.
            height_signs.append((1 << e) > pow(3, a))
            margins.append(e * 5 - a * 8)
        if j + 1 < len(ds):
            score_decrements.append(3 * ds[j + 1] - 5 * d - 2)
        a += d
        gsum += 1
        r = a + gsum
    return {
        "depths": ds,
        "score_decrements": score_decrements,
        "all_scores_decrease": all(x < 0 for x in score_decrements),
        "height_ratio_above_one_at_last": height_signs[-1],
        "last_five_e_minus_eight_A": margins[-1],
    }


def strata_blocks(max_level: int) -> tuple[list[int], list[int], list[int]]:
    """Exact block form of the source STRATA-2 greedy word."""
    ds = [1]
    gs: list[int] = []
    levels = [0]
    odd_count = step_count = 1
    for level in range(4, max_level + 1):
        for _ in range(level):
            gs.append(level)
            step_count += level
            d = 0
            while pow(3, odd_count + d) < pow(2, step_count + d):
                d += 1
            ds.append(d)
            levels.append(level)
            step_count += d
            odd_count += d
    return ds, gs, levels


def strata_direct_word(max_level: int) -> list[int]:
    """Bit-level construction, kept separate from the block extractor."""
    out = [1]
    odd_count = step_count = 1
    for level in range(4, max_level + 1):
        for _ in range(level):
            out.extend([0] * level)
            step_count += level
            d = 0
            while pow(3, odd_count + d) < pow(2, step_count + d):
                d += 1
            out.extend([1] * d)
            step_count += d
            odd_count += d
    return out


def strata_data(max_level: int = 18) -> dict[str, object]:
    ds, gs, levels = strata_blocks(max_level)
    reconstructed: list[int] = []
    for i, d in enumerate(ds):
        reconstructed.extend([1] * d)
        if i < len(gs):
            reconstructed.extend([0] * gs[i])
    direct_word = strata_direct_word(max_level)
    a = r = 0
    endpoint_band = []
    depth_above_level = []
    e_bounds = []
    h = Fraction(1)
    last_ratio = Fraction(0)
    for i, d in enumerate(ds):
        e = r + d
        endpoint_num = pow(3, a + d)
        endpoint_den = 1 << e
        endpoint_band.append(
            endpoint_num >= endpoint_den and 2 * endpoint_num <= 3 * endpoint_den
        )
        if i:
            level = levels[i]
            depth_above_level.append(d >= level + 1)
            e_i = Fraction(1 << r, pow(3, a))
            h += e_i
            e_bounds.append(e_i <= (1 << level))
            last_ratio = Fraction(1 << e, pow(3, a)) / h
        if i < len(gs):
            a += d
            r = e + gs[i]
    return {
        "max_level": max_level,
        "run_count": len(ds),
        "last_depth": ds[-1],
        "block_and_bit_constructions_agree": reconstructed == direct_word,
        "all_endpoint_multipliers_in_unit_band": all(endpoint_band),
        "all_noninitial_depths_exceed_levels": all(depth_above_level),
        "all_E_terms_bounded_by_2_pow_level": all(e_bounds),
        "last_height_criterion_ratio_gt_one": last_ratio > 1,
        "last_height_ratio_numerator_bits": last_ratio.numerator.bit_length(),
        "last_height_ratio_denominator_bits": last_ratio.denominator.bit_length(),
    }


def run() -> dict[str, object]:
    rng = random.Random(0xB10C_8E17)
    mismatches: list[dict[str, int]] = []
    cases = 0
    for bits in (8, 17, 33, 64, 129, 257, 513):
        for trial in range(80):
            ds, gs = make_random_blocks(rng, bits)
            word = word_from_blocks(ds, gs, bits)
            direct = direct_seed_mod(word, bits)
            block = block_seed_mod(ds, gs, bits)
            cases += 1
            if direct != block:
                mismatches.append(
                    {
                        "bits": bits,
                        "trial": trial,
                        "direct": direct,
                        "block": block,
                    }
                )

    # A wrong sign on every telescoped summand must disagree in a fixed case.
    ds, gs = make_random_blocks(random.Random(7), 257)
    modulus = 1 << 257
    correct = block_seed_mod(ds, gs, 257)
    wrong = -1
    a = r = 0
    for j in range(1, len(ds)):
        e_prev = r + ds[j - 1]
        a += ds[j - 1]
        r = e_prev + gs[j - 1]
        if e_prev >= 257:
            break
        wrong += (
            ((1 << gs[j - 1]) - 1)
            * (1 << e_prev)
            * pow(pow(3, a), -1, modulus)
        )
    wrong_sign_fires = wrong % modulus != correct

    ray_8_5 = ray_data(ceil_ratio_ray(3, 8, 5, 18))
    ray_3_2 = ray_data(ceil_ratio_ray(18, 3, 2, 18))
    strata = strata_data()
    checks = {
        "all_variable_block_congruences": not mismatches,
        "wrong_telescoping_sign_fires": wrong_sign_fires,
        "eight_fifths_scores_decrease": ray_8_5["all_scores_decrease"],
        "eight_fifths_height_ratio_eventually_above_one_in_sample": (
            ray_8_5["height_ratio_above_one_at_last"]
        ),
        "three_halves_height_ratio_below_one_at_last_sample": not (
            ray_3_2["height_ratio_above_one_at_last"]
        ),
        "strata_endpoint_band": strata[
            "all_endpoint_multipliers_in_unit_band"
        ],
        "strata_independent_constructions_agree": strata[
            "block_and_bit_constructions_agree"
        ],
        "strata_depths_exceed_gap_levels": strata[
            "all_noninitial_depths_exceed_levels"
        ],
        "strata_E_height_bounds": strata[
            "all_E_terms_bounded_by_2_pow_level"
        ],
        "strata_height_criterion_ratio_above_one_at_last_sample": strata[
            "last_height_criterion_ratio_gt_one"
        ],
        "exact_threshold_certificate_2_pow_8_gt_3_pow_5": 2**8 > 3**5,
    }
    return {
        "description": (
            "Finite exact audit of the variable-block seed telescoping and "
            "boundary rays; infinite irrationality is proved in the markdown."
        ),
        "random_seed": "0xB10C8E17",
        "congruence_cases": cases,
        "mismatches": mismatches,
        "eight_fifths_ray": ray_8_5,
        "three_halves_ray": ray_3_2,
        "strata_greedy_word": strata,
        "checks": checks,
        "failures": sum(not value for value in checks.values()),
    }


def main() -> int:
    output = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("block_height_results.json")
    )
    if len(sys.argv) > 2:
        raise SystemExit("usage: block_height_check.py [OUTPUT_JSON]")
    result = run()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if result["failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
