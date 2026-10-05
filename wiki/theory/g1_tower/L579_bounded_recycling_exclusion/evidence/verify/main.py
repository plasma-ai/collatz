#!/usr/bin/env python3
# evidence: args --seed-limit 1500 --hop-cap 20000 --a-max 60 --b-max 60 --odd-max 15 --carry-max 15 --threshold-search-cap 1000 --output {output}/L579_verify_results.json
"""Independent exact-arithmetic attack harness for L579.

The frozen author evidence obtains anchor data by raw shortcut-T stepping and
enumerates recurrence solutions by fixing b and testing whether a quotient is a
power of two.  This harness instead jumps with the closed anchor batch map and
enumerates recurrence solutions in the reverse direction: a Cartesian (a,b)
grid generates the signed carry c.  Its bank telescope is checked as a product
of Fractions, never by logarithms.

Every verdict-bearing computation uses integers or Fraction.  Decimal
approximations are absent.  Every loop is bounded by command-line arguments.
"""

from __future__ import annotations

import argparse
import json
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
        raise ValueError("v2 expects a positive integer")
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


def first_anchor(seed: int) -> tuple[int, int]:
    if seed <= 0:
        raise ValueError("seed must be positive")
    if seed & 1:
        return 0, seed
    h = v2(seed)
    return h, seed >> h


def anchor_chain(seed: int, hop_cap: int, terminal_anchors: int = 4) -> list[Anchor]:
    r, x = first_anchor(seed)
    out: list[Anchor] = []
    terminal = 0
    for _ in range(hop_cap):
        if x % 2 != 1:
            raise AssertionError(("nonodd anchor", seed, r, x))
        d = v2(x + 1)
        m = (x + 1) >> d
        e = r + d
        x_exit = pow(3, d) * m - 1
        g = v2(x_exit)
        next_x = x_exit >> g
        out.append(Anchor(r, x, d, m, e, x_exit, g, next_x))
        if x == 1:
            terminal += 1
            if terminal >= terminal_anchors:
                return out
        r = e + g
        x = next_x
    raise RuntimeError(
        f"seed {seed} did not reach {terminal_anchors} terminal anchors "
        f"within hop_cap={hop_cap}"
    )


def first(store: dict[str, Any], key: str, value: Any) -> None:
    if key not in store:
        store[key] = value


def recurrence_grid(a_max: int, b_max: int, odd_max: int, carry_max: int) -> dict[str, Any]:
    """Generate c from (a,b), opposite to the frozen author's enumeration."""
    odds = list(range(1, odd_max + 1, 2))
    solutions: dict[tuple[int, int, int], list[tuple[int, int]]] = {}
    for mu in odds:
        for mup in odds:
            for a in range(1, a_max + 1):
                left = pow(2, a) * mu
                for b in range(1, b_max + 1):
                    c = left - pow(3, b) * mup
                    if c != 0 and abs(c) <= carry_max:
                        solutions.setdefault((mu, mup, c), []).append((a, b))

    failures: list[dict[str, Any]] = []
    witnesses: dict[str, Any] = {}
    pair_count = 0
    positive_pairs = 0
    negative_pairs = 0
    for (mu, mup, c), found in solutions.items():
        found = sorted(set(found))
        for i in range(len(found)):
            for j in range(i + 1, len(found)):
                a1, b1 = found[i]
                a2, b2 = found[j]
                pair_count += 1
                positive_pairs += c > 0
                negative_pairs += c < 0
                da = a2 - a1
                db = b2 - b1
                if da == 0 or db == 0 or da * db <= 0:
                    failures.append(
                        {"check": "i_coordinate_order", "mu": mu, "mup": mup,
                         "c": c, "one": found[i], "two": found[j]}
                    )
                claimed_left = abs(da) * pow(3, v3(mu) + 1)
                claimed_right = 2 * pow(3, min(b1, b2))
                if claimed_left < claimed_right:
                    failures.append(
                        {"check": "i_separation", "mu": mu, "mup": mup,
                         "c": c, "one": found[i], "two": found[j],
                         "left": claimed_left, "right": claimed_right}
                    )
                stronger_left = abs(da) * pow(3, v3(mu))
                if stronger_left < claimed_right:
                    first(
                        witnesses,
                        (
                            "mutation_i_delete_factor_3_plus"
                            if c > 0
                            else "mutation_i_delete_factor_3_twin"
                        ),
                        {"mu": mu, "mup": mup, "c": c,
                         "one": found[i], "two": found[j],
                         "left_mutated": stronger_left,
                         "right": claimed_right},
                    )
    return {
        "bounds": {
            "a_max": a_max,
            "b_max": b_max,
            "odd_max": odd_max,
            "absolute_carry_max": carry_max,
        },
        "inhabited_signed_types": len(solutions),
        "pairs": pair_count,
        "positive_c_pairs": positive_pairs,
        "negative_c_pairs": negative_pairs,
        "mutation_failing_inputs": witnesses,
        "failures": failures,
    }


