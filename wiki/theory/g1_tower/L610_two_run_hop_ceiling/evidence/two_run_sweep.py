#!/usr/bin/env python3
"""Falsifier sweep and exact referee checks for the two-run hop proposal.

This is exploratory evidence for the two-run hop proposal.  It does not verify the
published theorems imported by L591.  It:

* regenerates the exact seed battery used by the rank-1 door's exit census;
* enumerates every preperiod anchor hop, retaining every hop with m' <= 31;
* checks THEOREM U, the corrected-sign archimedean display, the demanded
  2-adic valuation, the bit-exact two-run decomposition, all three named
  degenerate faces, and gcd/carry bookkeeping;
* fires independent carry-sign and planted-third-run mutations; and
* gives an exact-rational proof-chain witness showing that the scout's
  advertised direct L591(A.4) envelope does not close at
  7.5e13*log(M).

All pass/fail decisions use integers or fractions.Fraction.  Floating point
is used nowhere.  The output destination is configurable and defaults beside
this script, under output/two_run_sweep_results.json.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any


DEFAULT_STEP_CAP = 500_000
EXPECTED_SEEDS_AT_100000 = 100_554
EXPECTED_HOPS_AT_100000 = 1_888_645


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def is_power_of_three(n: int) -> tuple[bool, int]:
    if n < 1:
        return False, -1
    exponent = 0
    while n % 3 == 0:
        n //= 3
        exponent += 1
    return n == 1, exponent


def run_count(bits: str) -> int:
    if not bits:
        return 0
    return 1 + sum(a != b for a, b in zip(bits, bits[1:]))


def log_ratio_bounds(
    numerator: int, denominator: int, terms: int = 100
) -> tuple[Fraction, Fraction]:
    """Certified atanh-series bounds on log(numerator/denominator).

    Calls made here have ratio in [1,2].  The positive omitted tail is
    bounded geometrically.  Reciprocal symmetry handles ratios below one.
    """

    if numerator <= 0 or denominator <= 0:
        raise ValueError("positive rationals only")
    if numerator == denominator:
        return Fraction(0), Fraction(0)
    if numerator < denominator:
        lo, hi = log_ratio_bounds(denominator, numerator, terms)
        return -hi, -lo
    z = Fraction(numerator - denominator, numerator + denominator)
    z2 = z * z
    partial = Fraction(0)
    power = z
    for k in range(terms):
        partial += 2 * power / (2 * k + 1)
        power *= z2
    tail = 2 * power / ((2 * terms + 1) * (1 - z2))
    return partial, partial + tail


LN2_LO, LN2_HI = log_ratio_bounds(2, 1)
LN3_LO, LN3_HI = log_ratio_bounds(3, 1)


def log_integer_bounds(n: int) -> tuple[Fraction, Fraction]:
    """Certified logarithm bounds with a normalized [1,2) mantissa."""

    if n < 1:
        raise ValueError(n)
    if n == 1:
        return Fraction(0), Fraction(0)
    k = n.bit_length() - 1
    lo, hi = log_ratio_bounds(n, 1 << k)
    return k * LN2_LO + lo, k * LN2_HI + hi


def compact_integer(n: int) -> int | dict[str, Any]:
    """Keep JSON readable while retaining an exact digest for huge integers."""

    if n.bit_length() <= 512:
        return n
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return {
        "bits": n.bit_length(),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "hex_prefix": raw[:12].hex(),
        "hex_suffix": raw[-12:].hex(),
    }


def corpus_seeds(seed_max: int) -> tuple[list[int], dict[str, Any]]:
    """Literal regeneration of exit_price_probe.py's standing seed battery."""

    closure = set(range(1, seed_max))
    cofactor = set(range(1, min(seed_max, 8_000)))
    flat = set(range(1, min(seed_max, 40_000), 2))
    fixed = {
        27,
        703,
        26_623,
        908_577_341,
        670_617_279,
        2**20 - 1,
        2**20 - 3,
        2**20 - 5,
        2**24 - 3,
        2**24 - 5,
        2**31 - 1,
        2**61 - 1,
        2**89 - 1,
        2**101 - 1,
        2**127 - 1,
        46_856_990_301_342_269,
    }
    saturation = {
        2**n - offset
        for n in range(2, 201)
        for offset in (1, 3, 5)
        if 2**n - offset >= 1 and (2**n - offset) & 1
    }
    seeds = sorted(closure | cofactor | flat | fixed | saturation)
    return seeds, {
        "closure": f"all integers 1 <= seed < {seed_max}",
        "fixed": sorted(fixed),
        "saturation":
            "odd positive 2^N-1, 2^N-3, 2^N-5 for 2 <= N <= 200",
        "deduplicated_seed_count": len(seeds),
        "step_cap": DEFAULT_STEP_CAP,
    }


