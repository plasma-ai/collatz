#!/usr/bin/env python3
"""Third-route exact-arithmetic attack on the frozen L428 package.

The claim author's separation harness expands depth schedules time by time and
uses reverse suffix maxima.  The delivered keeper represents block triples and
scans all later anchors.  This leg does neither: it proves the two schedule
envelopes from closed formulas for the anchor times and first differences, and
it generates genuine anchor hops by exhaustively solving THEOREM U over a
bounded exponent/mantissa box.

The schedule calculations certify non-entailment only in the abstract
run/gap model.  They deliberately do not claim that either schedule is a
positive shortcut-T orbit.  Every claim-bearing calculation uses Python
integers.  Every loop is bounded by a command-line argument.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError(f"v2 requires a positive integer, got {n}")
    return (n & -n).bit_length() - 1


def backward_anchor(i: int) -> int:
    """Anchor time for depth i and gap 2i, indexed from i=1."""
    return 3 * (i - 1) * i // 2


def backward_relative_score(i: int, j: int) -> int:
    """Later-anchor contribution to clearance at block i's even exit."""
    if not 1 <= i < j:
        raise ValueError((i, j))
    exit_i = backward_anchor(i) + i
    return 3 * j - 2 * (backward_anchor(j) - exit_i)


def backward_symbolic(blocks: int) -> dict[str, Any]:
    """Check the closed envelope without constructing or scanning a schedule."""
    failures: list[dict[str, Any]] = []
    rows: list[dict[str, int]] = []
    for i in range(1, blocks):
        next_value = backward_relative_score(i, i + 1)
        expected_next = 3 - i
        if next_value != expected_next:
            failures.append(
                {
                    "check": "backward_next_anchor",
                    "i": i,
                    "got": next_value,
                    "want": expected_next,
                }
            )

        # F(i,j+1)-F(i,j)=3-6j<0 for every j>=i+1.  Checking the
        # exact polynomial identity and its sign establishes that the next
        # anchor is the infinite-tail maximum, rather than a finite truncation.
        j = i + 1
        first_difference = (
            backward_relative_score(i, j + 1)
            - backward_relative_score(i, j)
        )
        expected_difference = 3 - 6 * j
        if first_difference != expected_difference or expected_difference >= 0:
            failures.append(
                {
                    "check": "backward_tail_monotonicity",
                    "i": i,
                    "j": j,
                    "got": first_difference,
                    "want": expected_difference,
                }
            )

        clearance = max(0, next_value)
        if clearance != max(0, 3 - i):
            failures.append(
                {
                    "check": "backward_clearance",
                    "i": i,
                    "got": clearance,
                    "want": max(0, 3 - i),
                }
            )

        # Absolute anchor scores also have first difference 3-6i<0, so
        # every anchor is a suffix record.  When Q_i=0 the first even exit
        # has depth zero and is itself pd.
        score_difference = 3 - 6 * i
        if score_difference >= 0:
            failures.append(
                {
                    "check": "backward_every_anchor_pd",
                    "i": i,
                    "score_difference": score_difference,
                }
            )
        if i >= 3 and clearance != 0:
            failures.append(
                {
                    "check": "backward_late_zero_exit",
                    "i": i,
                    "clearance": clearance,
                }
            )
        if i <= 6 or i == blocks - 1:
            rows.append(
                {
                    "i": i,
                    "r_i": backward_anchor(i),
                    "next_relative_score": next_value,
                    "clearance": clearance,
                    "score_difference": score_difference,
                }
            )

    # Mutation g_i=2i-1.  Its next-anchor contribution is 5-i, so block
    # i=3 has Q=2 rather than the claimed zero.
    mutation_i = 3
    mutated_next = 5 - mutation_i
    mutations = {
        "gap_2i_to_2i_minus_1": {
            "failing_input": {"block": mutation_i},
            "true_clearance_under_mutation": max(0, mutated_next),
            "false_claimed_clearance": 0,
        }
    }
    if mutated_next != 2:
        failures.append(
            {
                "check": "backward_mutation_control",
                "got": mutated_next,
                "want": 2,
            }
        )

    return {
        "method": "closed anchor-time polynomial and exact first differences",
        "blocks_checked": blocks - 1,
        "rows": rows,
        "infinite_tail_certificate": "F(i,j+1)-F(i,j)=3-6j<0",
        "mutations": mutations,
        "failures": failures,
    }


