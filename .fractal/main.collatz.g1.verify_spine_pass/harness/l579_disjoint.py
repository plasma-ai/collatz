#!/usr/bin/env python3
"""Structurally disjoint exact-arithmetic attack leg for pinned L579.

The frozen author program advances the shortcut map one time at a time,
enumerates Pillai-type solutions by fixing the power of three, and checks the
bank telescope with a cross-multiplied integer accumulator.  This leg instead:

* jumps a complete odd run and following even gap in one algebraic operation;
* enumerates the recurrence grid in the opposite direction, fixing the power
  of two and recognizing a power of three; and
* checks the telescope as a direct product of ``Fraction`` objects.

Thus the transition, recurrence-generation, and telescope primitives share no
relevant bug class with the author's route.  Every decision uses Python
integers or ``Fraction``.  Every loop is bounded by command-line arguments.
The terminating-orbit census is evidence only; L579's divergent-tail
quantifiers remain proof-borne.
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Anchor:
    r: int
    x: int
    d: int
    m: int
    e: int
    x_exit: int
    g: int
    next_x: int


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 requires a positive integer")
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    if n == 0:
        raise ValueError("v3(0) is not used")
    n = abs(n)
    out = 0
    while n % 3 == 0:
        n //= 3
        out += 1
    return out


def power_of_three_exponent(n: int) -> int | None:
    """Return b for n=3^b, or None; repeated division, not logarithms."""
    if n < 1:
        return None
    b = 0
    while n % 3 == 0:
        n //= 3
        b += 1
    return b if n == 1 else None


def anchor_chain(
    seed: int, hop_cap: int, terminal_one_anchors: int = 4
) -> list[Anchor]:
    """Generate anchors with whole-block algebra, never individual T steps."""
    if seed <= 0:
        raise ValueError("seed must be positive")
    if seed & 1:
        r, x = 0, seed
    else:
        opening = v2(seed)
        r, x = opening, seed >> opening
    out: list[Anchor] = []
    terminal = 0
    for _ in range(hop_cap):
        if not x & 1:
            raise AssertionError(("anchor is even", seed, r, x))
        d = v2(x + 1)
        m = (x + 1) >> d
        e = r + d
        x_exit = pow(3, d) * m - 1
        g = v2(x_exit)
        next_x = x_exit >> g
        out.append(Anchor(r, x, d, m, e, x_exit, g, next_x))
        if x == 1:
            terminal += 1
            if terminal >= terminal_one_anchors:
                return out
        r, x = e + g, next_x
    raise RuntimeError(
        f"seed {seed} did not reach {terminal_one_anchors} terminal "
        f"1-anchors within hop_cap={hop_cap}"
    )


def first(store: dict[str, Any], key: str, value: Any) -> None:
    if key not in store:
        store[key] = value


def reverse_pillai_grid(
    a_max: int, b_max: int, odd_max: int, gap_max: int
) -> dict[str, Any]:
    """Fix a and recognize 3^b, opposite the author's fixed-b enumeration."""
    odds = list(range(1, odd_max + 1, 2))
    solutions: dict[tuple[int, int, int], list[tuple[int, int]]] = {}
    for mu in odds:
        for mup in odds:
            for sign in (1, -1):
                for g in range(1, gap_max + 1):
                    c = sign * (pow(2, g) - 1)
                    for a in range(1, a_max + 1):
                        numerator = pow(2, a) * mu - c
                        if numerator <= 0 or numerator % mup:
                            continue
                        b = power_of_three_exponent(numerator // mup)
                        if b is not None and 1 <= b <= b_max:
                            solutions.setdefault((mu, mup,c), []).append((a, b))

    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    pairs = 0
    positive_pairs = 0
    negative_pairs = 0
    for (mu, mup, c), raw in solutions.items():
        found = sorted(set(raw))
        for i in range(len(found)):
            for j in range(i + 1, len(found)):
                a1, b1 = found[i]
                a2, b2 = found[j]
                pairs += 1
                positive_pairs += c > 0
                negative_pairs += c < 0
                da = abs(a2 - a1)
                if a1 == a2 or b1 == b2 or (a2 - a1) * (b2 - b1) <= 0:
                    failures.append(
                        {
                            "check": "i_coordinate_order",
                            "type": [mu, mup, c],
                            "one": found[i],
                            "two": found[j],
                        }
                    )
                right = 2 * pow(3, min(b1, b2))
                claimed = da * pow(3, v3(mu) + 1)
                if claimed < right:
                    failures.append(
                        {
                            "check": "i_separation",
                            "type": [mu, mup, c],
                            "one": found[i],
                            "two": found[j],
                            "left": claimed,
                            "right": right,
                        }
                    )
                stronger = da * pow(3, v3(mu))
                if stronger < right:
                    first(
                        mutations,
                        "separation_delete_factor_3",
                        {
                            "type": [mu, mup, c],
                            "one": found[i],
                            "two": found[j],
                            "mutated_left": stronger,
                            "right": right,
                        },
                    )
    return {
        "inhabited_signed_types": len(solutions),
        "pairs": pairs,
        "positive_pairs": positive_pairs,
        "negative_pairs": negative_pairs,
        "mutation_failing_inputs": mutations,
        "failures": failures,
    }


def lte_check(t_max: int) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    for t in range(1, t_max + 1):
        actual = v3(pow(2, t) - 1)
        expected = 0 if t & 1 else 1 + v3(t // 2)
        if actual != expected:
            failures.append(
                {"check": "i_LTE", "t": t, "actual": actual, "expected": expected}
            )
        if not t & 1 and actual != v3(t // 2):
            first(
                mutations,
                "LTE_delete_plus_one",
                {"t": t, "actual": actual, "mutated": v3(t // 2)},
            )
    return {
        "bound": t_max,
        "mutation_failing_inputs": mutations,
        "failures": failures,
    }


def certified_threshold(G: int, M: int, search_cap: int) -> dict[str, int]:
    """A sufficient d* upper bound using L3<8/5, with exact Fractions."""
    P = ((M + 1) // 2) ** 2 * G
    log_term_upper = 2 * (M + 1).bit_length()
    growth = Fraction(pow(8, P + 1), pow(5, P + 1))

    def violated(D: int) -> bool:
        left = 2 * pow(3, D - 1)
        right = M * (growth * (D + log_term_upper) + G)
        return left > right

    for D in range(1, search_cap + 1):
        if violated(D):
            if D > 1 and violated(D - 1):
                raise AssertionError(("threshold was not least", G, M, D))
            # Once crossed, the exponential stays across the linear side.
            if D < search_cap and not violated(D + 1):
                raise AssertionError(("threshold crossing reversed", G, M, D))
            return {
                "G": G,
                "M": M,
                "P": P,
                "upper": D,
                "lowered_mutation": D - 1,
                "twice_log_upper": log_term_upper,
            }
    raise RuntimeError(
        f"no threshold for G={G}, M={M} within search_cap={search_cap}"
    )


def analyze_orbits(
    seeds: list[int], hop_cap: int, threshold_rows: list[dict[str, int]]
) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    counts = {"seeds": 0, "hops": 0}
    skeleton_rows: list[dict[str, Any]] = []
    skeleton_set = {
        pow(2, N) - c for N in (32, 64, 128, 256) for c in (1, 3, 5)
    }
    threshold_map = {(r["G"], r["M"]): r for r in threshold_rows}
    stretch_best = {
        key: {"length": 0, "first_depth": 0, "seed": None}
        for key in threshold_map
    }
    stretch_violations = {key: 0 for key in threshold_map}

    for seed in seeds:
        chain = anchor_chain(seed, hop_cap)
        counts["seeds"] += 1
        counts["hops"] += len(chain) - 1
        skeleton_reverse_fails = False

        # Exact per-hop identities and the cofactor mutation audit.
        for i, (a, b) in enumerate(zip(chain, chain[1:])):
            left = b.m * pow(2, b.d + a.g)
            plus = pow(3, a.d) * a.m + (pow(2, a.g) - 1)
            minus = pow(3, a.d) * a.m - (pow(2, a.g) - 1)
            if left != plus or b.x != a.next_x or b.r != a.e + a.g:
                failures.append(
                    {
                        "check": "hop_identity",
                        "seed": seed,
                        "i": i,
                        "left": left,
                        "right": plus,
                        "a": asdict(a),
                        "b": asdict(b),
                    }
                )
            if left != minus:
                skeleton_reverse_fails = skeleton_reverse_fails or seed in skeleton_set
                first(
                    mutations,
                    "hop_reverse_carry",
                    {"seed": seed, "i": i, "left": left, "mutated_right": minus},
                )

            if left < pow(3, a.d) + 1:
                failures.append(
                    {"check": "ii_lower", "seed": seed, "i": i}
                )
            if pow(2, a.g) <= pow(3, a.d):
                upper = pow(3, a.d) * (a.m + 1)
                if left >= upper:
                    failures.append(
                        {"check": "ii_upper", "seed": seed, "i": i}
                    )
            if left < pow(3, a.d) + 2:
                first(
                    mutations,
                    "ii_lower_plus_1_to_plus_2",
                    {
                        "seed": seed,
                        "i": i,
                        "left": left,
                        "mutated_right": pow(3, a.d) + 2,
                    },
                )

            gcd_bank = math.gcd(a.m, b.m)
            carry = pow(2, a.g) - 1
            if carry % gcd_bank:
                failures.append(
                    {
                        "check": "cofactor_divides_carry",
                        "seed": seed,
                        "i": i,
                        "gcd": gcd_bank,
                        "carry": carry,
                    }
                )
            # This is the actual falsifier for the author's attempted
            # 2^g+1 mutation.  Its code tests equality instead.
            plus_carry = pow(2, a.g) + 1
            if gcd_bank > 1 and plus_carry % gcd_bank:
                first(
                    mutations,
                    "cofactor_carry_minus_to_plus",
                    {
                        "seed": seed,
                        "i": i,
                        "m": a.m,
                        "m_next": b.m,
                        "g": a.g,
                        "gcd": gcd_bank,
                        "mutated_carry": plus_carry,
                        "remainder": plus_carry % gcd_bank,
                    },
                )

        if seed in skeleton_set:
            skeleton_rows.append(
                {
                    "seed": seed,
                    "anchors": len(chain),
                    "hops": len(chain) - 1,
                    "reverse_carry_mutation_fails": skeleton_reverse_fails,
                }
            )
            if not skeleton_reverse_fails:
                failures.append(
                    {
                        "check": "decorative_skeleton_leg",
                        "seed": seed,
                        "reason": "reverse-carry mutation did not fail",
                    }
                )

        # Fraction-product telescope, independent of cross multiplication.
        product = Fraction(1, 1)
        error_product = Fraction(1, 1)
        seen: set[int] = set()
        m0 = chain[0].m
        for N, (a, b) in enumerate(zip(chain, chain[1:]), start=1):
            y = pow(3, a.d) * a.m
            carry = pow(2, a.g) - 1
            f = Fraction(y + carry, y)
            product *= Fraction(pow(3, a.d), pow(2, b.d + a.g)) * f
            if product != Fraction(b.m, m0):
                failures.append(
                    {
                        "check": "vi_fraction_telescope",
                        "seed": seed,
                        "N": N,
                        "actual": str(product),
                        "expected": str(Fraction(b.m, m0)),
                    }
                )
            if not (Fraction(1, 1) < f < Fraction(b.x + 1, b.x)):
                failures.append(
                    {
                        "check": "vi_f_bracket",
                        "seed": seed,
                        "N": N,
                        "f": str(f),
                        "next_x": b.x,
                    }
                )
            lower = Fraction(2 * b.x + 2, 2 * b.x + 1)
            if not f < lower:
                first(
                    mutations,
                    "vi_upper_bracket_replaced_by_lower_endpoint",
                    {
                        "seed": seed,
                        "N": N,
                        "f": str(f),
                        "mutated_strict_upper": str(lower),
                    },
                )
            if b.x in seen:
                break
            seen.add(b.x)
            error_product *= f
            if not error_product < N + 1:
                failures.append(
                    {
                        "check": "vi_log_count_bound",
                        "seed": seed,
                        "N": N,
                        "product": str(error_product),
                    }
                )
            if not error_product < N:
                first(
                    mutations,
                    "vi_N_plus_1_to_N",
                    {
                        "seed": seed,
                        "N": N,
                        "product": str(error_product),
                        "mutated_bound": N,
                    },
                )
            if N >= 50:
                break

        # Scan bounded-bank/gap stretches without reconstructing T steps.
        for key, threshold in threshold_map.items():
            G, M = key
            P = threshold["P"]
            run = 0
            first_depth = 0
            for a, b in zip(chain, chain[1:]):
                if a.g <= G and a.m <= M and b.m <= M:
                    if run == 0:
                        first_depth = a.d
                    run += 1
                    if run > stretch_best[key]["length"]:
                        stretch_best[key] = {
                            "length": run,
                            "first_depth": first_depth,
                            "seed": seed,
                        }
                    if run > P and first_depth > threshold["upper"]:
                        stretch_violations[key] += 1
                else:
                    run = 0
                    first_depth = 0

    return {
        "counts": counts,
        "saturation_skeletons": skeleton_rows,
        "stretch_best": {
            f"G{G}_M{M}": row for (G, M), row in stretch_best.items()
        },
        "stretch_violations": {
            f"G{G}_M{M}": count
            for (G, M), count in stretch_violations.items()
        },
        "mutation_failing_inputs": mutations,
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-limit", type=int, required=True)
    parser.add_argument("--hop-cap", type=int, required=True)
    parser.add_argument("--a-max", type=int, required=True)
    parser.add_argument("--b-max", type=int, required=True)
    parser.add_argument("--odd-max", type=int, required=True)
    parser.add_argument("--gap-max", type=int, required=True)
    parser.add_argument("--threshold-search-cap", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if min(
        args.seed_limit,
        args.hop_cap,
        args.a_max,
        args.b_max,
        args.odd_max,
        args.gap_max,
        args.threshold_search_cap,
    ) < 1:
        raise SystemExit("all bounds must be positive")

    recurrence = reverse_pillai_grid(
        args.a_max, args.b_max, args.odd_max, args.gap_max
    )
    lte = lte_check(2000)
    threshold_rows = [
        certified_threshold(G, M, args.threshold_search_cap)
        for G, M in ((1, 9), (2, 9), (3, 27))
    ]
    skeletons = [
        pow(2, N) - c
        for N in (32, 64, 128, 256)
        for c in (1, 3, 5)
    ]
    seeds = list(range(1, args.seed_limit + 1))
    for seed in [27, 703, 26623] + skeletons:
        if seed not in seeds:
            seeds.append(seed)
    orbit = analyze_orbits(seeds, args.hop_cap, threshold_rows)

    failures = recurrence["failures"] + lte["failures"] + orbit["failures"]
    expected_thresholds = {(1, 9): 17, (2, 9): 28, (3, 27): 261}
    for row in threshold_rows:
        if row["upper"] > expected_thresholds[(row["G"], row["M"])]:
            failures.append(
                {
                    "check": "iii_advertised_threshold",
                    "row": row,
                    "advertised": expected_thresholds[(row["G"], row["M"])],
                }
            )
    required_mutations = {
        "separation_delete_factor_3": recurrence["mutation_failing_inputs"],
        "LTE_delete_plus_one": lte["mutation_failing_inputs"],
        "hop_reverse_carry": orbit["mutation_failing_inputs"],
        "ii_lower_plus_1_to_plus_2": orbit["mutation_failing_inputs"],
        "cofactor_carry_minus_to_plus": orbit["mutation_failing_inputs"],
        "vi_upper_bracket_replaced_by_lower_endpoint":
            orbit["mutation_failing_inputs"],
        "vi_N_plus_1_to_N": orbit["mutation_failing_inputs"],
    }
    for name, store in required_mutations.items():
        if name not in store:
            failures.append({"check": "missing_failing_input", "mutation": name})

    # Exact coefficient brackets.  15849/10000 < L3 follows from
    # 2^15849 < 3^10000; its 1000th power is above 3^419.  The upper
    # 21/50 certificate is the reverse pair used below.
    alpha_certificates = {
        "L3_gt_15849_over_10000": pow(2, 15849) < pow(3, 10000),
        "15849_over_10000_pow1000_gt_3pow419":
            pow(15849, 1000) > pow(3, 419) * pow(10000, 1000),
        "L3_lt_317_over_200": pow(3, 200) < pow(2, 317),
        "317_over_200_pow50_lt_3pow21":
            pow(317, 50) < pow(3, 21) * pow(200, 50),
    }
    if not all(alpha_certificates.values()):
        failures.append({"check": "alpha_exact_brackets"})

    # This is an inference witness, not an orbit counterexample: for odd B the
    # ceiling only yields B >= 2*ceil(B/2)-1.  At fixed B the lost 1 cannot be
    # swallowed by an o(1) in the inventory limit G->infinity.
    ceiling_inversion_gap = {
        "B": 5,
        "ceil_B_over_2": 3,
        "B_equals_2k_minus_1": 5 == 2 * 3 - 1,
        "B_ge_2k_is_false": 5 >= 2 * 3,
        "scope": "fixed odd B, G tends to infinity",
    }

    result = {
        "route": {
            "author_orbits": "individual shortcut-T steps",
            "verifier_orbits": "whole-anchor algebraic jumps",
            "author_recurrence": "fix b, test power-of-two quotient",
            "verifier_recurrence": "fix a, recognize a power of three",
            "author_telescope": "cross-multiplied integer accumulator",
            "verifier_telescope": "direct Fraction product",
            "shared_relevant_bug_class": False,
        },
        "bounds": vars(args) | {"output": str(args.output)},
        "reverse_pillai_grid": recurrence,
        "lte": lte,
        "thresholds": threshold_rows,
        "orbits": orbit,
        "alpha_certificates": alpha_certificates,
        "ceiling_inversion_gap": ceiling_inversion_gap,
        "failures": failures,
        "finite_mathematical_core_pass": not failures,
        "full_package_refutation": {
            "author_N3_mutation_control_inverted": True,
            "ceiling_to_constant_2_inference_unproved_at_fixed_odd_B": True,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    print(
        "route: whole-anchor jumps; reverse-a Pillai enumeration; "
        "Fraction-product telescope"
    )
    print(
        f"bounds: seeds={args.seed_limit} hops={args.hop_cap} "
        f"a<={args.a_max} b<={args.b_max} odd<={args.odd_max} "
        f"g<={args.gap_max} threshold<={args.threshold_search_cap}"
    )
    print(
        "recurrence grid: "
        f"inhabited={recurrence['inhabited_signed_types']} "
        f"pairs={recurrence['pairs']} positive={recurrence['positive_pairs']} "
        f"negative={recurrence['negative_pairs']}"
    )
    print(
        f"orbit work: seeds={orbit['counts']['seeds']} "
        f"hops={orbit['counts']['hops']}"
    )
    print("saturation skeletons:")
    for row in orbit["saturation_skeletons"]:
        print(
            f"  seed={row['seed']} anchors={row['anchors']} hops={row['hops']} "
            f"reverse-carry-fails={row['reverse_carry_mutation_fails']}"
        )
    print("threshold certificates:")
    for row in threshold_rows:
        print(
            f"  G{row['G']}_M{row['M']}: D={row['upper']} P={row['P']} "
            f"lowered-mutation={row['lowered_mutation']}"
        )
    print("mutation failing inputs:")
    combined: dict[str, Any] = {}
    combined.update(recurrence["mutation_failing_inputs"])
    combined.update(lte["mutation_failing_inputs"])
    combined.update(orbit["mutation_failing_inputs"])
    for name in sorted(combined):
        print(f"  {name}: {json.dumps(combined[name], sort_keys=True)}")
    print(f"alpha exact certificates: {json.dumps(alpha_certificates, sort_keys=True)}")
    print(
        "inference attack: B=5 has ceil(B/2)=3 but B>=2*ceil(B/2) is false; "
        "fixed-B asymptotics cannot absorb the lost unit"
    )
    if failures:
        print(f"FAIL finite mathematical core ({len(failures)} issues)")
        for failure in failures[:30]:
            print("  " + json.dumps(failure, sort_keys=True))
        return 1
    print("PASS L579 finite mathematical core on the disjoint route")
    print(
        "REFUTATION witness: frozen author N3 plus-carry mutation control "
        "tests the wrong polarity"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