def first_anchor(seed: int) -> tuple[int, int]:
    """Return the first odd anchor and the number of preceding even steps."""

    x = seed
    steps = 0
    while x % 2 == 0:
        x //= 2
        steps += 1
    return x, steps


def anchor_hop(x: int) -> tuple[int, int, int, int, int, int, int]:
    """Return (x',d,m,g,d',m',shortcut_steps) from one anchor."""

    if x <= 0 or x % 2 == 0:
        raise ValueError(("not a positive odd anchor", x))
    d = v2(x + 1)
    m = (x + 1) >> d
    even_value = 3**d * m - 1
    g = v2(even_value)
    xp = even_value >> g
    dp = v2(xp + 1)
    mp = (xp + 1) >> dp
    return xp, d, m, g, dp, mp, d + g


def l328_finite_shadow(d: int, exponent_two: int) -> bool:
    """Exact-rational sufficient check of L328's lower bound at one pair.

    The imported statement gives
      |d log 3 - A log 2| > log(2)/(360*d^(133/10)).
    The elementary lower bound log(max/min) > delta/max and log(2)<7/10
    reduces this finite check to a tenth-power rational comparison.
    """

    p3 = 3**d
    p2 = 2**exponent_two
    delta = abs(p3 - p2)
    larger = max(p3, p2)
    if delta == 0:
        return False
    scaled = Fraction(delta * 3600, larger * 7)
    return scaled**10 * d**133 > 1


def planted_third_run(bits: str, prefix_length: int, dp: int, g: int) -> str | None:
    """Flip an interior bit of one displayed long run, creating two new runs."""

    chars = list(bits)
    if dp >= 3:
        index = prefix_length + dp // 2
        if not (0 < index < len(chars) - 1 and chars[index - 1:index + 2] == ["1"] * 3):
            raise AssertionError(("ones-run mutation site", prefix_length, dp, g))
        chars[index] = "0"
        return "".join(chars)
    zero_length = g - 1
    if zero_length >= 3:
        start = prefix_length + dp
        index = start + zero_length // 2
        if not (0 < index < len(chars) - 1 and chars[index - 1:index + 2] == ["0"] * 3):
            raise AssertionError(("zero-run mutation site", prefix_length, dp, g))
        chars[index] = "1"
        return "".join(chars)
    return None


def exact_linear_calibration_obstruction() -> dict[str, Any]:
    """Certify that the direct A.4 envelope does not close at 7.5e13*log(M).

    This is deliberately a proof-chain witness, not an alleged Collatz hop.
    At M=3 choose d=83e12, which lies strictly above 7.5e13*log(3).
    Even with g=1, the safe A.4 envelope still has RHS larger than d log 3.
    Therefore the cited lower bound has not contradicted this d, and cannot
    establish the advertised line without another input.
    """

    M = 3
    coefficient = 75_000_000_000_000
    d = 83_000_000_000_000
    # The coefficient parameter is B=max(d,d'+g), hence B>=d.  Use d
    # itself: if the weakened A.4 envelope already permits this d at the
    # smallest possible B, it permits it at every actual coefficient B.
    b_floor = d
    log_b_lo, _ = log_integer_bounds(b_floor)

    # K = C_A log3 log2, C_A=24*(7/5)*30^6*3^(9/2).
    # sqrt(3)>265/153 because 265^2 < 3*153^2.
    sqrt3_lo = Fraction(265, 153)
    c_a_lo = 24 * Fraction(7, 5) * 30**6 * 3**4 * sqrt3_lo
    k_lo = c_a_lo * LN3_LO * LN2_LO
    height_lo = LN3_LO

    above_claimed_line = d > coefficient * LN3_HI
    lhs_hi = d * LN3_HI
    # log(e B)=1+log B.  Drop the positive g*log2 term: this makes the
    # lower estimate harder to exceed and hence the certificate stronger.
    imported_envelope_rhs_lo = k_lo * height_lo * (1 + log_b_lo)
    envelope_still_allows_d = lhs_hi < imported_envelope_rhs_lo
    general_regime_required = d > 21_300 * LN3_HI
    return {
        "M": M,
        "d": d,
        "advertised_coefficient": coefficient,
        "B_floor": b_floor,
        "checks": {
            "sqrt3_lower_bound": 265**2 < 3 * 153**2,
            "d_above_7_5e13_log_M": above_claimed_line,
            "A4_envelope_still_allows_d": envelope_still_allows_d,
            "outside_log_d_free_BL_regime": general_regime_required,
        },
        "standing": (
            "proof-chain obstruction only: the specified direct A.4 "
            "envelope does not close; this is not an actual hop and does "
            "not exclude a stronger derivation"
        ),
    }