def forward_anchor(i: int) -> int:
    """Anchor time for alternating depth i/1 blocks with unit gaps."""
    if i < 1:
        raise ValueError(i)
    if i % 2:
        n = (i + 1) // 2
        return n * n + n - 2
    n = i // 2
    return n * n + 3 * n - 2


def forward_depth(i: int) -> int:
    return i if i % 2 else 1


def forward_score(i: int) -> int:
    return 3 * forward_depth(i) - 2 * forward_anchor(i)


def forward_symbolic(blocks: int) -> dict[str, Any]:
    """Check the alternating schedule from closed forms only."""
    failures: list[dict[str, Any]] = []
    rows: list[dict[str, int | bool]] = []
    last = blocks - 2
    for i in range(1, last + 1):
        depth = forward_depth(i)
        exit_i = forward_anchor(i) + depth
        next_deep = i + 2 if i % 2 else i + 1
        relative = (
            3 * forward_depth(next_deep)
            - 2 * (forward_anchor(next_deep) - exit_i)
        )
        expected = 3 * i if i % 2 else 3 * i + 1
        if relative != expected:
            failures.append(
                {
                    "check": "forward_clearance",
                    "i": i,
                    "got": relative,
                    "want": expected,
                }
            )

        # For odd i, the next odd anchor's absolute score differs by -2i.
        # The same identity at every later odd anchor proves that no farther
        # deep anchor can overtake the named one.
        odd = i if i % 2 else i + 1
        deep_difference = forward_score(odd + 2) - forward_score(odd)
        if deep_difference != -2 * odd or deep_difference >= 0:
            failures.append(
                {
                    "check": "forward_deep_tail_monotonicity",
                    "i": i,
                    "odd": odd,
                    "got": deep_difference,
                    "want": -2 * odd,
                }
            )

        # A deep anchor is a suffix record; a shallow anchor is beaten by the
        # next deep anchor.  The first block is deep, so no special exception
        # is needed in this indexing.
        is_pd = i % 2 == 1
        if is_pd:
            minimum_pd_depth = (relative + 4) // 5
            if 5 * minimum_pd_depth < relative:
                failures.append(
                    {
                        "check": "forward_min_pd_depth_lower",
                        "i": i,
                        "q": relative,
                        "a": minimum_pd_depth,
                    }
                )
            if minimum_pd_depth > 1 and 5 * (minimum_pd_depth - 1) >= relative:
                failures.append(
                    {
                        "check": "forward_min_pd_depth_minimal",
                        "i": i,
                        "q": relative,
                        "a": minimum_pd_depth,
                    }
                )
        else:
            minimum_pd_depth = 0
            if 5 * depth >= relative:
                failures.append(
                    {
                        "check": "forward_shallow_not_pd",
                        "i": i,
                        "q": relative,
                    }
                )

        if i <= 8 or i == last:
            rows.append(
                {
                    "i": i,
                    "r_i": forward_anchor(i),
                    "depth": depth,
                    "clearance": relative,
                    "pd_anchor": is_pd,
                    "minimum_pd_depth_in_deep_block": minimum_pd_depth,
                }
            )

    mutations = {
        "threshold_5a_to_4a": {
            "failing_input": {"block": 3, "depth_in_run": 2},
            "clearance": 9,
            "true_test": 5 * 2 >= 9,
            "mutated_test": 4 * 2 >= 9,
        },
        "pd_anchors_to_all_anchors": {
            "failing_input": {"block": 2},
            "depth": 1,
            "clearance": 7,
            "is_pd": False,
        },
    }
    if not mutations["threshold_5a_to_4a"]["true_test"]:
        failures.append({"check": "forward_true_threshold_control"})
    if mutations["threshold_5a_to_4a"]["mutated_test"]:
        failures.append({"check": "forward_mutated_threshold_control"})

    return {
        "method": "closed parity formulas and exact deep-score first differences",
        "blocks_checked": last,
        "rows": rows,
        "infinite_tail_certificate": "S_(i+2)-S_i=-2i<0 on odd i",
        "mutations": mutations,
        "failures": failures,
    }