def lte_and_order_checks(t_max: int, k_max: int) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    witnesses: dict[str, Any] = {}
    for t in range(1, t_max + 1):
        got = v3(pow(2, t) - 1)
        want = 0 if t % 2 else 1 + v3(t // 2)
        if got != want:
            failures.append({"check": "i_LTE", "t": t, "got": got, "want": want})
        if t % 2 == 0 and got != v3(t):
            first(
                witnesses,
                "mutation_i_LTE_delete_plus_one",
                {"t": t, "actual": got, "mutated": v3(t)},
            )
    for k in range(1, k_max + 1):
        modulus = pow(3, k)
        order = 1
        residue = 2 % modulus
        while residue != 1 and order <= 2 * pow(3, k):
            residue = (2 * residue) % modulus
            order += 1
        want = 2 * pow(3, k - 1)
        if order != want:
            failures.append(
                {"check": "i_order", "k": k, "got": order, "want": want}
            )
    return {
        "bounds": {"t_max": t_max, "k_max": k_max},
        "mutation_failing_inputs": witnesses,
        "failures": failures,
    }


def analyze_orbit(
    seed: int,
    hop_cap: int,
    counts: dict[str, int],
    failures: list[dict[str, Any]],
    witnesses: dict[str, Any],
) -> dict[str, int]:
    chain = anchor_chain(seed, hop_cap)
    counts["seeds"] += 1
    counts["hops"] += len(chain) - 1
    local = {"anchors": len(chain), "hops": len(chain) - 1}

    # Per-hop THEOREM U, depth pinch, exact forcing implication.
    for i, (a, b) in enumerate(zip(chain, chain[1:])):
        left = b.m * pow(2, b.d + a.g)
        right = pow(3, a.d) * a.m + (pow(2, a.g) - 1)
        if left != right or a.next_x != b.x or a.e + a.g != b.r:
            failures.append(
                {"check": "hop_identity", "seed": seed, "i": i,
                 "left": left, "right": right, "a": asdict(a), "b": asdict(b)}
            )
        reverse_carry = pow(3, a.d) * a.m - (pow(2, a.g) - 1)
        if left != reverse_carry:
            first(
                witnesses,
                "mutation_hop_reverse_carry",
                {"seed": seed, "i": i, "left": left,
                 "right_mutated": reverse_carry},
            )
        if left < pow(3, a.d) + 1:
            failures.append(
                {"check": "ii_lower", "seed": seed, "i": i,
                 "left": left, "right": pow(3, a.d) + 1}
            )
        if pow(2, a.g) <= pow(3, a.d):
            upper = pow(3, a.d) * (a.m + 1)
            if left >= upper:
                failures.append(
                    {"check": "ii_upper", "seed": seed, "i": i,
                     "left": left, "right": upper}
                )
        # Exact form of d > (g+log2 M)/(L3-1), with M=max(m,m'):
        # 3^d > 2^(d+g) M.  The claimed consequence is d' > d.
        M = max(a.m, b.m)
        if pow(3, a.d) > pow(2, a.d + a.g) * M and not (b.d > a.d):
            failures.append(
                {"check": "ii_forcing", "seed": seed, "i": i,
                 "d": a.d, "dp": b.d, "g": a.g, "M": M}
            )

    # L579(vi) as exact Fraction products.  Stop before a repeated next-anchor
    # value when testing the distinct-value error bound.
    if len(chain) >= 2:
        m0 = chain[0].m
        ratio_product = Fraction(1, 1)
        f_product = Fraction(1, 1)
        upper_product = Fraction(1, 1)
        seen_next: set[int] = set()
        distinct_prefix = True
        for N, (a, b) in enumerate(zip(chain, chain[1:]), start=1):
            y = pow(3, a.d) * a.m
            carry = pow(2, a.g) - 1
            f = Fraction(y + carry, y)
            ratio_product *= Fraction(pow(3, a.d), pow(2, b.d + a.g)) * f
            f_product *= f
            if Fraction(b.m, m0) != ratio_product:
                failures.append(
                    {"check": "vi_fraction_telescope", "seed": seed,
                     "N": N, "left": str(Fraction(b.m, m0)),
                     "right": str(ratio_product)}
                )
            if not (Fraction(1, 1) < f < Fraction(b.x + 1, b.x)):
                failures.append(
                    {"check": "vi_f_bracket", "seed": seed, "N": N,
                     "f": str(f), "next_x": b.x}
                )
            if b.x in seen_next:
                distinct_prefix = False
            seen_next.add(b.x)
            if distinct_prefix:
                upper_product *= Fraction(b.x + 1, b.x)
                if not (f_product < upper_product <= N + 1):
                    failures.append(
                        {"check": "vi_error_majorization", "seed": seed,
                         "N": N, "f_product": str(f_product),
                         "upper_product": str(upper_product)}
                    )
                if f_product >= N:
                    first(
                        witnesses,
                        "mutation_vi_log_bound_N_plus_1_to_N",
                        {"seed": seed, "N": N,
                         "product_f": str(f_product), "mutated_bound": N},
                    )
            if N >= 50:
                break
    return local


def d_star_upper(G: int, M: int, search_cap: int) -> tuple[int, int, int]:
    """Certified upper threshold using L3<8/5 and 2log2(M+1)<2 bit_length."""
    P = ((M + 1) // 2) ** 2 * G
    log_upper = 2 * (M + 1).bit_length()
    A = Fraction(pow(8, P + 1), pow(5, P + 1))
    for D in range(1, search_cap + 1):
        left = 2 * pow(3, D - 1)
        right = M * (A * (D + log_upper) + G)
        if left > right:
            return D, P, log_upper
    raise RuntimeError(
        f"no certified threshold for G={G}, M={M} below {search_cap}"
    )


def threshold_and_asymptotic_checks(search_cap: int) -> dict[str, Any]:
    expected = {(1, 9): 17, (2, 9): 28, (3, 27): 261}
    rows: dict[str, Any] = {}
    failures: list[dict[str, Any]] = []
    witnesses: dict[str, Any] = {}
    for (G, M), advertised in expected.items():
        D, P, log_upper = d_star_upper(G, M, search_cap)
        rows[f"G{G}_M{M}"] = {
            "certified_upper_threshold": D,
            "advertised_upper": advertised,
            "P": P,
            "twice_log_upper": log_upper,
        }
        if D > advertised:
            failures.append(
                {"check": "iii_advertised_dstar_upper", "G": G, "M": M,
                 "computed": D, "advertised": advertised}
            )
        if D == advertised:
            first(
                witnesses,
                "mutation_iii_lower_each_dstar_upper_by_one",
                {"G": G, "M": M, "mutated_upper": D - 1,
                 "first_certified_violation": D},
            )

    # Exact certificates that the literal asymptotic coefficient 0.42=21/50
    # is not the leading coefficient alpha=log_3(log_2 3):
    # L3 < 317/200 follows from 3^200<2^317, and
    # (317/200)^50<3^21 implies alpha<21/50.
    coeff_certificates = {
        "L3_lt_317_over_200": pow(3, 200) < pow(2, 317),
        "317_over_200_pow50_lt_3pow21":
            pow(317, 50) < pow(3, 21) * pow(200, 50),
        "therefore_true_alpha_lt_21_over_50": True,
    }

    # Stronger inventory counterexample to the statement's asymptotic for
    # max(D0,G,d*): at B=1, P=G and L3<8/5 gives
    # D0=G/(L3-1)>5G/3, not asymptotic to (21/50)G.
    max_counterfamily = {
        "inventory": "B=1, G tends to infinity",
        "P_equals_G": True,
        "D0_gt_5G_over_3_from_L3_lt_8_over_5": pow(3, 5) < pow(2, 8),
        "claimed_scale_coefficient": "21/50",
        "lower_to_claimed_ratio_gt": "250/63",
        "asymptotic_equivalence_false": Fraction(5, 3) > Fraction(21, 50),
    }
    if not all(coeff_certificates.values()) or not all(
        value is True
        for key, value in max_counterfamily.items()
        if isinstance(value, bool)
    ):
        failures.append({"check": "v_asymptotic_counterfamily_certificate"})
    return {
        "certified_thresholds": rows,
        "mutation_failing_inputs": witnesses,
        "literal_0_42_coefficient_refutation": coeff_certificates,
        "max_asymptotic_inventory_counterfamily": max_counterfamily,
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-limit", type=int, required=True)
    parser.add_argument("--hop-cap", type=int, required=True)
    parser.add_argument("--a-max", type=int, required=True)
    parser.add_argument("--b-max", type=int, required=True)
    parser.add_argument("--odd-max", type=int, required=True)
    parser.add_argument("--carry-max", type=int, required=True)
    parser.add_argument("--threshold-search-cap", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if min(
        args.seed_limit, args.hop_cap, args.a_max, args.b_max,
        args.odd_max, args.carry_max, args.threshold_search_cap,
    ) < 1:
        raise SystemExit("all bounds must be positive")

    recurrence = recurrence_grid(
        args.a_max, args.b_max, args.odd_max, args.carry_max
    )
    lte = lte_and_order_checks(2 * pow(3, 5), 8)
    threshold = threshold_and_asymptotic_checks(args.threshold_search_cap)

    skeletons = [
        pow(2, N) - c
        for N in (32, 64, 128, 256)
        for c in (1, 3, 5)
    ]
    extras = [27, 703, 26623]
    seeds = list(range(1, args.seed_limit + 1))
    for seed in extras + skeletons:
        if seed not in seeds:
            seeds.append(seed)
    counts = {"seeds": 0, "hops": 0}
    failures: list[dict[str, Any]] = []
    witnesses: dict[str, Any] = {}
    saturation: list[dict[str, int]] = []
    for seed in seeds:
        local = analyze_orbit(
            seed, args.hop_cap, counts, failures, witnesses
        )
        if seed in skeletons:
            saturation.append({"seed": seed, **local})

    for part in (recurrence, lte, threshold):
        failures.extend(part["failures"])
    required_controls = [
        (recurrence, "mutation_i_delete_factor_3_plus"),
        (recurrence, "mutation_i_delete_factor_3_twin"),
        (lte, "mutation_i_LTE_delete_plus_one"),
        (threshold, "mutation_iii_lower_each_dstar_upper_by_one"),
    ]
    for part, key in required_controls:
        if key not in part["mutation_failing_inputs"]:
            failures.append({"check": "missing_failing_input", "control": key})
    for key in (
        "mutation_hop_reverse_carry",
        "mutation_vi_log_bound_N_plus_1_to_N",
    ):
        if key not in witnesses:
            failures.append({"check": "missing_failing_input", "control": key})

    result = {
        "route": {
            "author_orbits": "raw shortcut-T stepping",
            "verifier_orbits": "closed anchor-batch jumps",
            "author_recurrences": "fix b then test a power-of-two quotient",
            "verifier_recurrences": "Cartesian (a,b) generation of signed c",
            "author_telescope": "cross-multiplied integer prefix",
            "verifier_telescope": "direct Fraction product",
            "shared_bug_class": False,
        },
        "bounds": vars(args) | {"output": str(args.output)},
        "recurrence_sparsity": recurrence,
        "lte_and_order": lte,
        "thresholds_and_asymptotic_attack": threshold,
        "orbit_counts": counts,
        "saturation_skeletons": saturation,
        "orbit_mutation_failing_inputs": witnesses,
        "failures": failures,
        "finite_claim_checks_pass": not failures,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    print("route: anchor-batch orbits; signed-c recurrence generation; "
          "Fraction-product telescope")
    print(
        f"bounds: seeds={args.seed_limit} hops={args.hop_cap} "
        f"a<={args.a_max} b<={args.b_max} odd<={args.odd_max} "
        f"|c|<={args.carry_max} threshold<={args.threshold_search_cap}"
    )
    print(
        f"recurrence grid: inhabited={recurrence['inhabited_signed_types']} "
        f"pairs={recurrence['pairs']} positive={recurrence['positive_c_pairs']} "
        f"negative={recurrence['negative_c_pairs']}"
    )
    print(
        f"orbit work: seeds={counts['seeds']} hops={counts['hops']}"
    )
    print("saturation skeletons:")
    for row in saturation:
        print(
            f"  seed={row['seed']} anchors={row['anchors']} hops={row['hops']}"
        )
    print("d* upper certificates:")
    for key, row in threshold["certified_thresholds"].items():
        print(
            f"  {key}: D={row['certified_upper_threshold']} "
            f"P={row['P']} advertised<={row['advertised_upper']}"
        )
    print("mutation failing inputs:")
    combined = {}
    combined.update(recurrence["mutation_failing_inputs"])
    combined.update(lte["mutation_failing_inputs"])
    combined.update(threshold["mutation_failing_inputs"])
    combined.update(witnesses)
    for key in sorted(combined):
        print(f"  {key}: {json.dumps(combined[key], sort_keys=True)}")
    print("asymptotic attack certificates:")
    for key, value in threshold["literal_0_42_coefficient_refutation"].items():
        print(f"  {key}: {value}")
    print(
        "  counterfamily B=1,G->infinity: "
        "D0>5G/3 while claimed scale=(21/50)G"
    )
    if failures:
        print(f"FAIL finite harness ({len(failures)} issues)")
        for failure in failures[:30]:
            print("  " + json.dumps(failure, sort_keys=True))
        return 1
    print("PASS all L579 finite arithmetic, hop, threshold-upper, and telescope checks")
    print("REFUTATION witness: the two advertised ~0.42 asymptotics fail as literal ~ claims")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