def sweep(seed_max: int, step_cap: int) -> dict[str, Any]:
    seeds, seed_meta = corpus_seeds(seed_max)
    hop_cache: dict[int, tuple[int, int, int, int, int, int, int]] = {}
    counts: Counter[str] = Counter()
    failures: list[dict[str, Any]] = []
    examples: dict[str, Any] = {}
    max_gap = (0, None)

    def fail(kind: str, seed: int, hop_index: int, row: tuple[int, ...]) -> None:
        counts[f"failure:{kind}"] += 1
        if len(failures) < 20:
            xp, d, m, g, dp, mp, _ = row
            failures.append({
                "kind": kind,
                "seed": compact_integer(seed),
                "hop": hop_index,
                "d": d,
                "m": compact_integer(m),
                "g": g,
                "dp": dp,
                "mp": mp,
                "xp": compact_integer(xp),
            })

    for seed_number, seed in enumerate(seeds, 1):
        x, used_steps = first_anchor(seed)
        hop_index = 0
        while x != 1:
            row = hop_cache.get(x)
            if row is None:
                row = anchor_hop(x)
                hop_cache[x] = row
            xp, d, m, g, dp, mp, hop_steps = row
            used_steps += hop_steps
            if used_steps > step_cap:
                raise RuntimeError(("step cap", seed, used_steps))
            counts["all_anchor_hops"] += 1
            if mp <= 31:
                counts["eligible_mp_le_31"] += 1
                carry = 2**g - 1
                source = 3**d * m
                target_scaled = mp * 2 ** (dp + g)

                # THEOREM U and both display cores.
                if target_scaled != source + carry:
                    fail("theorem_u", seed, hop_index, row)
                if v2(source - 1) != g:
                    fail("two_adic_display", seed, hop_index, row)
                if not (target_scaled > source and target_scaled - source == carry):
                    fail("corrected_archimedean_sign", seed, hop_index, row)
                # The scout's sign is the reciprocal and must be <1.
                if not (source < target_scaled):
                    fail("scout_sign_negative_witness", seed, hop_index, row)

                # The imported C.2 lower floor is > 13,000 already from
                # log3>1, log H_m>2/3, log2<7/10, and max{...}>=10.
                is_three_power, r = is_power_of_three(m)
                if is_three_power:
                    n = d + r
                    expected = 1 if n % 2 else 2 + v2(n)
                    if g != expected:
                        fail("dependent_LTE_face", seed, hop_index, row)
                    counts["face_m_power_3"] += 1
                else:
                    crude_c2_lower = (
                        Fraction(48 * 100, 1)
                        * 1
                        * Fraction(2, 3)
                        / Fraction(7, 10) ** 4
                    )
                    if not Fraction(g, 1) < crude_c2_lower:
                        fail("BL_C2_finite_shadow", seed, hop_index, row)
                    counts["face_m_independent_of_3"] += 1

                # Exact two-run bit decomposition and run-count claim.
                bits = bin(source)[2:]
                prefix = "" if mp == 1 else bin(mp - 1)[2:]
                expected_bits = prefix + "1" * dp + "0" * (g - 1) + "1"
                if bits != expected_bits:
                    fail("binary_decomposition", seed, hop_index, row)
                bound = (mp.bit_length() - 1) + 4
                if run_count(bits) > bound:
                    fail("run_count_bound", seed, hop_index, row)

                h = gcd(m, mp)
                reduced_m, reduced_mp = m // h, mp // h
                if gcd(reduced_m, reduced_mp) != 1 or carry % h:
                    fail("gcd_carry_reduction", seed, hop_index, row)

                if reduced_m == reduced_mp:
                    counts["face_reduced_equal"] += 1
                    if not l328_finite_shadow(d, dp + g):
                        fail("L328_equal_ratio_finite_shadow", seed, hop_index, row)
                if mp == 1:
                    counts["face_mp_1"] += 1
                    if run_count(bits) > 3:
                        fail("mp_1_run_count", seed, hop_index, row)

                # Mutation 1: negate the +1 sign-site.  Every genuine hop
                # must reject the altered identity.
                mutated_source = 2**g * (mp * 2**dp - 1) - 1
                if mutated_source != source:
                    counts["mutation_carry_sign_fired"] += 1
                else:
                    fail("mutation_carry_sign_did_not_fire", seed, hop_index, row)

                # Mutation 2: insert a third bounded-run separator inside a
                # displayed long run.  The bit identity must reject it and
                # the run count must increase by exactly two.
                mutated_bits = planted_third_run(bits, len(prefix), dp, g)
                if mutated_bits is not None:
                    counts["mutation_third_run_trials"] += 1
                    if (
                        mutated_bits != bits
                        and run_count(mutated_bits) == run_count(bits) + 2
                    ):
                        counts["mutation_third_run_fired"] += 1
                    else:
                        fail("mutation_third_run_did_not_fire", seed, hop_index, row)

                if g > max_gap[0]:
                    max_gap = (g, {
                        "seed": compact_integer(seed),
                        "hop": hop_index,
                        "d": d,
                        "m": compact_integer(m),
                        "g": g,
                        "dp": dp,
                        "mp": mp,
                    })
                examples.setdefault("first_eligible", {
                    "seed": seed,
                    "hop": hop_index,
                    "d": d,
                    "m": m,
                    "g": g,
                    "dp": dp,
                    "mp": mp,
                    "bits": bits,
                })
            x = xp
            hop_index += 1
        counts["completed_seeds"] += 1
        if seed_number % 10_000 == 0:
            print(
                f"progress seeds={seed_number}/{len(seeds)} "
                f"hops={counts['all_anchor_hops']} "
                f"eligible={counts['eligible_mp_le_31']}",
                flush=True,
            )

    obstruction = exact_linear_calibration_obstruction()
    checks = {
        "seed_count_matches_standing_corpus": (
            seed_max != 100_000 or len(seeds) == EXPECTED_SEEDS_AT_100000
        ),
        "hop_count_matches_standing_corpus": (
            seed_max != 100_000
            or counts["all_anchor_hops"] == EXPECTED_HOPS_AT_100000
        ),
        "nonempty_eligible_sweep": counts["eligible_mp_le_31"] > 0,
        "all_display_and_face_checks": not failures,
        "carry_sign_mutation_fired": (
            counts["mutation_carry_sign_fired"] == counts["eligible_mp_le_31"]
        ),
        "third_run_mutation_fired": (
            counts["mutation_third_run_trials"] > 0
            and counts["mutation_third_run_fired"]
            == counts["mutation_third_run_trials"]
        ),
        "all_three_degenerate_faces_hit": (
            counts["face_reduced_equal"] > 0
            and counts["face_m_power_3"] > 0
            and counts["face_mp_1"] > 0
        ),
        "linear_calibration_direct_envelope_not_closed": all(
            obstruction["checks"].values()
        ),
    }
    return {
        "all_pass": all(checks.values()),
        "arithmetic": "exact integers and fractions.Fraction; no floats",
        "scope": (
            "finite falsifier sweep plus a proof-chain obstruction; "
            "not verification of imported linear-forms theorems and not "
            "a counterexample to the possible existence of a stronger ceiling"
        ),
        "seed_domain": seed_meta,
        "checks": checks,
        "counts": dict(sorted(counts.items())),
        "max_gap_on_eligible_sweep": max_gap[1],
        "examples": examples,
        "failures": failures,
        "linear_calibration_obstruction": obstruction,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-max", type=int, default=100_000)
    parser.add_argument("--step-cap", type=int, default=DEFAULT_STEP_CAP)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "two_run_sweep_results.json",
    )
    args = parser.parse_args()
    if args.seed_max < 2 or args.step_cap < 1:
        parser.error("seed-max >= 2 and step-cap >= 1 required")
    result = sweep(args.seed_max, args.step_cap)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    for name, good in sorted(result["checks"].items()):
        print(f"{'PASS' if good else 'FAIL'}  {name}")
    print(
        "counts:",
        f"seeds={result['counts']['completed_seeds']}",
        f"hops={result['counts']['all_anchor_hops']}",
        f"mprime<=31={result['counts']['eligible_mp_le_31']}",
        f"carry_mutations={result['counts']['mutation_carry_sign_fired']}",
        f"third_run_mutations={result['counts']['mutation_third_run_fired']}",
    )
    print(f"wrote {args.output}")
    print("RESULT", "PASS" if result["all_pass"] else "FAIL")
    return 0 if result["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