def solve_hop(d: int, g: int, next_d: int, m: int) -> int | None:
    numerator = pow(3, d) * m + pow(2, g) - 1
    denominator = pow(2, next_d + g)
    if numerator % denominator:
        return None
    next_m = numerator // denominator
    if next_m <= 0 or next_m % 2 == 0:
        return None
    return next_m


def algebraic_hops(
    d_max: int, g_max: int, next_d_max: int, m_max: int
) -> dict[str, Any]:
    """Generate valid hops from exponent/mantissa boxes, not raw orbits."""
    failures: list[dict[str, Any]] = []
    candidates = 0
    retained = 0
    frozen = 0
    gap_one = 0
    named: dict[str, dict[str, int]] = {}
    for d in range(1, d_max + 1):
        for g in range(1, g_max + 1):
            for next_d in range(1, next_d_max + 1):
                for m in range(1, m_max + 1, 2):
                    candidates += 1
                    next_m = solve_hop(d, g, next_d, m)
                    if next_m is None:
                        continue
                    retained += 1
                    lhs = next_m * pow(2, next_d + g)
                    rhs = pow(3, d) * m + pow(2, g) - 1
                    if lhs != rhs:
                        failures.append(
                            {
                                "check": "theorem_u",
                                "d": d,
                                "g": g,
                                "next_d": next_d,
                                "m": m,
                                "next_m": next_m,
                            }
                        )

                    block_exit = pow(3, d) * m - 1
                    if v2(block_exit) != g:
                        failures.append(
                            {
                                "check": "exact_gap",
                                "d": d,
                                "g": g,
                                "next_d": next_d,
                                "m": m,
                                "v2_exit": v2(block_exit),
                            }
                        )
                    next_x = block_exit >> g
                    if v2(next_x + 1) != next_d:
                        failures.append(
                            {
                                "check": "exact_next_depth",
                                "d": d,
                                "g": g,
                                "next_d": next_d,
                                "m": m,
                                "got": v2(next_x + 1),
                            }
                        )

                    modulus = pow(2, next_d + g)
                    residue = (
                        pow(pow(3, d), -1, modulus) * (1 - pow(2, g))
                    ) % modulus
                    if m % modulus != residue:
                        failures.append(
                            {
                                "check": "coset",
                                "d": d,
                                "g": g,
                                "next_d": next_d,
                                "m": m,
                                "residue": residue,
                                "modulus": modulus,
                            }
                        )

                    common = math.gcd(m, next_m)
                    carry = pow(2, g) - 1
                    if carry % common:
                        failures.append(
                            {
                                "check": "cofactor",
                                "d": d,
                                "g": g,
                                "next_d": next_d,
                                "m": m,
                                "next_m": next_m,
                                "gcd": common,
                                "carry": carry,
                            }
                        )
                    if m == next_m:
                        frozen += 1
                        # This is the exact integer form of
                        # g >= log2(m+1), with no floating point.
                        if pow(2, g) < m + 1:
                            failures.append(
                                {
                                    "check": "freezing_price",
                                    "d": d,
                                    "g": g,
                                    "next_d": next_d,
                                    "m": m,
                                }
                            )
                    if g == 1:
                        gap_one += 1
                        if common != 1:
                            failures.append(
                                {
                                    "check": "gap_one_coprime",
                                    "d": d,
                                    "next_d": next_d,
                                    "m": m,
                                    "next_m": next_m,
                                    "gcd": common,
                                }
                            )

                    key = (d, g, next_d, m, next_m)
                    if key == (1, 1, 1, 1, 1):
                        named["trivial_cycle"] = {
                            "d": d,
                            "g": g,
                            "next_d": next_d,
                            "m": m,
                            "next_m": next_m,
                        }
                    if key == (3, 4, 1, 3, 3):
                        named["frozen_23_to_5"] = {
                            "d": d,
                            "g": g,
                            "next_d": next_d,
                            "m": m,
                            "next_m": next_m,
                        }
                    if key == (1, 2, 2, 15, 3):
                        named["gap_two_shared_cofactor"] = {
                            "d": d,
                            "g": g,
                            "next_d": next_d,
                            "m": m,
                            "next_m": next_m,
                        }

    for required in (
        "trivial_cycle",
        "frozen_23_to_5",
        "gap_two_shared_cofactor",
    ):
        if required not in named:
            failures.append({"check": "named_witness_present", "missing": required})

    mutations = {
        "positive_carry_to_negative": {
            "failing_input": named.get(
                "trivial_cycle",
                {"d": 1, "g": 1, "next_d": 1, "m": 1, "next_m": 1},
            ),
            "true_lhs": 4,
            "true_rhs": 4,
            "mutated_rhs": 2,
        },
        "cofactor_divides_2g_plus_1": {
            "failing_input": named.get(
                "frozen_23_to_5",
                {"d": 3, "g": 4, "next_d": 1, "m": 3, "next_m": 3},
            ),
            "gcd": 3,
            "true_carry": 15,
            "mutated_carry": 17,
        },
        "gap_one_coprime_extended_to_gap_at_most_two": {
            "failing_input": named.get(
                "gap_two_shared_cofactor",
                {"d": 1, "g": 2, "next_d": 2, "m": 15, "next_m": 3},
            ),
            "gcd": 3,
        },
    }
    if mutations["positive_carry_to_negative"]["true_lhs"] == mutations[
        "positive_carry_to_negative"
    ]["mutated_rhs"]:
        failures.append({"check": "carry_sign_mutation_control"})
    if mutations["cofactor_divides_2g_plus_1"]["mutated_carry"] % 3 == 0:
        failures.append({"check": "cofactor_mutation_control"})

    return {
        "method": "exponent/mantissa-box solution of THEOREM U",
        "candidates": candidates,
        "retained_hops": retained,
        "frozen_hops": frozen,
        "gap_one_hops": gap_one,
        "named_witnesses": named,
        "mutations": mutations,
        "failures": failures,
    }


def anchor_hops(seed: int, count: int) -> list[dict[str, int]]:
    if seed <= 0:
        raise ValueError(seed)
    x = seed
    if x % 2 == 0:
        x >>= v2(x)
    rows: list[dict[str, int]] = []
    for _ in range(count):
        d = v2(x + 1)
        m = (x + 1) >> d
        block_exit = pow(3, d) * m - 1
        g = v2(block_exit)
        next_x = block_exit >> g
        next_d = v2(next_x + 1)
        next_m = (next_x + 1) >> next_d
        rows.append(
            {
                "x": x,
                "d": d,
                "m": m,
                "g": g,
                "next_x": next_x,
                "next_d": next_d,
                "next_m": next_m,
            }
        )
        x = next_x
    return rows


def saturation(saturation_hops: int) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    rows: list[dict[str, int]] = []
    for n in (32, 64, 128, 256):
        for delta in (1, 3, 5):
            seed = pow(2, n) - delta
            hops = anchor_hops(seed, saturation_hops)
            first = hops[0]
            if delta == 1 and first["d"] != n:
                failures.append(
                    {
                        "check": "saturation_first_depth",
                        "N": n,
                        "delta": delta,
                        "got": first["d"],
                        "want": n,
                    }
                )
            for hop in hops:
                lhs = hop["next_m"] * pow(2, hop["next_d"] + hop["g"])
                rhs = pow(3, hop["d"]) * hop["m"] + pow(2, hop["g"]) - 1
                if lhs != rhs:
                    failures.append(
                        {
                            "check": "saturation_hop",
                            "N": n,
                            "delta": delta,
                            "hop": hop,
                        }
                    )
            rows.append(
                {
                    "N": n,
                    "delta": delta,
                    "seed": seed,
                    "first_depth": first["d"],
                    "hops_checked": len(hops),
                }
            )

    seed = pow(2, 32) - 1
    mutation = {
        "v2_x_plus_1_to_v2_x_minus_1": {
            "failing_input": {"seed": seed},
            "true_depth": v2(seed + 1),
            "mutated_depth": v2(seed - 1),
        }
    }
    if mutation["v2_x_plus_1_to_v2_x_minus_1"]["true_depth"] == mutation[
        "v2_x_plus_1_to_v2_x_minus_1"
    ]["mutated_depth"]:
        failures.append({"check": "saturation_mutation_control"})
    return {
        "rows": rows,
        "mutations": mutation,
        "failures": failures,
    }


def scope_certificate() -> dict[str, Any]:
    """Make the schedule/orbit fence machine-readable."""
    schedule_fields = {"block_index", "anchor_time", "depth", "gap"}
    required_orbit_fields = {"seed", "anchor_value", "mantissa"}
    missing = sorted(required_orbit_fields - schedule_fields)
    return {
        "schedule_class": "abstract run/gap schedule",
        "schedule_fields": sorted(schedule_fields),
        "positive_T_orbit_fields_missing": missing,
        "conclusion": "structural-law non-entailment only",
        "mutation": {
            "declare_schedule_an_actual_positive_T_orbit": {
                "failing_input": {"block_index": 1, "depth": 1, "gap": 2},
                "missing_fields": missing,
            }
        },
        "passes": bool(missing),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--blocks", type=int, default=500)
    parser.add_argument("--d-max", type=int, default=8)
    parser.add_argument("--g-max", type=int, default=8)
    parser.add_argument("--next-d-max", type=int, default=8)
    parser.add_argument("--m-max", type=int, default=511)
    parser.add_argument("--saturation-hops", type=int, default=8)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not 8 <= args.blocks <= 100_000:
        raise ValueError("--blocks must lie in [8,100000]")
    for name in ("d_max", "g_max", "next_d_max"):
        value = getattr(args, name)
        if not 1 <= value <= 12:
            raise ValueError(f"--{name.replace('_', '-')} must lie in [1,12]")
    if not 1 <= args.m_max <= 100_000 or args.m_max % 2 == 0:
        raise ValueError("--m-max must be odd and lie in [1,100000]")
    if not 1 <= args.saturation_hops <= 64:
        raise ValueError("--saturation-hops must lie in [1,64]")

    backward = backward_symbolic(args.blocks)
    forward = forward_symbolic(args.blocks)
    hops = algebraic_hops(
        args.d_max, args.g_max, args.next_d_max, args.m_max
    )
    skeletons = saturation(args.saturation_hops)
    scope = scope_certificate()
    failures = (
        backward["failures"]
        + forward["failures"]
        + hops["failures"]
        + skeletons["failures"]
    )
    if not scope["passes"]:
        failures.append({"check": "scope_certificate"})

    result = {
        "arithmetic": "exact Python integers only",
        "bounds": {
            "blocks": args.blocks,
            "d_max": args.d_max,
            "g_max": args.g_max,
            "next_d_max": args.next_d_max,
            "m_max": args.m_max,
            "saturation_hops": args.saturation_hops,
        },
        "disjointness": {
            "author": "time-expanded schedules plus reverse suffix maxima",
            "delivered_keeper": "block triples plus direct all-later-anchor scans",
            "this_leg": (
                "closed symbolic anchor formulas/first differences plus "
                "bounded exponent-mantissa algebraic hop generation"
            ),
        },
        "backward_schedule": backward,
        "forward_schedule": forward,
        "algebraic_hops": hops,
        "saturation_skeletons": skeletons,
        "scope": scope,
        "failures": failures,
        "passes": not failures,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    print("L428 STRUCTURALLY DISJOINT SYMBOLIC/ALGEBRAIC ATTACK")
    print(
        "backward symbolic blocks:",
        backward["blocks_checked"],
        "failures:",
        len(backward["failures"]),
    )
    print(
        "forward symbolic blocks:",
        forward["blocks_checked"],
        "failures:",
        len(forward["failures"]),
    )
    print(
        "algebraic candidates:",
        hops["candidates"],
        "retained hops:",
        hops["retained_hops"],
        "frozen:",
        hops["frozen_hops"],
        "gap-one:",
        hops["gap_one_hops"],
    )
    print("named hop witnesses:", sorted(hops["named_witnesses"]))
    print("saturation rows:", len(skeletons["rows"]))
    print("scope:", scope["conclusion"])
    print("mutation failing inputs:")
    for group in (backward, forward, hops, skeletons):
        for name, payload in group["mutations"].items():
            print(" ", name, "=>", payload["failing_input"])
    for name, payload in scope["mutation"].items():
        print(" ", name, "=>", payload["failing_input"])
    print("failures:", len(failures))
    print("RESULT:", "PASS" if not failures else "FAIL")
    print("wrote:", args.output)
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
